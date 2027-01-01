# dimension-coupling-lean

Lean formalization code for the paper:

**N-Dimensional Spacetime as One-Dimensional Coupling: Distance-Independence of Entanglement and a No-Go for Vacuum Infinite-Distance Entanglement**

Author: Yue Zheng (Civil Aviation University of China, Tianjin, China; ORCID 0009-0001-6730-0935).

This repository contains only the Lean formalization skeleton for the paper above; the manuscript itself is not included.

## Repository layout

- `Coupling.lean` — the Lean skeleton, with every declaration classified (see below).
- `verify/verify_chsh.py` — symbolic CHSH computation: singlet value 2*sqrt(2), product-state bound 2, invariance under local unitaries with co-transformed settings.
- `verify/verify_free_fermion.py` — the one-dimensional checks: exact many-body diagonalization (the Schmidt rank there is the full Fock dimension of the smaller side, so it is *not* used as a cost measure), the entanglement entropy of contiguous blocks, and the ordering comparison for one fixed state (the entropy across the cut that isolates a region is the same in both orderings; the number of target/non-target boundaries is 1 when the two regions are adjacent and 3 when they are separated).
- `verify/verify_free_fermion_2d.py` — the two-dimensional witness: a 12x12 half-filled free-fermion lattice, whose region entropies give the entropy-based bond-dimension bound exp(S) = 5.21, 52.36, 624.13, 4797.25 for boundary lengths 8, 16, 24, 32, together with the one-dimensional values for contrast.
- `verify/verify_coupling.py` — the distance-relativity check (10^6 versus 1 with the CHSH value unchanged).
- `verify/*.out` — the captured outputs of the three scripts, as deposited.
- `lean-toolchain` — the pinned toolchain (Lean 4.36.0).

Run the verification from the repository root:

    python verify/verify_chsh.py
    python verify/verify_free_fermion.py
    python verify/verify_coupling.py

## Status disclosure

Every declaration in `Coupling.lean` falls into exactly one of three classes.

**Machine-checked (Lean, exit code 0).** The dimension arithmetic: `dim_cart_add`, `dim_tensor_mul`, `dim_pow`, `tensor_one`, `clarification`; and `distance_relative : (10^6 : Nat) ≠ 1`, the numerical statement of Theorem 1 that the two embeddings assign different distances. The combinatorial core of the cost argument is machine-checked as well: `boundary_count_mono` and `two_le_boundary` (the boundary count is monotone in the bond dimension), `exp_dominates_linear` (`L + 1 ≤ 2^L`), `relabel_length_invariant` (a relabelling does not change the size of a region), and the two ordering counts `isolate_adjacent` (1) and `isolate_separated` (3).

**Placeholders (not proved).** The analytic steps of the paper — Lemma 1 (ii) the one-dimensional reduction with bond dimension equal to the Schmidt rank, Lemma 2 the entropy-based bound chi >= exp(S), Lemma 3 the two-dimensional area-law witness, Theorem 2 the CHSH invariance under a relabelling with co-transformed settings, and Proposition 1 the cost of the adjacent description — are declared as `placeholder_*` with `True` statements and gap notes. **No continuum claim of the paper is represented here as a machine proof.** Mathlib is not available for this project.

**Cited physical inputs and labelled conjectures (axioms, not proofs).** `reeh_schlieder`, `cluster_decomposition`, `area_law`, `mps_representation`, `no_signaling`, `harvesting_bound`, `tomita_takesaki`, `composite_modular`, `emergent_metric` (Postulate 1), `ontological_duality` (Conjecture 2), `covariance_cosmology` (Conjecture 3), `conjecture1_connectivity` (Conjecture 1, conditional on Postulate 1).

The symbolic and numerical results of the paper are checked by the scripts in `verify/`, whose outputs are deposited with them: the CHSH values, the invariance under local unitaries, the distance assignment of the two embeddings, the two-dimensional area-law witness with its entropy-based bond-dimension bound, and the ordering comparison that separates the per-cut cost (invariant) from the number of cuts (which adjacency reduces).

## Relation to OpenAI's openai/math releases (checked 2027-01-01)

OpenAI maintains a public collection of mathematical manuscripts and Lean formalizations produced by an unnamed internal model (the `openai/math` repository; families are listed in its `CONTENTS.md`, releases in `history.md`). OpenAI states that these are raw research data rather than polished papers and notes that some unformalized results may contain issues; press coverage of the 26 October 2026 company statement reports that OpenAI is not submitting these results to a journal. In the release log, three manuscripts were withdrawn on 2026-10-07 after a sign error and 14 other manuscripts were revised. Everything quoted below is therefore cited as an unrefereed preprint with its formalization status stated explicitly.

No declaration in this repository is a consequence of those results, and none of them is imported here as a proof.

### Items checked against this repository

- Family 265, "Area laws and tensor networks for two-dimensional gapped systems" (2026-09-24): an area law and a PEPS bond-dimension bound, with, as of 2027-01-01, no Lean formalization listed in OpenAI's `lean/docs` catalogue (no `265.md`), so `axiom area_law` remains class C and is not upgraded to a machine-checked input.
- Family 260, "Spacetime Penrose inequalities" (Lean-formalized): sharp enclosing-area and ADM-mass inequalities for asymptotically flat and AdS initial data. These constrain geometric quantities that this repository reaches only through the area law and the emergent-metric postulate; they establish neither the one-dimensional coupling claim nor Conjecture 1, and are not used as inputs here.
- Family 390, "Failure of weak and strong cosmic censorship in vacuum" (2026-12-30, Lean-formalized): the no-go for vacuum infinite-distance entanglement rests on Reeh-Schlieder, cluster decomposition and the area law, not on the hiding of singularities or on global hyperbolicity, so no declaration in this repository is affected.

## Citation and identifier

The paper of this repository is deposited on aiXiv. The links below are the ones aiXiv itself provides for that record.

- Paper page (aiXiv): https://aixiv.online/abs/2701.00008
- PDF of the deposited version: https://aixiv.online/pdf/2701.00008v2
- LaTeX source of the deposited version: https://aixiv.online/src/2701.00008v2
- BibTeX: https://aixiv.online/bibtex/2701.00008
- Deposited version: v2; content hash of the deposited LaTeX source: `sha256:1d44532ef1a44cce647f9effce27b18cdb213b73d84b4dfa387659138cf25c60`
- Primary category: gr-qc

aiXiv does not expose a DOI field for this record at the time of writing, so the identifier of the deposit is its aiXiv number; the links above are the canonical ones, and the version hash is the immutable evidence of the deposited bytes.

```bibtex
@misc{zheng2027aixiv270100008,
  title         = {N-Dimensional Spacetime as One-Dimensional Coupling: Distance-Independence of Entanglement and a No-Go for Vacuum Infinite-Distance Entanglement},
  author        = {Yue Zheng},
  year          = {2027},
  eprint        = {2701.00008},
  archivePrefix = {aiXiv},
  primaryClass  = {gr-qc},
  url           = {https://aixiv.online/abs/2701.00008},
  note          = {aiXiv:2701.00008v2, sha256:1d44532ef1a44cce…. Code: https://github.com/Across2005/dimension-coupling-lean}
}
```

The repository code and the deposited paper are kept in step: the scripts in `verify/` are the ones quoted in the paper, and the Lean file carries the same three-way classification (machine-checked, explicitly labelled placeholder, cited input).

## Build

Toolchain: Lean 4.36.0 (see `lean-toolchain`). No Mathlib required for the skeleton.

    lean Coupling.lean
