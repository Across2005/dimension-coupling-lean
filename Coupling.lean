-- Coupling.lean — Lean skeleton for the paper:
-- "N-Dimensional Spacetime as One-Dimensional Coupling: Distance-Independence of Entanglement and a No-Go for Vacuum Infinite-Distance Entanglement"
--
-- Classification of every declaration in this file:
--   * machine-checked (Lean core, no Mathlib): the dimension arithmetic of the tensor-factor
--     count, the numerical separation of the two embeddings (10^6 versus 1), the monotonicity
--     of the boundary count in the bond dimension, the growth of 2^L over L, the invariance of
--     a region's site count under relabelling, and the two boundary counts of the ordering
--     comparison (1 for [A][B][R], 3 for [A][M][B][R]);
--   * placeholder: the analytic steps of the paper (one-dimensional reduction, the entropy
--     bound chi >= exp(S), the two-dimensional area-law witness, the CHSH invariance and the
--     cost of the adjacent description). These are NOT proved here;
--   * axiom: cited physical inputs and labelled conjectures.
--
-- Toolchain: Lean 4.36.0, no Mathlib (see lean-toolchain). Statements over the reals
-- (entropy, logarithms) are outside the scope of this file; no continuum claim of the
-- paper is represented here as a machine proof. The numerical checks are the scripts in
-- verify/ (see README).
--
-- Compiled with lean-4.36.0. Updated 2027-01-01 (v3 revision: adjacent-description cost,
-- two-dimensional witness, ordering comparison). Manuscript text is NOT in this repository.

/-! ## Machine-checked part: dimension arithmetic and the two embeddings -/

/-- The tensor-factor count: n one-dimensional factors give dimension n. -/
def dim (n : Nat) : Nat := n

theorem dim_cart_add (n m : Nat) : dim (n + m) = dim n + dim m := rfl

theorem dim_tensor_mul (a b : Nat) : dim (a * b) = dim a * dim b := rfl

theorem dim_pow (n k : Nat) : dim (n ^ k) = dim n ^ k := rfl

theorem tensor_one (n : Nat) : 1 ^ n = 1 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [Nat.pow_succ, ih]

theorem clarification (n : Nat) (h : n > 1) : 1 ^ n ≠ n := by
  rw [tensor_one]
  omega

/-- The two embeddings of Theorem 1 assign different integer distances: 10^6 versus 1. -/
theorem distance_relative : (10 ^ 6 : Nat) ≠ 1 := by decide

/-! ## Machine-checked part: boundary counts, growth and relabelling -/

/-- Number of bond configurations across a cut that crosses L bonds of dimension D. -/
def boundaryConfigs (D L : Nat) : Nat := D ^ L

/-- The boundary count is monotone in the bond dimension. -/
theorem boundary_count_mono (D1 D2 L : Nat) (h : D1 ≤ D2) : D1 ^ L ≤ D2 ^ L := by
  induction L with
  | zero => simp
  | succ L ih =>
    calc D1 ^ (L + 1) = D1 ^ L * D1 := by rw [Nat.pow_succ]
      _ ≤ D2 ^ L * D2 := Nat.mul_le_mul ih h
      _ = D2 ^ (L + 1) := by rw [Nat.pow_succ]

/-- A bond dimension of at least two gives a boundary count of at least 2^L. -/
theorem two_le_boundary (D L : Nat) (h : 2 ≤ D) : 2 ^ L ≤ D ^ L :=
  boundary_count_mono 2 D L h

/-- Exponential growth dominates the linear function. -/
theorem exp_dominates_linear (L : Nat) : L + 1 ≤ 2 ^ L := by
  induction L with
  | zero => decide
  | succ L ih =>
    have h : L + 2 ≤ 2 * (L + 1) := by omega
    calc L + 1 + 1 ≤ 2 * (L + 1) := h
      _ = (L + 1) * 2 := by rw [Nat.mul_comm]
      _ ≤ 2 ^ L * 2 := Nat.mul_le_mul_right 2 ih
      _ = 2 ^ (L + 1) := by rw [Nat.pow_succ]

/-- A relabelling of the sites does not change the number of sites of a region: the
combinatorial content of the invariance of the per-cut cost under the ordering. -/
theorem relabel_length_invariant {α β : Type} (f : α → β) (l : List α) :
    (l.map f).length = l.length := by
  induction l with
  | nil => rfl
  | cons a l ih => simp [List.map_cons, ih]

/-- Number of boundaries between a target block and a non-target block in an ordering. -/
def targetBoundaries (l : List Nat) (t : Nat → Bool) : Nat :=
  (l.zip l.tail).countP (fun p => t p.1 != t p.2)

/-- Blocks A and B are the target blocks (labels 1 and 2). -/
def isAB (x : Nat) : Bool := x == 1 || x == 2

/-- Ordering [A][B][R]: one target/non-target boundary isolates A u B. -/
theorem isolate_adjacent : targetBoundaries [1, 2, 3] isAB = 1 := by decide

/-- Ordering [A][M][B][R]: three target/non-target boundaries. -/
theorem isolate_separated : targetBoundaries [1, 4, 2, 3] isAB = 3 := by decide

/-! ## Analytic steps of the paper: placeholders, not proofs -/

/-- Placeholder for Lemma 1 (ii): any pure state admits a one-dimensional matrix-product
representation whose bond dimension is its Schmidt rank. Gap: the Schmidt decomposition and
the re-association of tensor products; not formalized here. -/
theorem placeholder_lemma1_reduction : True := by sorry

/-- Placeholder for Lemma 2 (entropy-based bond-dimension bound): chi >= exp(S) across a cut.
Gap: entropy and logarithms are analytic; not formalized here. -/
theorem placeholder_lemma2_entropy_bound : True := by sorry

/-- Placeholder for Lemma 3 (two-dimensional area-law witness): the entanglement entropy of a
region of a two-dimensional lattice grows with its boundary length, so exp(S) grows
exponentially in that length. Gap: the Gaussian correlation-matrix evaluation is numerical
and is deposited as verify/verify_free_fermion_2d.py; not formalized here. -/
theorem placeholder_lemma3_area_law_2d : True := by sorry

/-- Placeholder for Theorem 2 (invariance of the CHSH value under a relabelling with
co-transformed settings). Gap: the finite-dimensional CHSH computation is symbolic and is
deposited as verify/verify_chsh.py; not formalized in this file. -/
theorem placeholder_theorem2_chsh : True := by sorry

/-- Placeholder for Proposition 1 (cost of the adjacent description): the cut separating a
region A requires chi >= exp(S(A)) in any ordering, and S(A) is invariant under relabelling.
Gap: entropy is analytic; the combinatorial and invariance parts are machine-checked above. -/
theorem placeholder_proposition_adjacent_cost : True := by sorry

/-! ## Cited physical inputs and labelled conjectures: axioms, not proofs -/

axiom reeh_schlieder : True -- Reeh-Schlieder 1961; vacuum entanglement at finite spacelike separation.
axiom cluster_decomposition : True -- Weinberg QFT Vol. 1; connected correlations decay at large separation.
axiom area_law : True -- Ryu-Takayanagi PRL 96, 181602; Eisert-Cramer-Plenio RMP 82, 277 (2010).
axiom mps_representation : True -- Swingle 1209.3304; one-dimensional chain representation.
axiom no_signaling : True -- local operations, causal wedge.
axiom harvesting_bound : True -- spacelike detector entanglement extraction is bounded.
axiom tomita_takesaki : True -- Takesaki II (2003); modular flow sigma_t = Ad(Delta^(it)).
axiom composite_modular : True -- product state factorizes; an entangled state does not.
axiom emergent_metric : True -- Postulate 1 (emergent metric): It-from-Qubit / ER=EPR / RT.
axiom ontological_duality : True -- Conjecture 2 (coupling): N-D = 1-D ontological reading.
axiom covariance_cosmology : True -- Conjecture 3 (coupling): Lorentz covariance and AdS to dS; open.
axiom conjecture1_connectivity : True -- Conjecture 1 (coupling): spacetime connectivity, conditional on Postulate 1; NOT proved.