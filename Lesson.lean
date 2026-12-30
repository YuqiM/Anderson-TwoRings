import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

namespace ExampleLab
/- The normalisation, parity and alias factors of the cycle experiment.
   The Fourier expansion and limit arguments are given in the essay. -/
noncomputable def factor (x : ℝ) := (1+x)/(1-x)
noncomputable def width (r : ℝ) := 1/r-r

theorem normalization (r : ℝ) (hr : 0 < r) : (1/r+r)^2 = width r ^ 2+4 := by
  unfold width
  field_simp
  ring

theorem denominator (r c : ℝ) (hr : 0 < r) :
    r^2 * (width r ^ 2+4*c^2) = 1+2*r^2*(2*c^2-1)+r^4 := by
  unfold width
  field_simp
  ring

theorem numerator (r : ℝ) (hr : 0 < r) :
    (1/r+r)*width r*r^2 = 1-r^4 := by
  unfold width
  field_simp
  ring

theorem geometric (x : ℝ) (h : x ≠ 1) :
    factor x = 1+2*x/(1-x) := by
  unfold factor
  have ht : 1-x ≠ 0 := sub_ne_zero.mpr (Ne.symm h)
  field_simp
  ring

theorem peaks (r : ℝ) (m : ℕ) :
    (-r^2)^(2*m) = r^(4*m) := by
  rw [pow_mul, neg_sq, ← pow_mul, ← pow_mul]
  ring

theorem gaps (r : ℝ) (m : ℕ) :
    (-r^2)^(2*m+1) = -r^(4*m+2) := by
  rw [pow_succ, peaks, pow_add]
  ring

theorem reciprocal (x : ℝ) (h : 0 < x) (k : x < 1) :
    factor x * factor (-x) = 1 := by
  unfold factor
  rw [sub_neg_eq_add, ← sub_eq_add_neg]
  have u : 1-x ≠ 0 := by linarith
  field_simp

theorem straddle (x : ℝ) (h : 0 < x) (k : x < 1) :
    factor (-x) < 1 ∧ 1 < factor x := by
  unfold factor
  constructor
  · rw [div_lt_iff₀ (by linarith : 0 < 1 - -x)]
    linarith
  · rw [lt_div_iff₀ (by linarith : 0 < 1-x)]
    linarith
end ExampleLab
#print axioms ExampleLab.normalization
#print axioms ExampleLab.denominator
#print axioms ExampleLab.numerator
#print axioms ExampleLab.geometric
#print axioms ExampleLab.peaks
#print axioms ExampleLab.gaps
#print axioms ExampleLab.reciprocal
#print axioms ExampleLab.straddle
