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

## Build

Toolchain: Lean 4.36.0 (see `lean-toolchain`). No Mathlib required for the skeleton.

    lean Coupling.lean

