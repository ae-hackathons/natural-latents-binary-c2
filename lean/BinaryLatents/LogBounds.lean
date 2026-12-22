import StochasticToDeterministicLatents.Binary.FactorTwo.LogSeries
import Mathlib.Analysis.Complex.ExponentialBounds

/-!
# Rational enclosures of the logarithms the witness needs

Every logarithm in the witness is `log (k / 10⁴)` for one of fourteen integers `k`. Each is
written as `log y - j log 2` with `y = (k / 10⁴) · 2^j` close to `1`, and `log y` is bracketed by
Olson's certificate-free series enclosure `Binary.logRatioSeries_enclosure` at the rational point
`t = (y - 1) / (y + 1)` (or `(1 - y) / (1 + y)` when `y < 1`). Mathlib's `Real.log_two_near_10`
supplies `log 2`. The resulting brackets are rationals with denominator `10¹²`, each of width at
most `10⁻⁹`; `norm_num` checks the rational side conditions where they stand.
-/

open StochasticToDeterministicLatents

namespace BinaryLatents

/-- Mathlib's enclosure of `log 2`, split into two one-sided bounds. -/
theorem log_two_bounds :
    (287209 / 414355 - 1 / 10 ^ 10 : ℝ) ≤ Real.log 2 ∧
      Real.log 2 ≤ 287209 / 414355 + 1 / 10 ^ 10 := by
  have h := abs_le.mp Real.log_two_near_10
  constructor <;> linarith [h.1, h.2]

/-- If `x · 2^j = (1 + t) / (1 - t)`, then `log x` lies between the truncated series for
`log ((1 + t) / (1 - t))`, less or plus its remainder, minus `j log 2`. -/
theorem log_bounds_up {x t lo hi : ℝ} (j n : ℕ) (h0 : 0 ≤ t) (h1 : t < 1)
    (hx : x * 2 ^ j = (1 + t) / (1 - t))
    (hlo : lo ≤ Binary.logRatioSeries n t - Binary.logRatioRemainder n t
      - j * (287209 / 414355 + 1 / 10 ^ 10))
    (hhi : Binary.logRatioSeries n t + Binary.logRatioRemainder n t
      - j * (287209 / 414355 - 1 / 10 ^ 10) ≤ hi) :
    lo ≤ Real.log x ∧ Real.log x ≤ hi := by
  have hpos : 0 < (1 + t) / (1 - t) := div_pos (by linarith) (by linarith)
  have hx0 : 0 < x := by
    have h2 : (0 : ℝ) < 2 ^ j := by positivity
    have : 0 < x * 2 ^ j := hx ▸ hpos
    exact pos_of_mul_pos_left this h2.le
  have hlog : Real.log x = Real.log ((1 + t) / (1 - t)) - j * Real.log 2 := by
    rw [← hx, Real.log_mul hx0.ne' (by positivity), Real.log_pow]
    ring
  obtain ⟨e1, e2⟩ := Binary.logRatioSeries_enclosure n h0 h1
  obtain ⟨l1, l2⟩ := log_two_bounds
  have hj : (0 : ℝ) ≤ j := Nat.cast_nonneg j
  have m1 := mul_le_mul_of_nonneg_left l1 hj
  have m2 := mul_le_mul_of_nonneg_left l2 hj
  constructor <;> linarith

/-- If `x · 2^j = (1 - t) / (1 + t)`, then `log x` lies between minus the truncated series for
`log ((1 + t) / (1 - t))`, plus or less its remainder, minus `j log 2`. -/
theorem log_bounds_down {x t lo hi : ℝ} (j n : ℕ) (h0 : 0 ≤ t) (h1 : t < 1)
    (hx : x * 2 ^ j = (1 - t) / (1 + t))
    (hlo : lo ≤ -(Binary.logRatioSeries n t + Binary.logRatioRemainder n t)
      - j * (287209 / 414355 + 1 / 10 ^ 10))
    (hhi : -(Binary.logRatioSeries n t - Binary.logRatioRemainder n t)
      - j * (287209 / 414355 - 1 / 10 ^ 10) ≤ hi) :
    lo ≤ Real.log x ∧ Real.log x ≤ hi := by
  have hpos : 0 < (1 - t) / (1 + t) := div_pos (by linarith) (by linarith)
  have hx0 : 0 < x := by
    have h2 : (0 : ℝ) < 2 ^ j := by positivity
    have : 0 < x * 2 ^ j := hx ▸ hpos
    exact pos_of_mul_pos_left this h2.le
  have hinv : (1 - t) / (1 + t) = ((1 + t) / (1 - t))⁻¹ := (inv_div _ _).symm
  have hlog : Real.log x = -Real.log ((1 + t) / (1 - t)) - j * Real.log 2 := by
    rw [← Real.log_inv, ← hinv, ← hx, Real.log_mul hx0.ne' (by positivity), Real.log_pow]
    ring
  obtain ⟨e1, e2⟩ := Binary.logRatioSeries_enclosure n h0 h1
  obtain ⟨l1, l2⟩ := log_two_bounds
  have hj : (0 : ℝ) ≤ j := Nat.cast_nonneg j
  have m1 := mul_le_mul_of_nonneg_left l1 hj
  have m2 := mul_le_mul_of_nonneg_left l2 hj
  constructor <;> linarith

/-- `log (4698 / 10⁴)` to within `10⁻⁹`. -/
theorem log_4698_bounds :
    (-755448206856 : ℝ) / 10 ^ 12 ≤ Real.log (4698 / 10000) ∧
      Real.log (4698 / 10000) ≤ (-755448206655 : ℝ) / 10 ^ 12 :=
  log_bounds_down 1 4 (t := 151 / 4849) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])

/-- `log (549 / 10⁴)` to within `10⁻⁹`. -/
theorem log_549_bounds :
    (-2902241930858 : ℝ) / 10 ^ 12 ≤ Real.log (549 / 10000) ∧
      Real.log (549 / 10000) ≤ (-2902241930057 : ℝ) / 10 ^ 12 :=
  log_bounds_down 4 5 (t := 38 / 587) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])

/-- `log (4204 / 10⁴)` to within `10⁻⁹`. -/
theorem log_4204_bounds :
    (-866548640078 : ℝ) / 10 ^ 12 ≤ Real.log (4204 / 10000) ∧
      Real.log (4204 / 10000) ≤ (-866548639877 : ℝ) / 10 ^ 12 :=
  log_bounds_down 1 6 (t := 199 / 2301) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])

/-- `log (5247 / 10⁴)` to within `10⁻⁹`. -/
theorem log_5247_bounds :
    (-644928608388 : ℝ) / 10 ^ 12 ≤ Real.log (5247 / 10000) ∧
      Real.log (5247 / 10000) ≤ (-644928608187 : ℝ) / 10 ^ 12 :=
  log_bounds_up 1 4 (t := 247 / 10247) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])

/-- `log (4753 / 10⁴)` to within `10⁻⁹`. -/
theorem log_4753_bounds :
    (-743809095460 : ℝ) / 10 ^ 12 ≤ Real.log (4753 / 10000) ∧
      Real.log (4753 / 10000) ≤ (-743809095259 : ℝ) / 10 ^ 12 :=
  log_bounds_down 1 4 (t := 247 / 9753) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])

/-- `log (8902 / 10⁴)` to within `10⁻⁹`. -/
theorem log_8902_bounds :
    (-116309122401 : ℝ) / 10 ^ 12 ≤ Real.log (8902 / 10000) ∧
      Real.log (8902 / 10000) ≤ (-116309122400 : ℝ) / 10 ^ 12 :=
  log_bounds_down 0 5 (t := 549 / 9451) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])

/-- `log (1098 / 10⁴)` to within `10⁻⁹`. -/
theorem log_1098_bounds :
    (-2209094750201 : ℝ) / 10 ^ 12 ≤ Real.log (1098 / 10000) ∧
      Real.log (1098 / 10000) ≤ (-2209094749599 : ℝ) / 10 ^ 12 :=
  log_bounds_down 3 5 (t := 38 / 587) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])

/-- `log (5796 / 10⁴)` to within `10⁻⁹`. -/
theorem log_5796_bounds :
    (-545417068635 : ℝ) / 10 ^ 12 ≤ Real.log (5796 / 10000) ∧
      Real.log (5796 / 10000) ≤ (-545417068432 : ℝ) / 10 ^ 12 :=
  log_bounds_up 1 5 (t := 199 / 2699) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])

/-- `log (9451 / 10⁴)` to within `10⁻⁹`. -/
theorem log_9451_bounds :
    (-56464536982 : ℝ) / 10 ^ 12 ≤ Real.log (9451 / 10000) ∧
      Real.log (9451 / 10000) ≤ (-56464536981 : ℝ) / 10 ^ 12 :=
  log_bounds_down 0 4 (t := 549 / 19451) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])

/-- `log (5302 / 10⁴)` to within `10⁻⁹`. -/
theorem log_5302_bounds :
    (-634500985226 : ℝ) / 10 ^ 12 ≤ Real.log (5302 / 10000) ∧
      Real.log (5302 / 10000) ≤ (-634500985024 : ℝ) / 10 ^ 12 :=
  log_bounds_up 1 4 (t := 151 / 5151) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])

/-- `log (8450 / 10⁴)` to within `10⁻⁹`. -/
theorem log_8450_bounds :
    (-168418651625 : ℝ) / 10 ^ 12 ≤ Real.log (8450 / 10000) ∧
      Real.log (8450 / 10000) ≤ (-168418651624 : ℝ) / 10 ^ 12 :=
  log_bounds_down 0 6 (t := 31 / 369) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])

/-- `log (452 / 10⁴)` to within `10⁻⁹`. -/
theorem log_452_bounds :
    (-3096658192536 : ℝ) / 10 ^ 12 ≤ Real.log (452 / 10000) ∧
      Real.log (452 / 10000) ≤ (-3096658191735 : ℝ) / 10 ^ 12 :=
  log_bounds_down 4 8 (t := 173 / 1077) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])

/-- `log (8999 / 10⁴)` to within `10⁻⁹`. -/
theorem log_8999_bounds :
    (-105471632943 : ℝ) / 10 ^ 12 ≤ Real.log (8999 / 10000) ∧
      Real.log (8999 / 10000) ≤ (-105471632942 : ℝ) / 10 ^ 12 :=
  log_bounds_down 0 5 (t := 1001 / 18999) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])

/-- `log (1001 / 10⁴)` to within `10⁻⁹`. -/
theorem log_1001_bounds :
    (-2301585592956 : ℝ) / 10 ^ 12 ≤ Real.log (1001 / 10000) ∧
      Real.log (1001 / 10000) ≤ (-2301585592353 : ℝ) / 10 ^ 12 :=
  log_bounds_down 3 6 (t := 249 / 2251) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])
    (by norm_num [Binary.logRatioSeries, Binary.logRatioRemainder, Finset.sum_range_succ])

end BinaryLatents
