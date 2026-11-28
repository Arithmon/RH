## Bibliography

### Submission and studies

- **Levent Alpöge.** *Remark*, 20 November 2026. Original announcement and Lean archive. This audit uses the source at commit `40e56bab026552e089d7afcfeff08d2defb9c005`. [Announcement](https://alpo.ge/remark.pdf) · [Pinned source](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005)
- **Luke Sernau, with colleagues at Anthropic and Claude.** *GRH for Dirichlet L-functions, in Lean 4*, 25 November 2026. The compact and readable rewrites at `72fead102f663d5c7a407964a13dc0cf9d977207` preserve the five challenge statements and constitute separate source material. [Pinned rewrite](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207)
- **Michael Rubinstein.** *The Alpöge–Claude proof of the Riemann hypothesis explained for the Riemann zeta function*, working draft v2, 22 November 2026. *An outline of the shortened proof of the Riemann Hypothesis*, v1.5, 27 November 2026. The first studies the original development and the second the rewrite. [Expository papers and version details](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)
- **Jimmie Adriazola.** *RH-Alpoge-Reconstruction*, 24 November 2026 snapshot, especially §15 on heights. [Pinned manuscript section](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec15_heights.tex)

### External verification records

- **Andrew V. Sutherland.** Verification records for the original and shorter Lean developments, both updated 27 November 2026 at 17:27 UTC. The original record reports successful Comparator checks against the canonical challenge and documents separate checks of arithmetic consequences. The shorter-proof record reports successful paranoid Comparator runs for the compact and readable variants, and checks of the Schoenfeld bound and its equivalence to RH using the compact variant. Its readable run on the smaller machine stopped without a verdict. [Original verification](https://math.mit.edu/~drew/grh/) · [Shorter-proof verification](https://math.mit.edu/~drew/shortgrh/)
- **Michael Rubinstein.** Independent verification records for the original submission and Sernau's compact rewrite. The original record covers compilation, axiom inventory, module replay and nanoda. The compact record includes paranoid Comparator results. [Original checks](https://mrubinst.github.io/grh-lean-verification/) · [Compact checks](https://mrubinst.github.io/grh-lean-compact-check/)
- **Carlos Toledo.** *Checking Alpöge’s Lean release on RH and Dirichlet GRH*. Reports source and statement checks, kernel runs, a height-dependency census and a Comparator run stopped without a verdict. [Audit report](https://carlostoledo.co/reports/alpoge-grh.html)

These checks concern their respective formal artifacts. P2's claims and local replay scope are documented separately in the pinned audit. [P2 report](https://github.com/Arithmon/RH/blob/b0942046a7c33708d0f3e229e2441f9d086a0575/reports/P2-report.md)

### Nielsen editions

**J. L. Nielsen.** *The Invalidity of Alpöge’s Proof of the Riemann Hypothesis*. Edition identifiers below refer to supplied or registered PDF inputs. [Paper record](https://philpapers.org/rec/NIEIOT-2) · [Version index](https://philpapers.org/versions/NIEIOT-2)

- **N20** · printed 20 November 2026 · 17 pages · supplied during P2 and verified. Subtitle *Vacuously true geometric and lattice witnesses in the Lean formalization*. SHA-256 `d1f4378c90d98c7a0504364f83392dce3264b0672255c19b03fd15fd2607ba6d`.
- **N17** · registered 25 November 2026 input · expected 17 pages · pending identification in the audit environment. Expected SHA-256 `ddb41b45cc430cd7ee586935c555f6cba8de930c128d5db3716ffdb0de99ebaa`.
- **N18** · printed 25 November 2026 · 18 pages · supplied and verified, used as the main reading copy. Subtitle *How the Height Comparison Reduces the Argument to a Tautology*. SHA-256 `28b79f1cb531d375ad5164b96bdc66d6b23abf046ae29f49e962b1560cba7763`.

P2 compares N20 with N18. A match to N17 still requires the exact PDF bytes. [Pinned edition comparison](https://github.com/Arithmon/RH/blob/b0942046a7c33708d0f3e229e2441f9d086a0575/reports/P2-report.md#p20--inputs)
