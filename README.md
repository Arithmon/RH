# Beyond Definitional Equality in the Alpöge–Claude Height Comparison

This audit studies the height comparison in the original Alpöge–Claude Lean submission at commit `40e56bab026552e089d7afcfeff08d2defb9c005`.

**P2 gives a conditional rank estimate.** At each sufficiently large indexed row satisfying the stated frame hypotheses, the joint image of the full source lattices has rank greater than one fifth of the ambient dimension. At least one word therefore has a nonzero pairing. Lean checks the full-lattice specialization with the complete type of `thmF_place` as an explicit hypothesis and checks the projection from `LatGeom` to a height-free rank interface.

The selected-family producer remains unresolved at `BesselId`. The source trace follows both branches of the separate `BadAt` estimate at the same base summand. The unconditional upper estimate applies at every word. The original D7 specialization and the interpretation of the stored height as an independently realized geometric quantity remain open in this audit.

[Technical note (PDF)](reports/P2-technical-note.pdf) · [Technical note (Markdown)](reports/P2-technical-note.md) · [P2 report](reports/P2-report.md) · [Reader note](reports/P2-reader-note.md) · [Bibliography](docs/bibliography.md)

## Reproduce P2

Use Git 2.53 or later, Python 3.11 or later, and an external copy of the original source at the audit pin.

```sh
git clone --bare --depth=1 --revision=40e56bab026552e089d7afcfeff08d2defb9c005 \
  https://github.com/leanprover-community/riemann-hypothesis.git original.git
```

Set `RH_SOURCE` to the path of that external repository, then run the checker from this repository.

```sh
python3 -B tools/verify_p2.py --source "$RH_SOURCE"
```

The source-only mode checks pinned spans and stored receipts and returns 3 (partial). For a fresh local Lean check on Linux, set `RH_PACKAGES` to the cached libraries at all revisions in the original dependency lock and `RH_TOOLCHAIN` to the Lean 4.33.1 toolchain directory. The runner uses Bubblewrap and GNU time.

```sh
python3 -B tools/verify_p2.py --source "$RH_SOURCE" \
  --packages "$RH_PACKAGES" --toolchain "$RH_TOOLCHAIN"
```

Exit 0 means the registered local replay passed. The original compiled RH environment was unavailable for P2. The run record lists exact checks, diagnostics and resource use. [Evidence ledger](audit/p2-evidence.json) · [Term receipts](results/p2-terms.json) · [Commands and measurements](results/p2-run.md) · [Open questions](audit/p2-frontier.json)

## Editions and prior checkpoints

The bibliography distinguishes three Nielsen inputs. N18 is the verified 18-page 25 November copy. The additional 17-page PDF supplied to the audit is N20, printed 20 November, with a different SHA-256. N17 remains the expected 17-page 25 November input, pending identification and verification in the audit environment. [Edition identities and references](docs/bibliography.md#nielsen-editions)

P0 maps the height comparison and its inputs. P1 traces the selected row and derives the conditional rank estimate at source level. Their reports, frozen protocols and run records retain their checkpoint context. [P0 report](reports/P0-report.md) · [P1 report](reports/P1-report.md) · [Source manifest](sources/manifest.json)

## Citation and licenses

Cite the technical note and use the repository version or commit for the accompanying artifacts. First-party code is MIT and original prose and figures are CC BY 4.0. [Citation metadata](CITATION.cff) · [License scope and attribution](docs/licensing.md)
