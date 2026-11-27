"""Offline checkpoint checks. Only the project's original fixtures may be executed."""
import argparse
import csv
import json
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
import time
from source_scan import ROOT, PIN, digest, git, scan, field_table

def load(path):
    return json.loads((ROOT / path).read_text())

def require(condition, message):
    if not condition:
        raise ValueError(message)

def same(actual, expected, label):
    require(actual == expected, "stale or inconsistent " + label)

def graph_shape(graph):
    keys = set(graph["nodes"])
    counts = graph["coverage"]
    same(counts["selected"], len(keys), "selection size")
    same(counts["expanded"], len(keys), "expansion size")
    require(not counts["complete_transitive_reachability"], "incomplete traversal promoted")
    require(all(e["source"] in keys and e["target"] in keys for e in graph["source_mentions"]), "unresolved edge")
    require(len({f["field"] for f in graph["fields"]}) == len(graph["fields"]) == 38,"field inventory mismatch")

def check_records():
    graph = load("results/source-navigation.json")
    graph_shape(graph)
    same((ROOT/"audit/fields.tsv").read_text(),field_table(graph),"field table")
    specs = load("audit/slice.json")
    same([x["name"] for x in specs],list(graph["nodes"]),"registered slice")
    for x in specs:
        n = graph["nodes"][x["name"]]
        same((n["file"],n["lines"]),(x["file"],x["lines"]),"declaration anchor")
    claims = load("audit/claims.json")
    same([x["id"] for x in claims],[f"N{i:02}" for i in range(1,12)],"claim IDs")
    for c in claims:
        require(c["question"] and c["observations"] and c["alternatives"] and c["limitations"] and c["reviewer"] and c["paper_location"],"incomplete claim")
        same(c["source_revision"],PIN,"claim pin")
        require(c["evidence"] in ("E0","E1") and c["verdict"] in ("SUPPORTED","CONTRADICTED","PARTIAL","UNRESOLVED","BLOCKED"),"unsupported RH grade or verdict")
        same(c["locations"],[graph["nodes"][n] for n in c["names"]],"claim locations")
    fronts = load("audit/dependency-frontier.json")["prioritized"]
    same([f["id"] for f in fronts],[f"F{i:02}" for i in range(1,6)],"frontier IDs")
    for f in fronts:
        require(f["residual"] and f["next_step"] and all(n in graph["nodes"] for n in f["names"]), "unresolved frontier anchor")
    with (ROOT / "audit/semantic-crosswalk.tsv").open() as stream:
        rows=list(csv.DictReader(stream,delimiter="\t"))
    require(len(rows)>=5 and all(r["status"] in ("BRIDGE_NEEDED","UNRESOLVED","EXACT","MISMATCH","ANALOGY_ONLY") and r["formal_source"] in [n["url"] for n in graph["nodes"].values()] and len(r["blob"])==40 for r in rows),"crosswalk schema")
    mutations = load("audit/mutations.json")
    same([m["id"] for m in mutations],[f"M{i:02}" for i in range(1,8)],"mutation IDs")
    fixtures = {"M05":"controls/Guarded.lean", "M07":"controls/BadBound.lean"}
    for m in mutations:
        if m["id"] in fixtures:
            same(m["sha256"],digest((ROOT/fixtures[m["id"]]).read_bytes()),"mutation fixture")
        require(m["scope"] and m["expectation"] and m["reason"] and m["status"] in ("LOCAL","NOT_RUN"),"mutation schema")
    man = load("sources/manifest.json")
    by_id={r["id"]:r for r in man["inputs"]}
    same(by_id["original"]["revision"],PIN,"original revision")
    same(by_id["original"]["subtree_oid"],by_id["mirror"]["subtree_oid"],"mirror tree")
    receipts = load("results/lean.json")
    validate_receipt_set(receipts)
    incomplete = {**receipts, "runs": receipts["runs"][1:]}
    try:
        validate_receipt_set(incomplete)
    except ValueError:
        pass
    else:
        raise ValueError("missing receipt passed")
    for r in receipts["runs"]:
        same(digest((ROOT/r["file"]).read_bytes()),r["sha256"],"control input")
        same(digest(r["output"].encode()),r["output_sha256"],"control output")
        validate_lean(r["file"],r["exit"],r["output"])
    for label, change in [
        ("truncated",lambda g:g["coverage"].update(expanded=0)),
        ("unresolved",lambda g:g["source_mentions"][0].update(target="Missing")),
        ("stale inventory",lambda g:g["fields"].pop())]:
        altered=json.loads(json.dumps(graph))
        change(altered)
        try:
            graph_shape(altered)
        except ValueError:
            continue
        raise ValueError("failed negative: "+label)
    return graph

CASES = {
 "controls/Calibration.lean":(0,["(hTarget : target) : True ∧ target","'Calibration.lower' does not depend on any axioms","'Calibration.copyBound' does not depend on any axioms","'Calibration.mismatch' does not depend on any axioms","'Calibration.twiceWrapped' depends on axioms: [planted]"]),
 "controls/Closed.lean":(1,["Tactic `assumption` failed","⊢ target"]),
 "controls/ChangedHeight.lean":(1,["Tactic `rfl` failed","changed n","n + 1"]),
 "controls/BadBound.lean":(1,["Tactic `decide` proved","1 ≤ 0","is false"]),
 "controls/Guarded.lean":(0,["'HeightComparison.eliminate' does not depend on any axioms","'HeightComparison.shifted' depends on axioms: [propext, Quot.sound]","'HeightComparison.guard_matters' does not depend on any axioms"])
}
BUILD="819816b2e0a3bf405af45ae5c7af2491d8f5bee6"

def validate_receipt_set(receipts):
    same([r["file"] for r in receipts["runs"]],list(CASES),"receipt coverage")
    require("version 4.33.1," in receipts["version"] and BUILD in receipts["version"],"stale receipt environment")

def validate_lean(name,code,output):
    expected, markers=CASES[name]
    require(code==expected and all(x in output for x in markers),"unexpected Lean result: "+name)
    require(output.count("error:")==expected and "warning:" not in output,"extra Lean diagnostics: "+name)

def lean_runs(binary):
    binary=binary.resolve()
    env={"LANG":"C.UTF-8","PATH":"/usr/bin:/bin"}
    version=subprocess.check_output([binary,"--version"],env=env,text=True,timeout=10).strip()
    require("version 4.33.1," in version and BUILD in version,"wrong Lean binary")
    runs=[]
    for name in CASES:
        start=time.monotonic()
        with tempfile.NamedTemporaryFile() as metrics:
            proc=subprocess.run(["/usr/bin/time","-q","-f","%M","-o",metrics.name,str(binary),"-j1",name],
                                cwd=ROOT,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=45)
            peak=int(Path(metrics.name).read_text())
        output=proc.stdout.decode()
        validate_lean(name,proc.returncode,output)
        runs.append(dict(file=name,command=f"lean -j1 {name}",timeout_s=45,exit=proc.returncode,
                         wall_s=round(time.monotonic()-start,3),peak_rss_KiB=peak,
                         sha256=digest((ROOT/name).read_bytes()),output=output,output_sha256=digest(proc.stdout)))
    return dict(version=version,binary_sha256=digest(binary.read_bytes()),os=platform.system(),
                machine=platform.machine(),python=platform.python_version(),runs=runs)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--quick",action="store_true",required=True)
    p.add_argument("--source",type=Path,help="external bare or normal repository at original pin")
    p.add_argument("--mirror",type=Path,help="external mirror at the registered pin")
    p.add_argument("--lean",type=Path,help="absolute path to pinned Linux Lean executable")
    args=p.parse_args()
    graph=check_records()
    print("PASS ledger, source navigation schema, stored Lean receipts and four negative data controls")
    for external in (args.source,args.mirror):
        if external and not external.is_dir():
            print("BLOCKED missing external repository",external)
            return 2
    if args.source:
        same(scan(args.source),graph,"source replay")
        print("PASS source span and 38-field replay from original Git blobs (E1)")
    if args.mirror:
        mirror=next(r for r in load("sources/manifest.json")["inputs"] if r["id"]=="mirror")
        same(git(args.mirror,"rev-parse","HEAD").decode().strip(),mirror["revision"],"mirror commit")
        same(git(args.mirror,"rev-parse","HEAD:"+mirror["subtree"]).decode().strip(),mirror["subtree_oid"],"mirror subtree")
        if args.source:
            same(git(args.source,"rev-parse","HEAD:src"),git(args.mirror,"rev-parse","HEAD:"+mirror["subtree"]),"original vs mirror")
        print("PASS mirror subtree identity")
    if args.lean:
        if not args.lean.is_file():
            print("BLOCKED requested Lean binary is missing")
            return 2
        fresh=lean_runs(args.lean)
        for r in fresh["runs"]:
            print("PASS",r["command"],"exit",r["exit"])
    print("RH kernel replay: NOT_RUN")
    if args.source and args.mirror and args.lean:
        print("PASS requested checkpoint replays; scientific outcome C")
        return 0
    print("PARTIAL local ledger checked; external inputs or fresh toy checks omitted")
    return 3

if __name__=="__main__":
    try:
        sys.exit(main())
    except (FileNotFoundError, subprocess.TimeoutExpired) as err:
        print("BLOCKED",err,file=sys.stderr)
        sys.exit(2)
    except (ValueError,KeyError,OSError,subprocess.CalledProcessError) as err:
        print("FAIL",err,file=sys.stderr)
        sys.exit(1)
