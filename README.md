# RH height provenance

A bounded audit of the height comparison in Levent Alpöge's Lean submission with Claude and its description by J. L. Nielsen and Jimmie Adriazola. At the pinned source, the point constructor installs an explicit height. The local divisor link also consumes a lattice inclusion, a nonzero-guarded map-height bound, and a separate upper estimate. We traced a point-evaluation input to a framed class-sum equality. P1 locates the common indexed row and its word transport in the source.

The archive evidence in P0 is source-level. The Lean experiments check only original controls. The supplied 18-page Nielsen paper and the requested 17-page edition have different identities. Sources are attributed to their authors and retained externally. Original-code and prose licenses await maintainer approval.

[Report](reports/P0-report.md) · [One-page reader note](reports/P0-reader-note.md) · [38 fields and suppliers](audit/fields.tsv) · [Claim ledger](audit/claims.json) · [Source identities](sources/manifest.json) · [Review](reports/independent-review.md)

## Terminal bridge (P1)

For every sufficiently large indexed row under the joint frame hypotheses, the pinned formulas imply that at least one word has a nonzero pairing. The rank argument is a mathematical specialization of the source. The upper estimate still applies to every word. A local Lean experiment re-elaborated two original norm identities, the error-budget definition, two covolume-loss lemmas and five first-party controls.

[P1 report and commands](reports/P1-report.md) · [Reader note](reports/P1-reader-note.md) · [Pinned source ledger](audit/p1-evidence.json) · [Term inventories](results/p1-terms.json)

## P0 reproduction

From this directory on Linux with Python 3.11+ and Git 2.53, run the offline ledger checks.

```sh
python3 -B tools/verify.py --quick
```

This returns **3 (PARTIAL)** on a valid ledger-only run. It checks stored control outputs, fixture hashes, schemas and negative data controls. It does not execute Lean. For the full checkpoint replay, obtain external bare repositories pinned as follows using Git 2.53+. Keep them outside this repository.

```sh
git clone --bare --depth=1 --revision=40e56bab026552e089d7afcfeff08d2defb9c005 https://github.com/leanprover-community/riemann-hypothesis.git original.git
git clone --bare --depth=1 --filter=blob:none --revision=a6ac91a412dcbaab31801355ec5707024a71bf65 https://github.com/TomasOrtega/RH.git mirror.git
```

Run the acquisition commands in an external input directory. Set `RH_INPUTS` to its absolute path and `RH_LEAN` to the preinstalled Lean 4.33.1 executable. The next command needs no network or RH build.

```sh
python3 -B tools/verify.py --quick --source "$RH_INPUTS/original.git" --mirror "$RH_INPUTS/mirror.git" --lean "$RH_LEAN"
```

Exit 0 means all requested checkpoint replays passed, 1 is a failed or inconsistent check, 2 is a blocked prerequisite or timeout, and 3 means some replay modes were omitted. A source-only replay reports E1. None of these exit codes certifies RH or the human interpretation. The exact original types can be printed locally without redistributing the submission.

```sh
python3 -B tools/source_scan.py "$RH_INPUTS/original.git" --show Formalism.L2.DIV.WordFacts
python3 -B tools/source_scan.py "$RH_INPUTS/original.git" --show Formalism.L2.DIV.DivInputs0R
```

[Run record and measured resources](results/checkpoint.md) · [Frozen protocol](docs/protocol.md)
