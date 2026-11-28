# P2 execution record

Linux, Git, Python 3.11+, GNU time and Bubblewrap. The original checkout and all nine dependency revisions are pinned. Lean build 819816b2e0a3bf405af45ae5c7af2491d8f5bee6. Bubblewrap unshares networking and mounts only runtime libraries, the pinned toolchain and compiled package libraries read-only. Limits are one CPU, 16 GiB address space, 180 CPU seconds and 240 elapsed seconds. Inputs run on stdin and write no Lean object files. Cached Mathlib is trusted as a locked-checkout input. RSS is measured by GNU time inside Bubblewrap. No matching original object or verified export was available.

| Run | Actual outcome |
|---|---|
| Initial extract | Unused proof-binder warnings in the abstracted theorem signature. Exit 1. 15.27 s, 6,591,036 KiB. |
| After alpha-renaming | Lean finished. Parser rejected the empty direct type-constant list of FrameLA1. Exit 1. 15.16 s, 6,590,652 KiB. |
| With empty-list support | Lean finished. Parser rejected whitespace in the multiline LatGeom axiom inventory. Exit 1. 15.31 s, 6,593,868 KiB. |
| Revised lattice control | Explicit Lean goal that the identity on ℚ is nonzero. Exit 1. 15.36 s, 6,593,860 KiB. |
| Accepted extract | Exit 0. 15.53 s, 14.19 s user, 1.32 s system, 6,593,960 KiB peak. Input SHA-256 f95598b016e67e1a62c9fa288907d6e6a83262e3d2536f130da16954afabc552. Output SHA-256 1692df3d52a07711f16d26ad3906f99e6bda2cccb5f597feaaa907d05904c3cd. |
| Complete registered P0 regression | Exit 0. Source and mirror, 38 fields, negative data tests, five fresh first-party controls including three intended compiler failures. |
| Complete registered P1 regression | Exit 0. 68 spans, 10 declarations, 7.81 s, 6,589,512 KiB. |

The roster contains nine exact original definitions, two first-party definitions, three first-party proof targets and three synthetic controls. All local proof dependencies are identified in the receipt. The rank substitution assumes PlaceLaw, the complete original theorem signature along with FrameLA1, all scalar/model instances and all rank inputs. The original theorem body remains outside the probe. The P1 regression also freshly checks the fixed and existential height equivalences, zero-guard and nonzero evaluation controls. Exact stdout and locally assembled original text remain external.

Run from the repository checkout. RH_SOURCE and RH_MIRROR refer to the external original and mirror Git repositories. RH_PACKAGES contains cached dependencies at the original package lock, and RH_TOOLCHAIN points to the pinned installation directory.

```sh
python3 -B tools/verify.py --quick --source "$RH_SOURCE" --mirror "$RH_MIRROR" --lean "$RH_TOOLCHAIN/bin/lean"
python3 -B tools/verify_p1.py --source "$RH_SOURCE" --packages "$RH_PACKAGES" --toolchain "$RH_TOOLCHAIN"
python3 -B tools/verify_p2.py --source "$RH_SOURCE"
python3 -B tools/verify_p2.py --source "$RH_SOURCE" --packages "$RH_PACKAGES" --toolchain "$RH_TOOLCHAIN"
```

The P2 runner returns 3 for a successful partial source/ledger check, 0 for the successful complete local replay, 1 for a failed check and 2 for an unavailable executable, incomplete optional paths or timeout. The optional --show-types prints the elaborated types and full PlaceLaw definition. Both replay levels retain BLOCKED_ORIGINAL_ENV for terminal compiled evidence. The source slice has 33 new registered spans and fewer than 100 new declarations inspected, including supplemental reads and review. New original local targets number nine. No ablation, BadAt replay or actual WordFacts adapter was executed.

The shipped runner verified 33 new registered spans and 68 baseline spans. Source/ledger mode returned 3. The final local replay returned 0 and reproduced all 17 term records and both input/output digests. It measured 16.59 s elapsed, 14.89 s user, 1.43 s system and 6,594,580 KiB peak RSS. A temporary in-memory check changed the source pin, truncated the span roster, removed a receipt and changed the input digest. Each modification was rejected. The staged packet used 200 KiB on disk before this final receipt update. No PDF is tracked.
