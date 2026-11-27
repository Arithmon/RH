"""Rebuild the registered E1 slice using Git objects. No evaluation of Lean."""
from pathlib import Path
import hashlib
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PIN = "40e56bab026552e089d7afcfeff08d2defb9c005"
URL = "https://github.com/leanprover-community/riemann-hypothesis/blob/" + PIN + "/"

def git(repo, *args):
    return subprocess.check_output(["git", "-c", "protocol.allow=never", "--no-lazy-fetch", "-C", str(repo), *args], timeout=30)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def read_blob(repo, path):
    data = git(repo, "show", f"{PIN}:{path}")
    oid = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    if git(repo, "rev-parse", f"{PIN}:{path}").decode().strip() != oid:
        raise ValueError("Git object mismatch: " + path)
    return oid, data.decode().splitlines()

def scan(repo):
    if git(repo, "rev-parse", "HEAD").decode().strip() != PIN:
        raise ValueError("source HEAD differs from the registered pin")
    specs = json.loads((ROOT / "audit/slice.json").read_text())
    if len(specs) > 10000:
        raise ValueError("slice exceeds expansion limit")
    blobs, nodes, hits = {}, {}, []
    for spec in specs:
        name, path = spec["name"], spec["file"]
        if path not in blobs:
            blobs[path] = read_blob(repo, path)
        oid, lines = blobs[path]
        a, b = spec["lines"]
        if not (1 <= a <= b <= len(lines)) or spec["spelling"] not in lines[a-1]:
            raise ValueError("unresolved anchor: " + name)
        nodes[name] = dict(file=path, lines=[a,b], blob=oid, url=f"{URL}{path}#L{a}-L{b}",
                           span_sha256=digest(("\n".join(lines[a-1:b])+"\n").encode()))
        for target, token in spec["mentions"].items():
            where = [k for k in range(a,b+1) if re.search(r"(?<!\w)"+re.escape(token)+r"(?!\w)",lines[k-1])]
            if not where:
                raise ValueError(f"unresolved reference {name} -> {target}")
            hits.append(dict(source=name, target=target, spelling=token, lines=where))
    if any(edge["target"] not in nodes for edge in hits):
        raise ValueError("unresolved target")
    def source(key):
        item = nodes["Formalism.L2.DIV." + key]
        return blobs[item["file"]][1], item["lines"]
    original, _ = source("DivInputsR")
    provider, (start,end) = source("DivInputsDef3.toDivInputs0R")
    ofrows, (r0,r1) = source("DivisionInputsWithoutNorm.ofRows")
    fields = []
    for struct in ("DivInputs0R","DivInputsR"):
        _, (lo,hi) = source(struct)
        for line in range(lo+1,hi+1):
            match = re.match(r"^  (\w+) : ",original[line-1])
            if not match:
                continue
            field = match[1]
            last = line
            while last < hi and original[last].startswith("    "):
                last += 1
            groups = {}
            for label, startline, endline in (("shift",186,188),("inclusion",191,192),
                    ("envelope",194,209),("upper",211,245),("shift_slope",247,247)):
                uses = [i for i in range(startline,endline+1) if re.search(r"\bI\."+field+r"\b",original[i-1])]
                if uses:
                    groups[label] = uses
            if field == "val2":
                factory = "Formalism.L2.DIV.DivisionPackageFace.wordFacts"
                loc = 639
            else:
                factory = "Formalism.L2.DIV.DivInputsDef3.toDivInputs0R"
                loc, = [k for k in range(start,end+1) if provider[k-1].startswith("  "+field+" :=")]
            upstream = [i for i in range(r0,r1+1) if ofrows[i-1].startswith("  "+field+" :=")]
            fields.append(dict(field=field,owner=struct,type_lines=[line,last],constructor=factory,
                               assignment_line=loc,ofRows_assignment=upstream,explicit_reads=groups))
    return dict(pin=PIN,level="E1",nodes=nodes,source_mentions=hits,fields=fields,
                target_text_hits={k:[i for i in range(n["lines"][0],n["lines"][1]+1)
                                     if re.search(r"RiemannHypothesis|riemannHypothesis|GRH|[Zz]ero_?[Ff]ree|EveryCharacter",
                                                  blobs[n["file"]][1][i-1])]
                                  for k,n in nodes.items()},
                coverage=dict(selected=len(specs),expanded=len(nodes),files=len(blobs),
                              mode="registered text spans; references selected by hand",
                              compiled_expanded=0,compiled_discovered=None,compiled_status="BLOCKED_CACHE",
                              complete_transitive_reachability=False))

def field_table(graph):
    """Render a compact index to the exact field types and assigning terms."""
    def link(name, line, last=None):
        path = graph["nodes"][name]["file"]
        end = f"-L{last}" if last and last != line else ""
        return f"{URL}{path}#L{line}{end}"
    prefix = "Formalism.L2.DIV."
    rows = ["field\tdeclared_in\texact_source_type\timmediate_constructor_argument\tofRows_input\texplicit_reads_in_divClausesR_of"]
    for f in graph["fields"]:
        row = [f["field"], f["owner"], link(prefix+f["owner"],*f["type_lines"]),
               link(f["constructor"],f["assignment_line"]),
               ",".join(link(prefix+"DivisionInputsWithoutNorm.ofRows",i) for i in f["ofRows_assignment"]),
               " | ".join(k+" "+",".join(map(str,ls)) for k,ls in f["explicit_reads"].items())]
        rows.append("\t".join(row))
    return "\n".join(rows)+"\n"

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("repo",type=Path)
    p.add_argument("--show",help="print exact registered source span, including types")
    args = p.parse_args()
    data = scan(args.repo)
    if args.show:
        n = data["nodes"][args.show]
        lines = read_blob(args.repo,n["file"])[1]
        for i in range(n["lines"][0],n["lines"][1]+1):
            print(f"{i:5} {lines[i-1]}")
    else:
        print(json.dumps(data,indent=2,ensure_ascii=False))
