# A question about the source of the divisor height

Dear Jenny,

In the inspected constructor, h_eq is definitional. The code installs hExpl6 in the height field. We agree that this assignment does not identify an independently measured geometric height. At that field value, the archive still asks for a map-height inequality guarded by a nonzero pairing and a separate upper estimate at every word. [WordFacts at the original pin](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/Divisibility/RecBridge.lean#L128-L153)

We followed the full-lattice images of the pairing maps on one indexed row at a time. Under the displayed joint frame conditions, the projected rank inequality gives a joint image of rank greater than one fifth of the ambient dimension. Thus at least one word has nonzero Bk on each sufficiently large indexed row under those conditions. This is a conditional source deduction. Lean checked the substitution of full lattices while taking the original rank lemma's complete type as a hypothesis. The source construction of the frame uses a Bessel witness from the divisor link, and we have not established a producer for that witness independent of both height estimates. The nonzero Bk result concerns a different map from your zero section map iMj. [Original projected rank inequality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L35-L60)

In §§7–8 of the 18-page 25 November copy, is the specific missing step the bridge from hExpl6 to an independently realized geometric height, or is there a specific producer of either numerical inequality that you see as assuming the intended conclusion?

J. L. Nielsen, *The Invalidity of Alpöge’s Proof of the Riemann Hypothesis*, 18-page copy, SHA-256 `28b79f1cb531d375ad5164b96bdc66d6b23abf046ae29f49e962b1560cba7763`. [Paper record](https://philpapers.org/rec/NIEIOT-2)
