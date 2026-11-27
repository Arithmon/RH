# RH-HEIGHT-TERMINAL-BRIDGE-P1

## Abstract

Under the joint frame hypotheses at a sufficiently large selected row, the rank inequality in Alpöge's submission implies that at least one word has a nonzero pairing. This is an existential consequence of the pinned source. The source also assigns the definite-side witness and the base covolume estimate at the same indexed bundle. The upper estimate is unconditional in the word. Its proof uses both a numerical error budget and an estimate for the base lattice. Local Lean replay reaches the arithmetic definition, two norm identities and two asymptotic lemmas used to absorb the covolume loss. The terminal application and the geometric interpretation remain open to review.

The pin is `40e56bab026552e089d7afcfeff08d2defb9c005`. Each numbered reference below identifies source lines, a Git blob and a span digest in the ledger. E1 denotes source inspection. A derivation combining E1 observations is identified as such. Local E2 records types and direct constants after isolated elaboration. Local E3 records proofs checked against the pinned Lean and cached dependencies. [Five frontier decisions](../audit/p1-frontier.json) · [Evidence ledger](../audit/p1-evidence.json) · [Protocol](../docs/p1-protocol.md)

## P1.0 · Reading copy

The maintainer identifies N17 and N18 as editions of one paper and N18 as the latest available copy. We use N18 for P1. It has 18 pages, prints 25 November 2026 and hashes to `28b79f1cb531d375ad5164b96bdc66d6b23abf046ae29f49e962b1560cba7763`. The historical index lists multiple updates on 25 November and another on 26 November. The historical downloads checked returned HTTP 403. Of 107 local PDF candidates searched, the sole match to either expected digest was N18. N17 remains an expected hash in the P0 manifest. Its bytes and changes relative to N18 were not established. No archive version number has been assigned by timestamp alone. [Version history](https://philpapers.org/versions/NIEIOT-2) · [Input identities](../sources/manifest.json)

## P1.1 · Where the selected row comes from

1. The terminal literature application supplies a covolume theorem to the local-matching application. The latter builds `hL3` and passes it into the unramified-exponents constructor. That constructor strengthens the norm-extension condition for the open data. The strengthening maps each field, including `df`, through the same row monotonicity theorem. Upstream, `df` is the last component built from `weil_unitary_entries'`. The point-evaluation statement ultimately obtains this evidence from the bundle parameters. Its public wrapper abstracts over four literature inputs without referring to those four variables in the displayed lambda. [U01] [R01] [R02] [R03] [R04] [R11] [R12]
2. The joint linked-bundle constructor places `hl3` and `o.df` at separate projections. `row_rRows_stage0_alt` passes the latter to the last argument of `row_rRows_of_parts_alt`. Six bounds on the common constant and eight eventual scale thresholds are combined by maxima. At one admissible `(Fm,x,i)`, the first component of the pair is a record carrying covolume from the second scale bound. Its second component supplies definite-side evidence from the sixth. The covolume type mentions the base realization at level `false`. This identifies an indexed witness without selecting a numerical row. [R06] [R07] [R08] [U20]
3. `classSel` selects the family class and selection simultaneously with the row evidence. The hypotheses record copies that `rRows`. The shape adapter carries its definite-side component forward. `wire4F_alt` destructures the result at the same index, installs `ra.covol`, and feeds the same primitive package to the arithmetic and definite-side inputs. Inside the latter adapter, separate heterogeneous equalities identify the base and column data. The column-face equality and word tie identify `I.wU u` with `u`. The two row models retain different roles. [R05] [R09] [R10] [R12] [U08]
4. The column producer identifies the word types, the actual word, the weights and the framed evaluation at the matched subspace. It feeds the frame evaluation to the member-row constructor along with the kernel ties and size estimates. In the class-sum proof, the coordinate norm identity and the matrix sandwich identity are used at lines 49 and 74. Together with the restriction, level projection and principal-level identity they give an equality whose weak direction supplies the point-evaluation bound. Only the two named matrix identities were re-elaborated here. The separate period and kernel-factor estimates still carry mathematical content. [R13] [R14] [R15] [R16] [P0 supplier trace](P0-report.md)

## P1.2 · Which branch is occupied?

The source joins the family at the design-window and top-shape application. The top-shape proof supplies the divisor link and the global link on the same family class. The global link calls the link7/8 construction. Its body opens the chosen proviso and code, obtains the divisor and irreducibility links, proves fullness and rank, and calls frameRealF_of'' and frameF_of on that Fm. The resulting frame estimate is passed to linkCore alongside those links. [B20] [B21] [B22] [B23] [B24]

Fix a family with the joint frame, link, proviso, code, fullness and lattice hypotheses in the source, a positive common exponent CH and a sufficiently large scale x. Fix an index i in its fiber and put D = Fm.D x i. The basis on the target is the dual basis of D.div.RR. The source lattices are those of D.div.Nu u. In the retained block of the complex matrix Ball u the coordinate identity uses exactly the linear map B u = D.div.Bk u. InputSG concerns larger matrices Bf. The matrices supplied to the trace and deviation estimates are their products with the isometries Vr. The proof identifies these products with Ball before applying the frame theorem. [B01] [B02] [B03] [B04] [B06] [B07] [B08]

Write A for the cardinality of the ambient basis, k for the retained cardinality, and M for the supremum **in the lattice of submodules over the integers of the number field** of the images of the full source lattices under the restricted B u. Write r for the dimension, over the number field, of their joint span. The following specialization is our mathematical deduction.

- The full lattices span each source space, so their individual rank deficits vanish. Use them as Nt, take the deficit parameter ε = 0, and instantiate `thmF_place` at the same infinite place, bases, frames, Ball and positive weights. The projected inequality gives k − r ≤ (η + 4√e)A. It has no map-height premise. Its frame linear-algebra hypothesis has a named proof. In the archive's downstream call the actual Nt depends on a filtration parameter. Our full-lattice application is an additional use of the lemma. [B06] [B09] [B10] [B11] [B18]
- The ramified estimate supplies η = 5sg + 3√de and e = 2e₀ ≤ eB. With sg = x^(−CH), the shared threshold gives sg ≤ 1/20 and 3√de + 4√eB ≤ sg. The retained-cardinality estimate gives k ≥ (1−δ)A. LinkIRR and positive ez give δ ≤ exp(−x^(ez/7)) ≤ exp(−1) < 1/2. The ambient dimension is positive: if it vanished, all frame maps would be zero, contradicting the diagonal error bound with e ≤ 1/4 and positive total source dimension. The archive carries out this contradiction and separately constructs positivity of the selected row rank. [B02] [B03] [B05] [B06] [B07] [B15] [B17] [B19]
- Consequently r ≥ (1−δ−6sg)A > A/5. If every B u vanished, every lattice image would be bottom, hence r = 0. There is some word u and some pair of vectors on which B u evaluates nonzero. `BuRational` identifies that field value, under an injective embedding, with the complex pairing on the corresponding embedded coordinates. The rank fraction measures dimension. It gives no fraction of words. [B09] [B15] [B16] [Local controls](../controls/TerminalComparison.lean)
- The quantifier is “for each sufficiently large x and each index there.” The family includes an unbounded window of scales and an inhabited index fiber at every scale in that window. This yields indexed examples at arbitrarily large scales. The chain itself supplies selected indices via a covering choice. The argument gives neither a particular named word nor the result of the downstream case split for a particular filtered lattice. [B12] [B13] [B14] [B18]

The height guard already occurs in the jointly packaged hypotheses of `frameReal_at_of`. Extracting a rank consequence from other projections of that package does not prove that its entire producer is independent of the lower estimate. It does rule out the proposed all-zero interpretation on rows satisfying these conditions. [B04] [B06]

## P1.3 · Two inputs to the upper bound

| Step | Supplier at the selected row | What the input establishes |
|---|---|---|
| Base lattice | The literature call supplies `topCovolSlim2_use_alt_alt`. Its constructor invokes `topCovolG_alt_alt`, assembling Gram, recursive, truncation, bad-set, lambda, size, core and lower bounds. | `lcv_le` controls the base log covolume divided by the base dimension for each summand. Its threshold uses exponential decay to absorb two polynomial losses and a constant. [U01] [U02] [U03] [U04] [U05] [T06] |
| Selected base to slope | The linked L3 proof chooses a compatible point and invokes the covolume estimate on its point and ties. The primitive package receives the selected base L3 in `hP.covol`. | `IndefSide.boundsMu` invokes the divisor slope bound using determinant and lattice data and sums the individual L3 bounds over the summands. The base slope proof rewrites the dual lattice measure. [U06] [U07] [R08] [R10] [U08] [U09] [U10] [U11] [U12] |
| Arithmetic budget | `arithClause_rec` calls `arithAt_rec` at the row's word/code and letter size. It sets scale s=1, bd constant at divSize L Ce, c13=Ce, cG=2, and cD from the degree bound (the wire uses 2+9 max(Cd,0)). | `arithAt_scale3.l3` pairs the level-three estimate with `error_bound_closed_numbers`. The latter calls `errB_of_units`, uses card J=m, sums E1 and E2, and absorbs coefficients using C+2+C+(Ce+cD)+1 ≤ ce. [R10] [U14] [U15] [U16] [U17] [U18] |
| Scalar consumer | The same existential `hA.l3` supplies El3 and both proof projections. `divClausesR_of` combines base slope, passage to the column model and the aggregate bound. | The inequality El3 + LG + Σ(E1+E2) + E3 ≤ R.errB pays for the aggregate. The definition of the right side reads exactly six record fields. The numerical bound itself also uses the hypotheses of the record. The final call to `R.divIneq` uses the aggregate at every word. [U19] [U13] [T05] [H01] |

One concrete remaining estimate is `BadAt p j`: the bad lattice rank is at most 3 exp(−x^(ez/7)) times the type lattice rank, on the same realization and summand. The covolume proof consumes it in the good-slope comparison. The terminal assembly names `liftBadSet_of_deep_size_flatDeg_share` as supplier. Its derivation and its specialization to the chosen summand warrant further checking. The analytic absorption lemma alone cannot supply a rank bound. [U21] [U05] [U03]

## P1.4 and P1.5 · Executed Lean scope

The final run accepted ten declarations. The five archive targets were the framed norm identity, the matrix sandwich identity, RecNums.errB, tendsto_exp_mul_rpow and exists_loss_le. The five first-party targets were fixedHeight, existsHeight, zeroWordCounterexample, positiveJointRank and nonzeroEvaluationOfRank. The last proof takes the positive finrank of the field span of the joint lattice image and produces a word and two vectors with a nonzero evaluation.

The input is constructed in memory from the pinned blobs. It contains original declarations with the necessary local definitions, Mathlib and first-party controls. The receipt separates direct type constants from direct body constants and includes the transitive standard axiom inventory. `#check` output is available using `--show-types`. The work trusts locally cached Mathlib objects, checks the nine package checkout revisions against the upstream lock and checks the Lean build ID. The replay does not rebuild Mathlib or identify the original compiler-generated RH proof terms. [Runner](../tools/verify_p1.py) · [Receipt](../results/p1-terms.json)

For a fixed D,L,C,Cabs, the local interface preserves three conditions: lattice inclusion at every word, the installed height bounded above at every word, and its lower bound when the map is nonzero. In the control, take `stored` to be D.div.h, `offset` to be muDual − Fo, `lower` to be htMap in the displayed source bases, and `cap` to be MAIN plus the two original errors. Commutativity and associativity realign the upper inequality. The equivalence holds for each fixed choice of constants, so they can remain outside the word quantifier. Allowing a free height instead gives the weaker combined guarded inequality with canonical witness cap − offset. A zero-guard example distinguishes these two conclusions. No full dependent adapter has been checked against `WordFacts`. [H01] [Control statements](../controls/TerminalComparison.lean)

## Decision, review and next lot

| P0 frontier | P1 decision |
|---|---|
| F01 | Selected index, package and word ties located at E1. The complete estimate on period and kernel factors has not been replayed. |
| F03 | Mathematical existential on sufficiently large indexed rows under joint frame hypotheses. Generic rank and evaluation controls are local. The entire D7 specialization and a prescribed filtered branch remain unchecked. |
| F02 | Source suppliers identified for both the arithmetic budget and the base covolume. One decay premise locally checked. The bad-lattice rank input remains a precise frontier. |
| F04 | Fixed-height and free-height comparison distinguished locally. A reverse inequality identifying the height with the geometric quantity remains open. |
| F05 | Direct constants and axioms for the local extract are available. The terminal compiled graph remains blocked by the absence of matching RH objects. |

An independent model reviewer followed the rank and matrix argument from the pinned tree. It corrected two tempting inferences: the distinguished word used to prove a dimension positive need not itself have nonzero pairing, and an arbitrary real scale need not have an inhabited fiber. Its review covered the source derivation. The reviewer also verified the fixed scale and error coefficients, the two projections of the level-three witness, and the definition of the bad-lattice rank bound. On review we added the family-to-frame constructor chain and distinguished the two fields of the selected pair. The local Lean replay was performed by the primary auditor. Human mathematical review is pending.

Relative to the Toledo material identified in P0, this checkpoint adds a reproducible path from the joint row selection to the two suppliers, an existential rank argument at that row, and a local extract on both sides. It makes no priority claim beyond the inspected material. The outcome weakens an all-zero explanation of the guarded comparison under the displayed hypotheses. It leaves Nielsen's question about the geometric account open. The upper estimate still requires evidence even on a zero word. [P0 prior-work comparison](P0-report.md) · [Reader note](P1-reader-note.md)

The next bounded experiment is to check the full-lattice specialization of `thmF_place` against a trusted export of that declaration and its frame interface. For the unconditional side, inspect just the producer of `BadAt` for the same point and summand. Either experiment can proceed independently.

## Reproduction

With a local bare original checkout, Python 3.11+, and Git supporting `--no-lazy-fetch`, run:

```sh
python3 -B tools/verify_p1.py --source "$RH_INPUTS/original.git"
```

This verifies the registered source spans and exits 3 (PARTIAL). Full local replay on Linux requires Bubblewrap, GNU time, the pinned toolchain directory, and a Lake packages directory containing caches at the revisions in the upstream lock:

```sh
python3 -B tools/verify_p1.py --source "$RH_INPUTS/original.git" \
  --packages "$RH_PACKAGES" --toolchain "$RH_TOOLCHAIN"
```

Exit 0 verifies all registered spans and the local term receipt. Exit 1 signals a mismatch or failed check. Exit 2 indicates a missing executable or timeout. The child gets one CPU, a 16 GiB address-space limit and 180 CPU seconds, with a 240-second wall timeout. It receives only the OS runtime, toolchain, compiled libraries and in-memory input, in new namespaces without network access. [Measurements and attempts](../results/p1-run.md)

[R01]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SiegelEisensteinSecondTermHypotheses.lean#L55-L73
[R02]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/HypothesesNonemptyOfUnramifiedExponents.lean#L41-L61
[R03]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/OpenAndLinkedOfStrongerExtension.lean#L28-L33
[R04]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/OpenOrbitOfUnramifiedExponents.lean#L65-L76
[R05]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/NonemptyHypsOfAllRows.lean#L46-L85
[R06]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/LinkROfIsLinked.lean#L79-L86
[R07]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TupAllUsedAtPart.lean#L46-L66
[R08]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/RowRRowsOfParts.lean#L21-L63
[R09]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ShapeOf.lean#L24-L31
[R10]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/Wire4F.lean#L48-L92
[R11]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/PointEvaluationSideStatement.lean#L13-L15
[R12]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/PointEvaluationSide.lean#L49-L88
[R13]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/RowsUOfColPinsStatement.lean#L13-L14
[R14]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/RowsUOfColPins.lean#L19-L84
[R15]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ClassSumLeFrameNormSqGoodPart.lean#L30-L83
[R16]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/FramesTildeGammaValues.lean#L55-L97
[B01]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L519-L531
[B02]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L538-L568
[B03]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L596-L646
[B04]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L696-L723
[B05]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L1424-L1468
[B06]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/FrameTraceRatioFinEquiv.lean#L69-L77
[B07]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/FrameTraceRatioFinEquiv.lean#L149-L160
[B08]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/JointDModelAppliesUnitLattice.lean#L242-L252
[B09]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L35-L67
[B10]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/FrameHermSharpB.lean#L102-L105
[B11]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/FrameLinearAlgebraFirst.lean#L77-L83
[B12]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/FamCore.lean#L76-L84
[B13]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/FamCore.lean#L138-L142
[B14]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/LossesSmallShares.lean#L86-L99
[B15]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalTheoremInputs.lean#L55-L92
[B16]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/RhoDetPrimeEqMuTildeMulChiPow.lean#L364-L365
[B17]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/LevelLetterCocycles/ThetaScalarFamilyOfEigenvalue.lean#L309-L314
[B18]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L304-L325
[B19]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L176-L192
[B20]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/DesWin.lean#L27-L31
[B21]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopShape.lean#L35-L55
[B22]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/LinkGl.lean#L25-L31
[B23]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/LogXLowerFamilyOfTheorems.lean#L60-L75
[B24]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/LinkMin.lean#L701-L737
[U01]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean#L810-L814
[U02]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopCovolSlim2Use.lean#L16-L22
[U03]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopCovolG.lean#L39-L58
[U04]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/CovolXOfSteps.lean#L16-L40
[U05]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/CovolumeFromGramAndBounds.lean#L39-L84
[U06]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/LinkedBundlesL3OfOpen.lean#L31-L46
[U07]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EventualL3OfCovolume.lean#L14-L20
[U08]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/PtKOfReal.lean#L19-L25
[U09]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/IndefiniteReal/PrimitivePackageFullHecke.lean#L29-L37
[U10]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/IndefiniteReal/BaseLiftsPackageOfPrimitiveLinks.lean#L288-L337
[U11]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/IndefiniteForms/IndefUse.lean#L271-L334
[U12]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/DivisorInequality/DivisorInequalityProofs/BaseLevelBoundsWithCovolumeHolds.lean#L47-L69
[U13]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/Divisibility/ConstantGeTwentyEight.lean#L211-L245
[U14]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/Divisibility/ArithClauseRec.lean#L22-L63
[U15]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/Divisibility/EigenvalueSumLeClosedOf.lean#L1994-L2033
[U16]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/Divisibility/EigenvalueSumLeClosedOf.lean#L224-L269
[U17]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/Divisibility/EigenvalueSumLeClosedOf.lean#L170-L200
[U18]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/Divisibility/DivisionHeightBoundStatement.lean#L846-L865
[U19]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/Divisibility/ConstantGeTwentyEightAlt.lean#L62-L75
[U20]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/GeometricWeakTies.lean#L32-L37
[U21]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Divisors/CovolXOfCovol.lean#L69-L71
[H01]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/Divisibility/RecBridge.lean#L128-L133
[T05]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/Divisibility/Inputs.lean#L205-L208
[T06]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/CovolumeFromGramAndBounds.lean#L17-L34
