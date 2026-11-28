"""Verify the bounded P1 evidence against pinned Git blobs and optional local Lean caches."""
import argparse
import json
import os
from pathlib import Path
import re
import resource
import subprocess
import sys

from source_scan import PIN, ROOT, digest, git, read_blob, URL

FRAME = "src/Formalism/HermitianLattices/StatementMaj.lean"
NORM = "src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ClassSumLeFrameNormSqGoodPart.lean"
SIZE = "src/Formalism/LogFactorialIndices/StatementSize.lean"
NUMS = "src/Formalism/LocalToGlobal/Divisibility/Inputs.lean"
COVOL = "src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/CovolumeFromGramAndBounds.lean"
BUILD = "819816b2e0a3bf405af45ae5c7af2491d8f5bee6"
NAMES = ["GlobalTheory.ClassSumLevel.normAt_sq_of_frame", "GlobalTheory.ClassSumLevel.dot_smul_sandwich",
         "Formalism.L2.DIV.RecNums.errB", "GlobalTheory.CovTop.Assembly.tendsto_exp_mul_rpow",
         "GlobalTheory.CovTop.Assembly.exists_loss_le", "RHHeight.fixedHeight", "RHHeight.existsHeight",
         "RHHeight.zeroWordCounterexample", "RHHeight.positiveJointRank", "RHHeight.nonzeroEvaluationOfRank"]


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def extract(repo):
    def span(path, lo, hi):
        _, lines = read_blob(repo, path)
        return "\n".join(lines[lo-1:hi])
    control = (ROOT / "controls/TerminalComparison.lean").read_text()
    lines = [control, span(FRAME, 6, 18), span(FRAME, 29, 37),
             "end Maj\nend Formalism.HermitianLatticesTheory\nend",
             "open Module NumberField IsDedekindDomain Matrix\nopen scoped ComplexOrder",
             span(NORM, 11, 28), span(SIZE, 3, 7), "end Formalism.LatticeIndexTer\nend",
             span(NUMS, 11, 13), span(NUMS, 16, 186), span(NUMS, 205, 208),
             "end Formalism.L2.DIV\nend", "open Filter Topology\nnamespace GlobalTheory.CovTop.Assembly",
             span(COVOL, 17, 34), "end GlobalTheory.CovTop.Assembly"]
    for name in NAMES:
        lines.extend([f"#check @{name}", f"#print axioms {name}", f"""open Lean Elab Command in
run_cmd do
  let some ci := (← getEnv).find? ``{name} | throwError "missing declaration"
  let some v := ci.value? true | throwError "missing body"
  for (k, expr) in [("type",ci.type), ("value",v)] do
    let refs := ((expr.getUsedConstants.map toString).qsort (· < ·)).toList
    logInfo m!"EDGES {name} {{k}} {{String.intercalate "," refs}}" """])
    return "\n".join(lines) + "\n"


def limits():
    resource.setrlimit(resource.RLIMIT_AS, (16 << 30, 16 << 30))
    resource.setrlimit(resource.RLIMIT_CPU, (180, 185))
    os.sched_setaffinity(0, {min(os.sched_getaffinity(0))})


def run_terms(repo, packages, toolchain):
    lock = json.loads(git(repo, "show", PIN + ":lake-manifest.json"))
    cmd = ["bwrap", "--unshare-all", "--die-with-parent", "--new-session", "--clearenv",
           "--ro-bind", "/usr", "/usr", "--symlink", "usr/lib", "/lib", "--symlink", "usr/lib64", "/lib64",
           "--ro-bind", str(toolchain.resolve(strict=True)), "/tc", "--dev", "/dev", "--proc", "/proc",
           "--tmpfs", "/tmp", "--chdir", "/tmp", "--setenv", "PATH", "/tc/bin:/usr/bin"]
    paths = []
    for pkg in lock["packages"]:
        path = packages / pkg["name"]
        require(git(path, "rev-parse", "HEAD").decode().strip() == pkg["rev"], "lock mismatch: " + pkg["name"])
        lib = path / ".lake/build/lib/lean"
        if lib.is_dir():
            dest = "/deps/" + pkg["name"]
            paths.append(dest)
            cmd.extend(["--ro-bind", str(lib.resolve()), dest])
    cmd.extend(["--setenv", "LEAN_PATH", ":".join(paths), "/tc/bin/lean"])
    version = subprocess.check_output(cmd + ["--version"], text=True, timeout=15)
    require(BUILD in version and "4.33.1" in version, "unexpected Lean build")
    data = extract(repo)
    out = subprocess.run(cmd[:-1] + ["/usr/bin/time", "-f", "MEASURE elapsed=%e user=%U sys=%S peak_rss_kib=%M", cmd[-1], "-j1", "--stdin"], input=data, text=True, stdout=subprocess.PIPE,
                         stderr=subprocess.PIPE, preexec_fn=limits, timeout=240)
    if out.returncode or "warning:" in out.stdout or "error:" in out.stdout:
        raise ValueError((out.stderr + out.stdout)[:18000])
    require(re.fullmatch(r"MEASURE elapsed=[\d.]+ user=[\d.]+ sys=[\d.]+ peak_rss_kib=\d+\s*", out.stderr) is not None, "unexpected diagnostic: " + out.stderr)
    print(out.stderr.strip(), flush=True)
    records = {}
    for name in NAMES:
        edges = {}
        for kind in ("type", "value"):
            matches = re.findall(r"^EDGES "+re.escape(name)+" "+kind+r" (.*)$", out.stdout, re.M)
            require(len(matches) == 1 and matches[0], "missing or ambiguous edges for " + name)
            edges[kind] = matches[0].split(",")
        axioms = re.findall("'"+re.escape(name)+r"' (depends on axioms: \[[^\]]*\]|does not depend on any axioms)", out.stdout)
        require(len(axioms) == 1, "missing axiom inventory: " + name)
        used = re.findall(r"[\w.]+", axioms[0].partition("[")[2])
        require(set(used) <= {"propext", "Classical.choice", "Quot.sound"}, "unexpected axiom: "+name)
        records[name] = dict(direct_constants=edges, axioms=used)
    return dict(pin=PIN, build=BUILD, input_sha256=digest(data.encode()), output_sha256=digest(out.stdout.encode()),
                declarations=records), out.stdout


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", required=True, type=Path)
    p.add_argument("--packages", type=Path)
    p.add_argument("--toolchain", type=Path)
    p.add_argument("--show-types", action="store_true")
    args = p.parse_args()
    require(git(args.source, "rev-parse", "HEAD").decode().strip() == PIN, "wrong source revision")
    anchors = json.loads((ROOT / "audit/p1-evidence.json").read_text())
    require(anchors["pin"] == PIN and anchors["spans"], "invalid P1 ledger")
    expected = [f"{prefix}{i:02}" for prefix, count in [("R",16), ("B",24), ("U",21), ("H",1), ("T",6)]
                for i in range(1, count+1)]
    require([a["id"] for a in anchors["spans"]] == expected, "missing, duplicate, or reordered P1 span")
    for a in anchors["spans"]:
        oid, lines = read_blob(args.source, a["file"])
        lo, hi = a["lines"]
        require(1 <= lo <= hi <= len(lines) and oid == a["blob"] and
                a["url"] == f"{URL}{a['file']}#L{lo}-L{hi}" and
                digest(("\n".join(lines[lo-1:hi])+"\n").encode()) == a["sha256"], "stale span " + a["id"])
    fronts = json.loads((ROOT / "audit/p1-frontier.json").read_text())
    require(fronts["source"] == PIN and [f["id"] for f in fronts["rows"]] ==
            ["F01", "F03", "F02", "F04", "F05"], "incomplete frontier")
    for f in fronts["rows"]:
        require(f["status"] == "PARTIAL" and f["remaining"] and f["anchors"] and
                set(f["anchors"]) <= set(expected), "invalid frontier " + f["id"])
    print(f"E1 verified {len(anchors['spans'])} registered source spans", flush=True)
    if bool(args.packages) != bool(args.toolchain):
        print("BLOCKED: term replay needs both --packages and --toolchain")
        return 2
    if not args.packages:
        print("PARTIAL: local elaboration omitted")
        return 3
    receipt, out = run_terms(args.source, args.packages, args.toolchain)
    if args.show_types:
        print(out)
    require(receipt == json.loads((ROOT / "results/p1-terms.json").read_text()), "local term receipt mismatch")
    print(f"PASS: {len(NAMES)} local bodies, direct type/value constants and axiom inventories. Terminal replay omitted.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (FileNotFoundError, subprocess.TimeoutExpired) as err:
        print("BLOCKED:", err, file=sys.stderr)
        sys.exit(2)
    except (ValueError, subprocess.CalledProcessError) as err:
        print("FAIL:", err, file=sys.stderr)
        sys.exit(1)
