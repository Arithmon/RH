# What does defining the height actually buy?

One part of the objection is directly visible in Alpöge's original Lean source. A constructor puts a formula in the height field, so the proof that the field equals that formula is immediate. That observation tells us how the number was chosen. It leaves a further question about why it bounds anything.

At the comparison we inspected, the program must still show that a lattice maps into the appropriate dual, that the height of a **nonzero** pairing is at most the chosen number, and that this number plus a dual slope obeys a separate upper bound. We followed one input to the first inequality. A source lemma computes the real part of an evaluated vector’s inner product with itself. A class-sum calculation identifies this quantity with the squared coordinate norm in the specified frame, which supplies the required weak inequality. The step also needs compatibility of the frame and the evaluation. This calculation covers one input to the bound. The record identifying the frame for the particular row used by the final theorem still needs to be traced.

Adriazola's overview calls the chosen number the height of a period map. Section 15 explicitly defines a number that bounds the map height when three hypotheses hold. The distinction matters even if the deduction needs only an upper bound.

**One question for a reader of the reconstruction:** At the selected word and in the same frames, is equality with the period-map height intended, or does the accounting argument use only the upper bound in section 15?

The evidence here comes from pinned source text and small first-party experiments. Nielsen's available 18-page edition is identified separately from the requested 17-page edition. The checkpoint leaves the global objection unresolved. [Reproduce the observations](../README.md#reproduction) · [Follow the exact obligations](P0-report.md).
