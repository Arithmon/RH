"""Bounded offline P2 replay. No terminal environment is loaded."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

from source_scan import ROOT, PIN, URL, git, digest, read_blob
from verify_p1 import limits, BUILD, require
from p2_extract import extract, NAMES, ORIGINAL

FREEZE = "3e64cb84fbf53103e574716c5e0173c417addd28"
IDS = ["P2-"+k for k in ("R1","R2","I1","I2","U1","A1","S1")]
TREE = "b41b516b1f7baee4d83ced235ecc71fd43c97695"


def run_local(source, packages, tc):
    cmd = ["bwrap","--unshare-all","--new-session","--die-with-parent","--clearenv",
           "--ro-bind","/usr","/usr","--symlink","usr/lib","/lib","--symlink","usr/lib64","/lib64",
           "--ro-bind",str(tc.resolve(strict=True)),"/tc","--dev","/dev","--proc","/proc","--tmpfs","/tmp",
           "--chdir","/tmp","--setenv","PATH","/tc/bin:/usr/bin"]
    locked = json.loads(git(source,"show",PIN+":lake-manifest.json"))["packages"]
    paths = []
    for p in locked:
        path = packages / p["name"]
        require(git(path,"rev-parse","HEAD").decode().strip()==p["rev"],"wrong lock revision "+p["name"])
        lib = path / ".lake/build/lib/lean"
        if lib.is_dir():
            dest = "/deps/"+p["name"]
            paths.append(dest)
            cmd.extend(["--ro-bind",str(lib.resolve()),dest])
    cmd += ["--setenv","LEAN_PATH",":".join(paths)]
    version=subprocess.check_output(cmd+["/tc/bin/lean","--version"],timeout=15,text=True)
    require(BUILD in version and "4.33.1" in version,"unexpected compiler")
    data=extract(source)
    out=subprocess.run(cmd+["/usr/bin/time","-f","MEASURE elapsed=%e user=%U sys=%S peak_rss_kib=%M",
                            "/tc/bin/lean","-j1","--stdin"],input=data,text=True,capture_output=True,
                       timeout=240,preexec_fn=limits)
    print(out.stderr.strip(),flush=True)
    if out.returncode or re.search(r"(?m)^.*(?:warning|error):",out.stdout):
        raise ValueError("\n".join(out.stdout.split("EDGES",1)[0].splitlines()[:120]))
    require(re.fullmatch(r"MEASURE elapsed=[\d.]+ user=[\d.]+ sys=[\d.]+ peak_rss_kib=\d+\s*",out.stderr) is not None,
            "unexpected sandbox diagnostic")
    records={}
    for n in NAMES:
        edges={}
        for kind in ("type","value"):
            hits=re.findall("^EDGES "+re.escape(n)+" "+kind+"(?: ([^\n]*))?$",out.stdout,re.M)
            require(len(hits)==1,"missing or duplicate constant list "+n)
            edges[kind]=hits[0].split(",") if hits[0] else []
            if not edges[kind]:
                require(kind=="type" and n in {"Formalism.HN.FrameLA1","RHHeight.P2.PlaceLaw"},
                        "unexpected empty edge list "+n)
        ax=re.findall("'"+re.escape(n)+r"' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)",out.stdout)
        require(len(ax)==1,"missing or duplicate axiom inventory "+n)
        axioms=[s.strip() for s in ax[0].split(",")] if ax[0] else []
        require(set(axioms)<={"propext","Classical.choice","Quot.sound"},"unexpected axiom: "+n+" "+repr(axioms))
        records[n]={"constants":edges,"axioms":axioms}
    return dict(pin=PIN,build=BUILD,input_sha256=digest(data.encode()),output_sha256=digest(out.stdout.encode()),
                roster=NAMES,terms=records),out.stdout


def ledger(source):
    load=lambda p:json.loads((ROOT/p).read_text())
    require(git(source,"rev-parse","HEAD").decode().strip()==PIN and
            git(source,"rev-parse",PIN+":src").decode().strip()==TREE,"wrong source tree")
    for path in ("docs/p2-protocol.md","audit/p2-claims.json"):
        require((ROOT/path).read_bytes()==git(ROOT,"show",FREEZE+":"+path),"contract changed")
    require([q["id"] for q in load("audit/p2-claims.json")]==IDS,"questions changed")
    ev=load("audit/p2-evidence.json")
    require(ev["pin"]==PIN and 0<len(ev["spans"])<=120 and not ev["terminal_replayed"],"invalid scope")
    locked = git(source, "show", PIN + ":lake-manifest.json")
    package_pins = {p["name"]: p["rev"] for p in json.loads(locked)["packages"]}
    require(ev["lock_sha256"] == digest(locked) and ev["packages"] == package_pins, "changed dependency lock")
    require([s["id"] for s in ev["spans"]] == [f"P{i:02}" for i in range(1,34)] and
            ev["new_source_span_count"] == len(ev["spans"]), "truncated or reordered source record")
    prior=load("audit/p1-evidence.json")["spans"]
    ids=set()
    for s in prior+ev["spans"]:
        require(s["id"] not in ids,"duplicate evidence ID")
        ids.add(s["id"])
        oid,lines=read_blob(source,s["file"])
        a,b=s["lines"]
        require(1<=a<=b<=len(lines) and oid==s["blob"] and digest(("\n".join(lines[a-1:b])+"\n").encode())==s["sha256"]
                and s["url"]==f"{URL}{s['file']}#L{a}-L{b}","changed anchor "+s["id"])
    rows=load("audit/p2-frontier.json")["results"]
    require([r["id"] for r in rows]==IDS and all(set(r["anchors"])<=ids and r["anchors"] and r["limitations"] for r in rows),
            "incomplete claim roster")
    receipt=load("results/p2-terms.json")
    require(receipt["pin"]==PIN and receipt["build"]==BUILD and receipt["roster"]==NAMES and list(receipt["terms"])==NAMES and len(ORIGINAL)<=15 and
            receipt["input_sha256"]==digest(extract(source).encode()),"stale or missing term receipt")
    for p in ("audit/p2-rank-arguments.tsv","audit/p2-independence.tsv","audit/p2-evidence.json","audit/p2-frontier.json","results/p2-terms.json"):
        require(digest((ROOT/p).read_bytes())==load("results/p2-integrity.json")[p],"changed or truncated "+p)
    print(f"E1: {len(ev['spans'])} new span records plus {len(prior)} baseline spans. Stored local receipts verified.")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source",type=Path,required=True)
    p.add_argument("--packages",type=Path)
    p.add_argument("--toolchain",type=Path)
    p.add_argument("--show-types",action="store_true")
    a=p.parse_args()
    ledger(a.source)
    if not (a.packages and a.toolchain):
        if a.packages or a.toolchain: raise FileNotFoundError("term mode needs both paths")
        print("PARTIAL source/ledger only. Fresh Lean checks omitted.")
        return 3
    receipt,out=run_local(a.source,a.packages,a.toolchain)
    require(receipt==json.loads((ROOT/"results/p2-terms.json").read_text()),"replay differs")
    if a.show_types: print(out)
    print("PASS local registered checks. BLOCKED_ORIGINAL_ENV for terminal_instance.")
    return 0

if __name__=="__main__":
    try: sys.exit(main())
    except (FileNotFoundError,subprocess.TimeoutExpired) as e:
        print("BLOCKED",e,file=sys.stderr);sys.exit(2)
    except (ValueError,KeyError,subprocess.CalledProcessError) as e:
        print("FAIL",e,file=sys.stderr);sys.exit(1)
