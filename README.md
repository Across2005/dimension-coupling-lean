# dimension-coupling-lean

Lean formalization code for the paper:

**N-Dimensional Spacetime as One-Dimensional Coupling: Distance-Independence of Entanglement and a No-Go for Vacuum Infinite-Distance Entanglement**

Author: Yue Zheng (Civil Aviation University of China, Tianjin, China; ORCID 0009-0001-6730-0935).

This repository contains only the Lean formalization skeleton for the paper above; the manuscript itself is not included.

## Status disclosure

A (machine-proved nat skeleton): dimension definitions, distance relativity. B (sorry): singlet/product CHSH, local-unitary invariance, Lemma 0 reduction, Lemma 3 bond-dimension bound (chi >= e^S). C (axiom): Reeh-Schlieder, cluster, area law, MPS, no-signaling, harvesting, Tomita-Takesaki. D (axiom, labelled conjecture): ontological duality, covariance, emergent metric, and Conjecture 4 (the former Corollary 4, relabelled because it is conditional on Postulate 1).

- A class: self-contained Lean-core proofs (nat / definitional skeleton), machine-checked.
- B class: `sorry` placeholders with explicit gap notes; not machine-proved.
- C / D class: `axiom` declarations for cited physical inputs and labelled conjectures; not proofs.

## Relation to OpenAI's openai/math releases (checked 2027-01-01)

OpenAI maintains a public collection of mathematical manuscripts and Lean formalizations produced by an unnamed internal model (the `openai/math` repository; families are listed in its `CONTENTS.md`, releases in `history.md`). OpenAI states that these are raw research data rather than polished papers and notes that some unformalized results may contain issues; press coverage of the 26 October 2026 company statement reports that OpenAI is not submitting these results to a journal. In the release log, three manuscripts were withdrawn on 2026-10-07 after a sign error and 14 other manuscripts were revised. Everything quoted below is therefore cited as an unrefereed preprint with its formalization status stated explicitly.

No declaration in this repository is a consequence of those results, and none of them is imported here as a proof.

### Items checked against this repository

- Family 265, "Area laws and tensor networks for two-dimensional gapped systems" (2026-09-24): an area law and a PEPS bond-dimension bound, with, as of 2027-01-01, no Lean formalization listed in OpenAI's `lean/docs` catalogue (no `265.md`), so `axiom area_law` remains class C.
- Family 260, "Spacetime Penrose inequalities" (Lean-formalized): sharp enclosing-area and ADM-mass inequalities for asymptotically flat and AdS initial data. These constrain geometric quantities that this file reaches only through the area law and the emergent-metric hypothesis; they establish neither the one-dimensional coupling claim nor Conjecture 4, and are not used as inputs here.
- Family 390, "Failure of weak and strong cosmic censorship in vacuum" (2026-12-30, Lean-formalized): the no-go for vacuum infinite-distance entanglement in the manuscript rests on Reeh-Schlieder, cluster decomposition and the area law, not on the hiding of singularities or on global hyperbolicity, so no declaration in this file is affected. Conjecture 4 remains a labelled conjecture conditional on Postulate 1, as recorded above.

## Build

Toolchain: Lean 4.36.0 (see `lean-toolchain`). No Mathlib required for the skeleton.

    lean Coupling.lean

