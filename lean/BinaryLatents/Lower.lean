import StochasticToDeterministicLatents.Latent
import stoch_to_det.Envelope
import BinaryLatents.CodeScore
import BinaryLatents.LogBounds

/-!
# A lower bound on the binary constant `C₂`

`T` (the best deterministic score), `tau` (the infimum of the stochastic score over finite
latents) and `IsPMF` are Alexis Olson's definitions, imported unchanged from
`AlexisOlson/stochastic-to-deterministic-latents` at commit a35ae22. Both scores are
`I(X;Y | L) + I(L;X | Y) + I(L;Y | X)`, the deterministic one over the canonical code space
`Fin 2 × Fin 2 → Fin 4`, which realizes every partition of the four cells.

The statements below say that the binary constant exceeds `1.8183`: some binary law has
`T p > 1.8183 · tau p`. This is above the best ratio on symmetric laws (about `1.817917`).

## Proof outline

Witness law `p = (p₀₀, p₀₁, p₁₀, p₁₁) = (4698, 549, 549, 4204) / 10⁴`. All quantities are
compared in nats (`log 2 ×` Olson's bits), where both sides are explicit combinations of
`η = Real.negMulLog` at the fourteen rationals `k / 10⁴` bracketed in `BinaryLatents.LogBounds`.

* **`tau` from above.** The two-label latent `LW` mixes `q₁ = (8450, 549, 549, 452) / 10⁴` and its
  diagonal swap `q₂` with weights `2123/3999` and `1876/3999`. `stoch_to_det.Latent.score_eq` gives
  `score = Psi p - ∑ λᵥ Phi qᵥ`, which is at most `0.190256489306` nats
  (`log_two_mul_score_LW_le`); `tau_le_score` transfers this to `tau`.
* **`T` from below.** By `BinaryLatents.CodeScore`, every code `g` has
  `log 2 · D(g) = ∑ₖ blockScore p (g⁻¹ k) - (H(X) + H(Y) + H(X,Y))`. Each of the 16 possible
  blocks has a tabulated rational lower bound (`blockLower_le_blockScore`); a kernel `decide`
  over the 4⁴ value patterns of a code bounds the sum of the four blocks' bounds
  (`blockLower_sum_ge`). So every code, hence `T`, is at least `0.345946275047` nats.
* **The ratio.** `1.8183 · 0.190256489306 < 0.345946275047`, with a margin of about `2.9 · 10⁻⁶`.
-/

open StochasticToDeterministicLatents
open stoch_to_det (Psi Phi)

namespace BinaryLatents

/-! ## The witness law -/

/-- The witness law `(p₀₀, p₀₁, p₁₀, p₁₁) = (4698, 549, 549, 4204) / 10⁴`. -/
noncomputable def pW : Cell → ℝ :=
  fun z => ![![4698 / 10000, 549 / 10000], ![549 / 10000, 4204 / 10000]] z.1 z.2

/-- The witness is a probability law. -/
theorem pW_isPMF : IsPMF pW := by
  refine ⟨fun z => ?_, ?_⟩
  · fin_cases z <;> norm_num [pW]
  · simp [stoch_to_det.mass, pW, Fintype.sum_prod_type, Fin.sum_univ_two]
    norm_num

/-! ## The deterministic side: a lower bound on `T` -/

/-- Lower bounds, in units of `10⁻¹²`, on `blockScore pW` for each of the 16 blocks, indexed
by membership of the cells `(0,0)`, `(0,1)`, `(1,0)`, `(1,1)`. -/
def blockLower : Bool → Bool → Bool → Bool → ℕ
  | false, false, false, false => 0
  | false, false, false, true => 1092891144528
  | false, false, true, false => 477999245836
  | false, false, true, true => 1400792723209
  | false, true, false, false => 477999245836
  | false, true, false, true => 1400792723209
  | false, true, true, false => 1032106052108
  | false, true, true, true => 1715049757380
  | true, false, false, false => 1064728702365
  | true, false, false, true => 2773288082001
  | true, false, true, false => 1366879339503
  | true, false, true, true => 2768901604864
  | true, true, false, false => 1366879339503
  | true, true, false, true => 2768901604864
  | true, true, true, false => 1674784757722
  | true, true, true, true => 2767706014769

/-- Every block of the witness law scores at least its tabulated lower bound. -/
theorem blockLower_le_blockScore (s : Cell → Bool) :
    (blockLower (s (0, 0)) (s (0, 1)) (s (1, 0)) (s (1, 1)) : ℝ) / 10 ^ 12
      ≤ blockScore pW s := by
  have l1 := log_4698_bounds
  have l2 := log_549_bounds
  have l3 := log_4204_bounds
  have l4 := log_5247_bounds
  have l5 := log_4753_bounds
  have l6 := log_8902_bounds
  have l7 := log_1098_bounds
  have l8 := log_5796_bounds
  have l9 := log_9451_bounds
  have l10 := log_5302_bounds
  norm_num at l1 l2 l3 l4 l5 l6 l7 l8 l9 l10
  obtain ⟨l1, l1'⟩ := l1
  obtain ⟨l2, l2'⟩ := l2
  obtain ⟨l3, l3'⟩ := l3
  obtain ⟨l4, l4'⟩ := l4
  obtain ⟨l5, l5'⟩ := l5
  obtain ⟨l6, l6'⟩ := l6
  obtain ⟨l7, l7'⟩ := l7
  obtain ⟨l8, l8'⟩ := l8
  obtain ⟨l9, l9'⟩ := l9
  obtain ⟨l10, l10'⟩ := l10
  simp only [blockScore, sel]
  cases s (0, 0) <;> cases s (0, 1) <;> cases s (1, 0) <;> cases s (1, 1) <;>
    norm_num [blockLower, pW, Real.negMulLog] <;> linarith

/-- Kernel check over all `4⁴` value patterns of a code: the tabulated bounds of its four
label blocks add up to at least `2767672062712 · 10⁻¹²`. -/
theorem blockLower_sum_ge : ∀ a b c d : Label,
    2767672062712 ≤ ∑ k : Label,
      blockLower (decide (a = k)) (decide (b = k)) (decide (c = k)) (decide (d = k)) := by
  decide

/-- `H(X) + H(Y) + H(X,Y)` of the witness, in nats, is below `2.421725787665`. -/
theorem baseEntropy_pW_le : baseEntropy pW ≤ 2421725787665 / 10 ^ 12 := by
  have l1 := log_4698_bounds
  have l2 := log_549_bounds
  have l3 := log_4204_bounds
  have l4 := log_5247_bounds
  have l5 := log_4753_bounds
  norm_num at l1 l2 l3 l4 l5
  obtain ⟨l1, l1'⟩ := l1
  obtain ⟨l2, l2'⟩ := l2
  obtain ⟨l3, l3'⟩ := l3
  obtain ⟨l4, l4'⟩ := l4
  obtain ⟨l5, l5'⟩ := l5
  norm_num [baseEntropy, pW, Real.negMulLog]
  linarith

/-- **Every code scores at least `0.345946275047` nats** on the witness law. -/
theorem log_two_mul_detScore_pW_ge (g : Code (Fin 2) (Fin 2)) :
    (345946275047 : ℝ) / 10 ^ 12 ≤ Real.log 2 * detScore pW g := by
  rw [log_two_mul_detScore pW_isPMF g]
  have hblocks : (2767672062712 : ℝ) / 10 ^ 12 ≤ ∑ k, blockScore pW (blockMask g k) := by
    have hnat := blockLower_sum_ge (g (0, 0)) (g (0, 1)) (g (1, 0)) (g (1, 1))
    have hcast : (2767672062712 : ℝ) ≤ ∑ k : Label,
        (blockLower (decide (g (0, 0) = k)) (decide (g (0, 1) = k))
          (decide (g (1, 0) = k)) (decide (g (1, 1) = k)) : ℝ) := by
      exact_mod_cast hnat
    calc (2767672062712 : ℝ) / 10 ^ 12
        ≤ (∑ k : Label, (blockLower (decide (g (0, 0) = k)) (decide (g (0, 1) = k))
            (decide (g (1, 0) = k)) (decide (g (1, 1) = k)) : ℝ)) / 10 ^ 12 := by
          gcongr
      _ = ∑ k : Label, (blockLower (decide (g (0, 0) = k)) (decide (g (0, 1) = k))
            (decide (g (1, 0) = k)) (decide (g (1, 1) = k)) : ℝ) / 10 ^ 12 :=
          Finset.sum_div _ _ _
      _ ≤ ∑ k, blockScore pW (blockMask g k) :=
          Finset.sum_le_sum fun k _ => blockLower_le_blockScore (blockMask g k)
  have hbase := baseEntropy_pW_le
  linarith

/-- The deterministic optimum of the witness is at least `0.345946275047` nats. -/
theorem log_two_mul_T_pW_ge : (345946275047 : ℝ) / 10 ^ 12 ≤ Real.log 2 * T pW := by
  obtain ⟨g, hg⟩ := exists_optimalCode pW
  rw [← hg]
  exact log_two_mul_detScore_pW_ge g

/-! ## The stochastic side: an upper bound on `tau` -/

/-- The first component `q₁ = (8450, 549, 549, 452) / 10⁴`. -/
noncomputable def q₁ : Cell → ℝ :=
  fun z => ![![8450 / 10000, 549 / 10000], ![549 / 10000, 452 / 10000]] z.1 z.2

/-- The second component `q₂ = (452, 549, 549, 8450) / 10⁴`, the diagonal swap of `q₁`. -/
noncomputable def q₂ : Cell → ℝ :=
  fun z => ![![452 / 10000, 549 / 10000], ![549 / 10000, 8450 / 10000]] z.1 z.2

/-- `q₁` is a probability law. -/
theorem q₁_isPMF : IsPMF q₁ := by
  refine ⟨fun z => ?_, ?_⟩
  · fin_cases z <;> norm_num [q₁]
  · simp [stoch_to_det.mass, q₁, Fintype.sum_prod_type, Fin.sum_univ_two]
    norm_num

/-- `q₂` is a probability law. -/
theorem q₂_isPMF : IsPMF q₂ := by
  refine ⟨fun z => ?_, ?_⟩
  · fin_cases z <;> norm_num [q₂]
  · simp [stoch_to_det.mass, q₂, Fintype.sum_prod_type, Fin.sum_univ_two]
    norm_num

/-- The two-label latent: label `0` with weight `2123/3999` and component `q₁`, label `1`
with weight `1876/3999` and component `q₂`. -/
noncomputable def LW : Latent pW where
  ι := Fin 2
  fin := inferInstance
  dec := inferInstance
  prior := ![2123 / 3999, 1876 / 3999]
  comp := ![q₁, q₂]
  prior_isPMF := by
    refine ⟨fun v => ?_, ?_⟩
    · fin_cases v <;> norm_num
    · simp [stoch_to_det.mass, Fin.sum_univ_two]
      norm_num
  comp_isPMF := by
    intro v
    fin_cases v
    · exact q₁_isPMF
    · exact q₂_isPMF
  mixture := by
    intro z
    fin_cases z <;> simp [Fin.sum_univ_two, q₁, q₂, pW] <;> norm_num

/-- The latent's score is at most `0.190256489306` nats. -/
theorem log_two_mul_score_LW_le : Real.log 2 * LW.score ≤ 190256489306 / 10 ^ 12 := by
  rw [Latent.score, stoch_to_det.Latent.score_eq pW_isPMF LW]
  have hsum : ∑ v, LW.prior v * Phi (LW.comp v)
      = 2123 / 3999 * Phi q₁ + 1876 / 3999 * Phi q₂ := by
    show ∑ v : Fin 2, (![2123 / 3999, 1876 / 3999] : Fin 2 → ℝ) v
        * Phi ((![q₁, q₂] : Fin 2 → Cell → ℝ) v) = _
    rw [Fin.sum_univ_two]
    simp
  have hsplit : Real.log 2 * (Psi pW - (2123 / 3999 * Phi q₁ + 1876 / 3999 * Phi q₂))
      = Real.log 2 * Psi pW - 2123 / 3999 * (Real.log 2 * Phi q₁)
        - 1876 / 3999 * (Real.log 2 * Phi q₂) := by ring
  rw [hsum, hsplit]
  have hpsi := log_two_mul_Psi pW_isPMF
  have hphi₁ := log_two_mul_Phi q₁_isPMF
  have hphi₂ := log_two_mul_Phi q₂_isPMF
  have l1 := log_4698_bounds
  have l2 := log_549_bounds
  have l3 := log_4204_bounds
  have l4 := log_5247_bounds
  have l5 := log_4753_bounds
  have l6 := log_8450_bounds
  have l7 := log_452_bounds
  have l8 := log_8999_bounds
  have l9 := log_1001_bounds
  norm_num at l1 l2 l3 l4 l5 l6 l7 l8 l9
  obtain ⟨l1, l1'⟩ := l1
  obtain ⟨l2, l2'⟩ := l2
  obtain ⟨l3, l3'⟩ := l3
  obtain ⟨l4, l4'⟩ := l4
  obtain ⟨l5, l5'⟩ := l5
  obtain ⟨l6, l6'⟩ := l6
  obtain ⟨l7, l7'⟩ := l7
  obtain ⟨l8, l8'⟩ := l8
  obtain ⟨l9, l9'⟩ := l9
  rw [hpsi, hphi₁, hphi₂]
  norm_num [pW, q₁, q₂, Real.negMulLog]
  linarith

/-! ## The ratio -/

/-- On the witness law, `T > 1.8183 · tau`. -/
theorem ratio_pW : (18183 / 10000 : ℝ) * tau pW < T pW := by
  have hT := log_two_mul_T_pW_ge
  have hS := log_two_mul_score_LW_le
  have hlog : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have htau : Real.log 2 * tau pW ≤ Real.log 2 * LW.score :=
    mul_le_mul_of_nonneg_left (tau_le_score LW) hlog.le
  have h : Real.log 2 * ((18183 / 10000 : ℝ) * tau pW) < Real.log 2 * T pW := by
    linarith
  exact lt_of_mul_lt_mul_left h hlog.le

/-! ## The statements -/

/-- Some binary law needs more than `1.8183` times its stochastic optimum. -/
theorem exists_law_ratio_gt :
    ∃ p : Fin 2 × Fin 2 → ℝ, IsPMF p ∧ (18183 / 10000 : ℝ) * tau p < T p :=
  ⟨pW, pW_isPMF, ratio_pW⟩

/-- No constant up to `1.8183` bounds `T` by `tau` on binary laws. -/
theorem not_T_le_mul_tau :
    ¬ ∀ p : Fin 2 × Fin 2 → ℝ, IsPMF p → T p ≤ (18183 / 10000 : ℝ) * tau p := by
  intro h
  exact absurd (h pW pW_isPMF) (not_le.mpr ratio_pW)

end BinaryLatents
