# Frozen protocol · 2026-11-26

The first commit freezes Q1–Q6, N01–N11 and the expected experiments, before source inspection. Changes require a dated amendment. First session stops after one local experiment and a reviewable checkpoint. Publication requires separate maintainer approval.

PASS only when input identity and scope are recorded, target revision verified, and prior-work overlap explicitly assessed. If sources cannot be accessed, mark the corresponding scope `BLOCKED_SOURCE`. Do not silently use a moving branch, nor use a newer compiled environment to audit the original source.

### Resource policy

- First inspect sources and local toolchain availability. Use Linux/VM or restricted offline sandbox for executing third-party Lean code and tools; no credentials or private workspaces mounted into it. Do not run arbitrary external build commands outside containment.
- Do not start a full RH build, full Comparator run, or full proof export. Do not download the entire compiled cache unless separately approved. Prefer small dependency slices, existing verified exports/caches if already locally available, or a supplied trusted proof-term extract; state exact trust limitations. A source-only result remains valid as a source-only result.
- Default limits: 8 CPUs, 32 GiB RAM, 20 GiB additional disk for the audit workspace, 30 minutes per expensive probe, 2 hours cumulative expensive computation. If local capacity is lower, lower the limits. Stop before any excess or paid/cloud resource use. No unbounded normalization, repeated imports of `Main`, or uncontrolled recursive graph traversals. Check cache/toolchain availability before spending resources.
- Cache identity must match source commit, toolchain and dependency lock. Existing cache inspection is not fresh kernel replay. Record the command, environment, exit code, timeout, peak resource usage where measurable, source hashes and resulting artifact hash. Keep raw logs outside public Git unless small and licensed/appropriate.

## 3. Evidence policy and frozen claim ledger

Each claim record must include: unique ID; verbatim or closely paraphrased claim and PDF page/section; scope and source revision; exact qualified names; file/line links and blob hash; evidence level; observations; alternative explanations; limitations; verdict; reviewer; artifact IDs. A machine result may not be silently promoted into a mathematical judgment.

Evidence levels (not interchangeable):

| Level | Meaning |
|---|---|
| E0 | Source statement or third-party assertion only |
| E1 | Reproducible source-text inspection, definition and call-site map |
| E2 | Exact elaborated types and proof/definition dependency evidence in a pinned environment |
| E3 | Local kernel-checked experiment or interface lemma (with axiom inventory) |
| E4 | Independently checked local experiment or reviewed mathematical interpretation |

Record source-only search coverage, not a claim of exhaustiveness over Lean elaboration. A hash verifies artifact identity, not correctness. A passed mutation suite is not a proof of soundness. Use `SUPPORTED`, `CONTRADICTED`, `PARTIAL`, `UNRESOLVED`, `BLOCKED` per claim, plus evidence level. `UNRESOLVED` is never equivalent to false. Use distinct codes for formal validity, representation fidelity, and explanatory relevance.

Freeze `claims.json` before running tests. Minimum rows:

| ID | Nielsen claim / exact question |
|---|---|
| N01 | `anyGeometry` is constant True; `GeoCl.base` accepts it. |
| N02 | `SExt.none` provides a trivial extra extension datum; distinguish from the geometry predicate. |
| N03 | The actual divisor witness uses degenerate objects, empty/trivial index types and a zero section map. Verify which instances/fields are on the live route. |
| N04 | `MjAre`, `LamAre`, `kapR` are satisfied by copied definitions. |
| N05 | Substantive row-side `InGeo` and divisor-side geometry are not identified on the relevant path. |
| N06 | Listed geometric extraction lemmas are unused on the terminal proof route. |
| N07 | `setDiv` installs `hExpl6`; `h_eq` is reflexivity or transported from it. |
| N08 | The lower/upper comparisons operate on the installed height and separate numerical inputs. |
| N09 | Removing/replacing the geometry leaves the relevant proof valid; removing/changing height breaks compilation. Split these into separate reproducible experiments. |
| N10 | The installed height entails a tautology rather than a proof of RH. Evaluate against actual quantified statements and proof-producing dependencies, not names. |
| N11 | Appendix A reproduces the alleged failure mode. Check its complete theorem type and explicit `hRH` premise; distinguish illustrative model from reproduction of a closed RH proof. |

The paper itself states separate numerical bounds in §§7–8, including roughly forty estimates in `DivInputsR`; its discussion on p. 12 explicitly eliminates the height between two inequalities. This is a lead, not a verified count or conclusion. The paper's appendix is conditional on RH. Correctly account for these concessions when steelmanning the objection: it could still reveal a mismatch in the *explanation* even if the proof is logically valid.

## 4. Calibration — P0.1 (before RH experiments)

Use the public K7 cases as calibration references, and build small original Lean controls in the pinned toolchain. At minimum:

- C1: valid inequality using a deliberately defined intermediate `h`, with definitional equality by `rfl` and an independent proof of the necessary inequality. Mutating `h` alone may break compilation without implying circularity.
- C2: same syntactic appearance but a premise explicitly assumes the target (a conditional theorem); detector must report the premise, and a proposed closed version without evidence must fail. Reproduce the logical structure of Nielsen's Appendix A using original toy code, not a purported proof of RH.
- C3: `True` field and an unused projection; compare against a field that supplies a genuine premise. Include a field whose type participates in dependent data even when a proof is proof-irrelevant.
- C4: vacuous universal statement over `Empty` and implication with an impossible antecedent; contrast with a valid lemma that legitimately uses such a domain. Do not globally label all vacuity as error.
- C5: a copied numeric field vs a bound proved from a function of that field. Demonstrate that common provenance does not establish circularity.
- C6: an equality to an explicitly defined surrogate vs a claimed geometric quantity. A mismatch in a prose-to-type contract should be flagged by a supplied semantic specification, not magically inferred from names.
- C7: harmless unused assumption vs an essential assumption, plus a wrapper that hides a transitive project axiom. Detect the exact dependencies; include standard Lean axioms separately.

Use small examples with explicit expected pass/fail outcomes. For compiler-negative tests, use isolated files and confirm the relevant error, not just a nonzero exit (missing imports and syntax errors are not success). Ensure the detector catches planted failures and does not flag C1 as a tautological proof. Pin tool version, log test commands. Add checks for truncated traversals, unresolved names and intentionally stale artifacts. Never report a test as executed if it was merely written.

Use historical examples solely to calibrate the distinctions between a local theorem, its mathematical interpretation and an application.

Gate P0.1: controls produce expected outcomes for every executed test; no false promotion of conditional/local results; tool limitations documented. If Lean is unavailable, record `BLOCKED_LEAN`, keep source tests separately, do not label this gate fully passed.

## 5. Trace the real RH route — P0.2

Start from `riemannHypothesis` and resolve exact full names and locations rather than trusting unqualified names from the paper. Trace the route via `rhOfAll`, `allChi`, `everyCharacter`, `everyCharacter_of_row`, `every_character_of_literature_of_vWin`, `every_character_of_theta_integrals_local_matching`, `every_character_of_green_v_win`, `zero_free_all_of_green_v_win`, `zeroFreeAll_of_topG`, `forall_goal_of_shape_of_hyps`. Names are search seeds, not presumed edges. Check the alternate `everyE2`, `plugAll`, `shapeWin` routes only to distinguish them from the live term.

Focus on `shape_closed_link_n_of_green`, `nonempty_hyps_definite_side_of_closed_bound`, `closed_linkDIVt_of_closed_bridge_kernel`, `topDesWin`, `wire_sel_alt`, `wire4F_alt`, `ptK_of_real_alt`, `linkDIV_at_words`, `slope_bound_of_word_facts`, `divClausesR_of`, `WordFacts`, `DivInputsR`, `setDiv`, `divTr`, `hExpl6`, `h_eq`, `bkOf`, `htMap` and the builders of `Fm`, `TopG`, and `ChainTied` relevant to these obligations. Validate actual call order and implicit arguments. Relevant paths from Nielsen include `RecBridge.lean`, `SetUnipotentTranslate.lean`, `ConstantGeTwentyEight.lean`, `TopShape.lean`, `Wire4F.lean`, `TupPinsOfMuIsW.lean` and `OverIx.lean`; resolve from the pinned tree.

### Two separate graphs

1. A source-navigation graph: deterministic search over the pinned tree, qualified declaration candidates, cited line spans, definition/projection sites, and search logs. Source references are not proof-term edges.
2. A compiled graph if available: use Lean environment or verified export to traverse constants in declaration types and values, distinguish theorem/definition/constructor/axiom/projection references, and record direct edges and bounded transitive reachability. Reuse existing extraction tools where appropriate; validate against controls. Track type edges and term edges separately. Include implicit arguments, generated recursors, dependent projections and names after elaboration. Inspect lambda/let-bound hypotheses and application sites when needed. Axioms alone are not a complete dependency graph. Do not equate syntactic presence with essential logical use; proof irrelevance and dependent types complicate the inference. If a body is opaque, unavailable or omitted, mark the frontier rather than interpreting absence as non-use.

Default first graph slice: target route plus the named divisor/height obligations; maximum 10,000 expanded declarations, depth 30, and only the resource budget above. Record total discovered vs expanded, opaque/unresolved/missing nodes, truncation and stopping reasons. Permit targeted extensions only to discharge a recorded frontier item within budget. No claim of complete reachability if truncated. If unable to load the pinned full theorem environment, report which edges are verified at which level and do not claim terminal reachability for source-only edges.

Gate P0.2: exact target statements and pin, actual route separated from alternate routes, reproducible paths for all asserted edges; unresolved boundaries explicit. A partial graph is a partial result, not a failed scientific contribution.

## 6. Height and inequality provenance — P0.3 (priority)

This is the central deliverable. For each occurrence of `hExpl6`, `div.h`, `Fm.h_eq`, row-side lattice, period pairing and copied constants, record producer, definition, transport, consumers, and semantic interpretation. In particular inspect the formula in §7 and the `setDiv` call, rather than inferring the meaning of a field from its name.

Construct an obligation table for the lower and upper comparisons, beginning at the exact Lean types of `WordFacts` and its construction. The paper uses the schematic inequalities

```
P <= h
mu + h - Fo <= MAIN + error
```

This schematic notation is NOT the specification. Nielsen also records a nonzero guard for the pairing bound. Preserve all cases, guards, strictness, quantifiers, typeclass instances, metrics, coefficients and uniformity conditions in the actual statements. Track how the zero-pairing case is handled, whether the relevant branch is nonempty, whether bounds refer to the same object, and what subsequent steps require.

For every premise of each bound, identify the exact supplying term or theorem, expand `DivInputsR` field-by-field (actual count, not assumed forty), distinguish assumptions introduced at a local lemma from their producers at the terminal call site, and trace the most critical sources of numerical content. The field list must not be mistaken for proof of their contents. For each bound classify:

- definitional transport / reflexive equality;
- arithmetic or analytic estimate with checked producer;
- structural assumption with checked supplying term;
- dependence on geometric/automorphic statement requiring expert reading;
- unused/phantom field, where established;
- open frontier with precise residual proposition and reason.

Search for target assumptions (RH, GRH, zero-free statements, equivalent inequalities/definitions) in types, local binder premises, and supplying terms. Name matching is only a lead; unfolding and dependency/context analysis are required. A premise related to RH is not circular if proved independently. Conversely, no direct occurrence is not proof that no equivalent target was assumed. Establish where each local condition is discharged, rather than arguing that a closed terminal theorem cannot possibly contain any problem in its human interpretation.

Create `dependency-frontier.json` and a compact table with exact types, premise origins, evidence grade, and residuals. The highest-priority unresolved node is the earliest essential estimate for which the supplier has not been traced. Do not spend the budget expanding irrelevant wrappers while an essential supplier remains unexamined.

Gate P0.3: both inequalities and all immediate premises identified; each supplier located or explicitly unresolved, with pinned evidence. Claim autonomous justification only to the extent proved. Do not declare a globally noncircular proof from this gate alone.

## 7. Mutations and factoring — P0.4 (conditional on environment)

First document the baseline (original theorem statement, source hashes, dependencies, local build or cached environment provenance). Perform experiments in isolated copies, one edit at a time. Record exact diff/hash, commands, expected outcomes registered before execution, actual diagnostics, resources and the strongest conclusion justified. No `sorry`, new axioms, trust-check disabling, weakened statements, or hidden new premises on a positive result. Compare the actual elaborated target type and axioms after each relevant mutation. Where a complete build is infeasible, say `LOCAL` or `NOT_RUN`, never `RH_STILL_COMPILES`.

| ID | Experiment | Valid interpretation |
|---|---|---|
| M01 | Replace the already-trivial geometry witness with another appropriate inhabitant, or factor out the `True` premise locally. | Local dispensability if equivalent local target and assumptions verified; not global geometry irrelevance. |
| M02 | Separately alter the extension-data slot (`SExt.none`), if type-correct and meaningful. | Distinguish data plumbing from geometry; not evidence of circularity. |
| M03 | Replace the predicate by `False` (negative control where well-typed). | Impossible constructor/premise, expected failure; not evidence against original proof. |
| M04 | Remove or perturb the height assignment without repairing downstream definitions. | Baseline dependency on the assignment, not logical circularity. Classify precise failure. |
| M05 | Factor the comparison over an abstract height and explicit inequalities; prove the correctly guarded algebraic combination. | Valid local lemma, conditional unless premises separately discharged. |
| M06 | Attempt a checked adapter from original exact inputs to the abstract comparison, including required cases, metrics and uniformity; remove nominal geometry only if type-correct. | Local interface simplification if theorem and assumptions preserved. |
| M07 | Perturb a genuine premise or bound in a synthetic or local reproducer with a known counterexample. | Specific failure-mode sensitivity. Do not expect arbitrary stronger bounds to fail if mathematically true. |

For an actual theorem-level substitution, record precisely what is rechecked: local declaration, downstream local module or full terminal theorem. Do not equate proof-term reachability with necessity of a hypothesis; the proof may have alternatives. Do not infer absence of dependency merely from proof irrelevance or erased runtime code. Do not treat M01/M04 asymmetry as proof of tautology. Any repair is a new experiment, not a retroactive pass of the original mutation.

If M05 yields only an elementary transitivity lemma, state that it is a control, not an original RH contribution. The interesting result requires M06 or an independently informative provenance frontier. Stop before rewriting the full development. If compilation is impossible, deliver exact source-based obligations and original small controls; do not fake a Lean replay.

## 8. Crosswalk to human reconstruction — P0.5

Compare the actual interface used by the original proof with Adriazola's pinned reconstruction. For each relevant statement, record manuscript section/theorem/label, exact formal declaration and type, assumptions, and correspondence status (`EXACT`, `BRIDGE_NEEDED`, `ANALOGY_ONLY`, `UNRESOLVED`, `MISMATCH`). Source-level observations must be qualified if compiled data are unavailable. Separate source-fidelity issues from missing classical proofs in the reconstruction.

Specifically ask whether a genuine geometric realization of the divisor is a required hypothesis of a particular mathematical exposition, a convenience for proving numerical estimates, an unused generality of the formal interface, or necessary elsewhere in the proof. Distinguish removing one nominal divisor field from removing all geometry in RH. Do not substitute the general mathematical interpretation of Arakelov height for what `div.h` actually denotes without a proof of the bridge.

For any claimed mismatch give a precise before/after statement or a concrete counterexample to the stated bridge, with conditions. Prefer a question suitable for Adriazola's issue tracker over an accusation. If the contribution duplicates existing reports, document that and narrow to the novel edge, adapter, or discrepancy; if no new evidence remains, recommend stopping or publishing only a clearly labelled reproduction.

## 9. Independent review and decision — P0.6

Use a genuinely independent reviewer/context if available; do not present self-review as independent. Ask the reviewer to try to falsify our strongest conclusions, including those favourable to Nielsen and those favourable to Alpöge. Supply the frozen contract and artifacts, not a desired verdict. Replay controls and sample high-impact evidence. Check source pins, exact theorem types, hashes, guards, graph truncation, private-data leakage, licensing and claims in README. If possible have a human Lean/math specialist review unresolved interpretations. Record unreviewed items honestly.

Separate outcomes:

- **A — strengthened objection:** a concrete semantic bridge is missing, or a specific essential numerical premise has a problematic origin. Distinguish a reconstruction mismatch from a formal problem. An actual formal-invalidity claim requires evidence of a wrong closed target, extra hidden assumptions or a trust/kernel/checker failure, or equivalent decisive formal evidence; mere degeneracy or a missing geometric explanation is not enough.
- **B — weakened objection:** identify the separate suppliers of the disputed estimates and show why the local numerical deduction does not require the claimed geometric identification. State the exact checked scope and remaining dependencies. Do not assert that all of RH has been explained.
- **C — unresolved:** identify the precisely stated smallest useful frontier, what has been reproduced and what is blocked. No verdict on the unresolved mathematical content.
- **D — reproduction only:** no new finding beyond prior work; document delta assessment. Do not inflate an elementary lemma or already-published audit as novel.

Mixed outcomes are expected: e.g. N01 supported while N10 unresolved or contradicted *as an inference*. No single green/red score. Claims may be downgraded on review. Freeze revisions and amendments, including failed attempts and resource stops. If the audit supports Nielsen's criticism of exposition, report that even if the closed theorem remains formally certified. If her conclusion is unsupported, show precisely where the inference fails, without attributing motive or incompetence.

### Required artifacts for review

- `README.md`: short scope, original attribution, exact supported findings, what is not established, links to report and reproduction instructions. No "RH solved/refuted by Arithmon" language.
- `docs/protocol.md`: frozen gate criteria, amendments and resource policy; `sources/manifest.json`: all exact input identities.
- `audit/claims.json`, `dependency-frontier.json`, `semantic-crosswalk.tsv`, `mutations.json`: validated schema, evidence links, explicit omissions and statuses. Include logs or hashes and how to obtain the original sources legally.
- `reports/P0-report.md`: neutral report with abstract, research questions, evidence levels, prior work/delta, methods, exact results, limitations, counterarguments and open obligations. Clearly mark external verification vs our own execution.
- `reports/P0-reader-note.md`: one-page plain-English note for any reader, with one central finding, one precise question and a link to the reproducer. Nielsen gets this first, but text must work equally well for Adriazola or a Lean maintainer. Do not send it.
- A single documented command for *our* checks, e.g. `python3 tools/verify.py --quick` (implement if appropriate), with exit statuses for PASS/FAIL/BLOCKED/PARTIAL and explicit list of what was executed. Source-only quick mode must never claim Lean replay. If a full local mode exists, document requirements, pinned external paths and resources.

### Publication gate (human approval required)

At least one meaningful new checked finding or reproducible frontier; exact source pins; calibrated controls or explicit limitations; no overstated claim; independent reviewer findings recorded; no private or unlicensed material; clean repro instructions and known limitations. If not met, keep private or seek review. The maintainer decides visibility and any public communication. Do not wait for Nielsen's endorsement to make a scientifically valid result public, but do not contact anyone without authorization.

