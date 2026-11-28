# Does the height comparison ever see a nonzero pairing?

For each sufficiently large indexed row satisfying the frame hypotheses in Alpöge's submission, the formulas imply that at least one word has a nonzero pairing. Such rows occur at arbitrarily large scales in the family's window. This narrows a question left open in P0: the lower height estimate is conditional on a nonzero map, and there is evidence that this condition is met.

The reason is a dimension count. On each such row, take the images of the word maps on their full source lattices. Their joint span must have more than one fifth of the ambient dimension. If every map were zero, that dimension would vanish. The count does not identify a word or say how many words work. It also does not determine the branch taken at a particular step of a downstream filtration.

There is a second constraint even for a zero word. The installed height must satisfy an upper inequality that uses the covolume of the base lattice. We traced the selected row's covolume estimate to a proof with eight inputs. One of them bounds the relative rank of a specific bad sublattice. A separate arithmetic argument pays for the sum of the error terms.

**Question for mathematical review.** Can the full-lattice rank argument be checked directly at the selected family instance, with the same retained frame and word maps, using a bounded extract from the original Lean environment?

The row identification and specialization were read from the pinned source. The local Lean checks cover selected intermediate lemmas and first-party controls. The geometric identification of the height and the terminal proof term remain open in this audit. [Derivation and reproduction commands](P1-report.md)
