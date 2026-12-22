import StochasticToDeterministicLatents.Deterministic

/-!
# The deterministic score of a binary code, block by block

For a binary law `p` and any code `g : Cell → Label` (Olson's canonical code space), the
deterministic score in nats splits into one term per label `k`, which depends only on the
block `g⁻¹ k`:

`log 2 * detScore p g = ∑ₖ blockScore p (g⁻¹ k) - (H(X) + H(Y) + H(X,Y))`,

where `blockScore p S = 2 Σₓ η(p(S ∩ row x)) + 2 Σ_y η(p(S ∩ col y)) - η(p S)` and
`η = Real.negMulLog`. This is `D(g) = 2H(X,g) + 2H(Y,g) - H(g) - H(X) - H(Y) - H(X,Y)`,
proved from Olson's definitions of `detScore`, `condMutualInfo` and `condEntropy`.

The last section writes Olson's `Psi` and `Phi` in nats the same way, for the latent side
(`latent_score_eq`).
-/

open StochasticToDeterministicLatents
open stoch_to_det (Psi Phi)

namespace BinaryLatents

/-- The four cells of a binary table. -/
abbrev Cell := Fin 2 × Fin 2

/-- Entropy in nats of a probability law, as a sum of `negMulLog`. -/
theorem log_two_mul_H {Ω : Type*} [Fintype Ω] {m : Ω → ℝ} (hm : stoch_to_det.IsPMF m) :
    Real.log 2 * stoch_to_det.H m = ∑ a, Real.negMulLog (m a) := by
  rw [stoch_to_det.H_eq_negMulLog hm.isFinMeas, hm.total]
  simp

/-- The entropy of a pushed-forward law, in nats. -/
theorem log_two_mul_Hvar {Ω A : Type*} [Fintype Ω] [Fintype A] [DecidableEq A]
    {m : Ω → ℝ} (hm : stoch_to_det.IsPMF m) (f : Ω → A) :
    Real.log 2 * stoch_to_det.Hvar f m
      = ∑ c, Real.negMulLog (∑ a, if f a = c then m a else 0) := by
  rw [stoch_to_det.Hvar, log_two_mul_H (stoch_to_det.isPMF_push hm)]
  simp only [stoch_to_det.push, Finset.sum_filter]

/-- The part of a table selected by a Boolean mask. -/
def sel (p : Cell → ℝ) (s : Cell → Bool) (z : Cell) : ℝ := if s z then p z else 0

/-- The contribution of one code block `S` (given by the mask `s`) in nats:
`2 Σₓ η(p(S ∩ row x)) + 2 Σ_y η(p(S ∩ col y)) - η(p S)`. -/
noncomputable def blockScore (p : Cell → ℝ) (s : Cell → Bool) : ℝ :=
  2 * (Real.negMulLog (sel p s (0, 0) + sel p s (0, 1))
      + Real.negMulLog (sel p s (1, 0) + sel p s (1, 1)))
  + 2 * (Real.negMulLog (sel p s (0, 0) + sel p s (1, 0))
      + Real.negMulLog (sel p s (0, 1) + sel p s (1, 1)))
  - Real.negMulLog (sel p s (0, 0) + sel p s (0, 1) + sel p s (1, 0) + sel p s (1, 1))

/-- `H(X) + H(Y) + H(X,Y)` in nats. -/
noncomputable def baseEntropy (p : Cell → ℝ) : ℝ :=
  Real.negMulLog (p (0, 0) + p (0, 1)) + Real.negMulLog (p (1, 0) + p (1, 1))
  + Real.negMulLog (p (0, 0) + p (1, 0)) + Real.negMulLog (p (0, 1) + p (1, 1))
  + (Real.negMulLog (p (0, 0)) + Real.negMulLog (p (0, 1))
      + Real.negMulLog (p (1, 0)) + Real.negMulLog (p (1, 1)))

variable {p : Cell → ℝ}

/-- The labels of Olson's canonical binary codes (`Code (Fin 2) (Fin 2)`). -/
abbrev Label := Fin (Fintype.card Cell)

/-- The mask of the block of label `k` of a code. -/
def blockMask (g : Cell → Label) (k : Label) : Cell → Bool := fun z => decide (g z = k)

/-- `H(X, g)` in nats, block by block. -/
theorem log_two_mul_Hvar_fst_code (hp : IsPMF p) (g : Cell → Label) :
    Real.log 2 * stoch_to_det.Hvar (fun z : Cell => (z.1, g z)) p
      = ∑ k, (Real.negMulLog (sel p (blockMask g k) (0, 0) + sel p (blockMask g k) (0, 1))
          + Real.negMulLog (sel p (blockMask g k) (1, 0) + sel p (blockMask g k) (1, 1))) := by
  rw [log_two_mul_Hvar hp, Fintype.sum_prod_type, Finset.sum_comm]
  simp [Fintype.sum_prod_type, Fin.sum_univ_two, sel, blockMask]

/-- `H(g, X)` in nats, block by block. -/
theorem log_two_mul_Hvar_code_fst (hp : IsPMF p) (g : Cell → Label) :
    Real.log 2 * stoch_to_det.Hvar (fun z : Cell => (g z, z.1)) p
      = ∑ k, (Real.negMulLog (sel p (blockMask g k) (0, 0) + sel p (blockMask g k) (0, 1))
          + Real.negMulLog (sel p (blockMask g k) (1, 0) + sel p (blockMask g k) (1, 1))) := by
  rw [log_two_mul_Hvar hp, Fintype.sum_prod_type]
  simp [Fintype.sum_prod_type, Fin.sum_univ_two, sel, blockMask]

/-- `H(Y, g)` in nats, block by block. -/
theorem log_two_mul_Hvar_snd_code (hp : IsPMF p) (g : Cell → Label) :
    Real.log 2 * stoch_to_det.Hvar (fun z : Cell => (z.2, g z)) p
      = ∑ k, (Real.negMulLog (sel p (blockMask g k) (0, 0) + sel p (blockMask g k) (1, 0))
          + Real.negMulLog (sel p (blockMask g k) (0, 1) + sel p (blockMask g k) (1, 1))) := by
  rw [log_two_mul_Hvar hp, Fintype.sum_prod_type, Finset.sum_comm]
  simp [Fintype.sum_prod_type, Fin.sum_univ_two, sel, blockMask]

/-- `H(g, Y)` in nats, block by block. -/
theorem log_two_mul_Hvar_code_snd (hp : IsPMF p) (g : Cell → Label) :
    Real.log 2 * stoch_to_det.Hvar (fun z : Cell => (g z, z.2)) p
      = ∑ k, (Real.negMulLog (sel p (blockMask g k) (0, 0) + sel p (blockMask g k) (1, 0))
          + Real.negMulLog (sel p (blockMask g k) (0, 1) + sel p (blockMask g k) (1, 1))) := by
  rw [log_two_mul_Hvar hp, Fintype.sum_prod_type]
  simp [Fintype.sum_prod_type, Fin.sum_univ_two, sel, blockMask]

/-- `H(g)` in nats, block by block. -/
theorem log_two_mul_Hvar_code (hp : IsPMF p) (g : Cell → Label) :
    Real.log 2 * stoch_to_det.Hvar g p
      = ∑ k, Real.negMulLog (sel p (blockMask g k) (0, 0) + sel p (blockMask g k) (0, 1)
          + sel p (blockMask g k) (1, 0) + sel p (blockMask g k) (1, 1)) := by
  rw [log_two_mul_Hvar hp]
  simp [Fintype.sum_prod_type, Fin.sum_univ_two, sel, blockMask, add_assoc]

/-- `H(X, Y, g) = H(X, Y)`, in nats. -/
theorem log_two_mul_Hvar_cell_code (hp : IsPMF p) (g : Cell → Label) :
    Real.log 2 * stoch_to_det.Hvar (fun z : Cell => (z.1, z.2, g z)) p
      = Real.negMulLog (p (0, 0)) + Real.negMulLog (p (0, 1))
        + Real.negMulLog (p (1, 0)) + Real.negMulLog (p (1, 1)) := by
  have hinv : Function.LeftInverse (fun w : Fin 2 × Fin 2 × Label => ((w.1, w.2.1) : Cell))
      (fun z : Cell => (z.1, z.2, g z)) := fun z => rfl
  have h := stoch_to_det.Hvar_eq_of_leftInverse hp (fun z : Cell => z) _ _ hinv
  rw [show (fun z : Cell => (z.1, z.2, g z)) = (fun z : Cell => (z.1, z.2, g z)) ∘ (fun z => z)
    from rfl, h, log_two_mul_Hvar hp]
  simp [Fintype.sum_prod_type, Fin.sum_univ_two, add_assoc]

/-- `H(X)` in nats. -/
theorem log_two_mul_Hvar_fst (hp : IsPMF p) :
    Real.log 2 * stoch_to_det.Hvar (fun z : Cell => z.1) p
      = Real.negMulLog (p (0, 0) + p (0, 1)) + Real.negMulLog (p (1, 0) + p (1, 1)) := by
  rw [log_two_mul_Hvar hp]
  simp [Fintype.sum_prod_type, Fin.sum_univ_two]

/-- `H(Y)` in nats. -/
theorem log_two_mul_Hvar_snd (hp : IsPMF p) :
    Real.log 2 * stoch_to_det.Hvar (fun z : Cell => z.2) p
      = Real.negMulLog (p (0, 0) + p (1, 0)) + Real.negMulLog (p (0, 1) + p (1, 1)) := by
  rw [log_two_mul_Hvar hp]
  simp [Fintype.sum_prod_type, Fin.sum_univ_two]

/-- **The deterministic score in nats, block by block.** For every code `g` on a binary law,
`log 2 * D(g) = ∑ₖ blockScore p (g⁻¹ k) - (H(X) + H(Y) + H(X,Y))`. -/
theorem log_two_mul_detScore (hp : IsPMF p) (g : Cell → Label) :
    Real.log 2 * detScore p g = ∑ k, blockScore p (blockMask g k) - baseEntropy p := by
  have h1 := log_two_mul_Hvar_fst_code hp g
  have h2 := log_two_mul_Hvar_code_fst hp g
  have h3 := log_two_mul_Hvar_snd_code hp g
  have h4 := log_two_mul_Hvar_code_snd hp g
  have h5 := log_two_mul_Hvar_code hp g
  have h6 := log_two_mul_Hvar_cell_code hp g
  have h7 := log_two_mul_Hvar_fst hp
  have h8 := log_two_mul_Hvar_snd hp
  have hD : detScore p g
      = (stoch_to_det.Hvar (fun z : Cell => (z.1, g z)) p
          + stoch_to_det.Hvar (fun z : Cell => (z.2, g z)) p
          - stoch_to_det.Hvar (fun z : Cell => (z.1, z.2, g z)) p
          - stoch_to_det.Hvar g p)
        + (stoch_to_det.Hvar (fun z : Cell => (g z, z.1)) p
          - stoch_to_det.Hvar (fun z : Cell => z.1) p)
        + (stoch_to_det.Hvar (fun z : Cell => (g z, z.2)) p
          - stoch_to_det.Hvar (fun z : Cell => z.2) p) := rfl
  rw [hD]
  simp only [blockScore, baseEntropy, Finset.sum_sub_distrib, Finset.sum_add_distrib,
    ← Finset.mul_sum] at h1 h2 h3 h4 h5 ⊢
  linear_combination h1 + h3 - h6 - h5 + h2 - h7 + h4 - h8

/-! ## `Psi` and `Phi` in nats, for the latent score -/

/-- `H(X,Y)` in nats: the sum of `η` over the four cells. -/
theorem log_two_mul_H_cells (hp : IsPMF p) :
    Real.log 2 * stoch_to_det.H p
      = Real.negMulLog (p (0, 0)) + Real.negMulLog (p (0, 1))
        + Real.negMulLog (p (1, 0)) + Real.negMulLog (p (1, 1)) := by
  rw [log_two_mul_H hp]
  simp [Fintype.sum_prod_type, Fin.sum_univ_two, add_assoc]

/-- `Psi p = 2 H(X,Y) - H(X) - H(Y)`, in nats. -/
theorem log_two_mul_Psi (hp : IsPMF p) :
    Real.log 2 * Psi p
      = 2 * (Real.negMulLog (p (0, 0)) + Real.negMulLog (p (0, 1))
          + Real.negMulLog (p (1, 0)) + Real.negMulLog (p (1, 1)))
        - (Real.negMulLog (p (0, 0) + p (0, 1)) + Real.negMulLog (p (1, 0) + p (1, 1)))
        - (Real.negMulLog (p (0, 0) + p (1, 0)) + Real.negMulLog (p (0, 1) + p (1, 1))) := by
  have hc := log_two_mul_H_cells hp
  have hx := log_two_mul_Hvar_fst hp
  have hy := log_two_mul_Hvar_snd hp
  show Real.log 2 * (2 * stoch_to_det.H p - stoch_to_det.Hvar (fun z : Cell => z.1) p
    - stoch_to_det.Hvar (fun z : Cell => z.2) p) = _
  linear_combination 2 * hc - hx - hy

/-- `Phi p = 3 H(X,Y) - 2 H(X) - 2 H(Y)`, in nats. -/
theorem log_two_mul_Phi (hp : IsPMF p) :
    Real.log 2 * Phi p
      = 3 * (Real.negMulLog (p (0, 0)) + Real.negMulLog (p (0, 1))
          + Real.negMulLog (p (1, 0)) + Real.negMulLog (p (1, 1)))
        - 2 * (Real.negMulLog (p (0, 0) + p (0, 1)) + Real.negMulLog (p (1, 0) + p (1, 1)))
        - 2 * (Real.negMulLog (p (0, 0) + p (1, 0))
          + Real.negMulLog (p (0, 1) + p (1, 1))) := by
  have hc := log_two_mul_H_cells hp
  have hx := log_two_mul_Hvar_fst hp
  have hy := log_two_mul_Hvar_snd hp
  show Real.log 2 * (3 * stoch_to_det.H p - 2 * stoch_to_det.Hvar (fun z : Cell => z.1) p
    - 2 * stoch_to_det.Hvar (fun z : Cell => z.2) p) = _
  linear_combination 3 * hc - 2 * hx - 2 * hy

end BinaryLatents
