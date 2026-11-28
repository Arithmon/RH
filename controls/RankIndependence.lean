import Mathlib

namespace RHHeight.P2

theorem margin {A k r δ sg η e de eB : ℝ}
    (ha : 0 < A) (hkeep : (1-δ)*A ≤ k) (hd : δ < 1/2) (hs : sg ≤ 1/20)
    (hr : k-r ≤ (η+4*Real.sqrt e)*A) (he : e ≤ eB)
    (heta : η = 5*sg + 3*Real.sqrt de) (hsmall : 3*Real.sqrt de + 4*Real.sqrt eB ≤ sg) :
    (1-δ-6*sg)*A ≤ r ∧ A/5 < r := by
  have coeff : η+4*Real.sqrt e ≤ 6*sg := by linarith [Real.sqrt_le_sqrt he]
  have scaled := mul_le_mul_of_nonneg_right coeff ha.le
  constructor
  · nlinarith
  · nlinarith [mul_pos (sub_pos.mpr hd) ha, mul_nonneg (sub_nonneg.mpr hs) ha.le]

theorem zeroAmbient : (1-(0:ℝ)-6*0)*0 ≤ 0 ∧ ¬ ((0:ℝ)/5 < 0) := by norm_num

theorem filteredImage :
    (⊤ : Submodule ℚ ℚ).map (LinearMap.id : ℚ →ₗ[ℚ] ℚ) ≠ ⊥ ∧
    (⊥ : Submodule ℚ ℚ).map (LinearMap.id : ℚ →ₗ[ℚ] ℚ) = ⊥ := by simp

theorem missingLattice :
    (LinearMap.id : ℚ →ₗ[ℚ] ℚ) ≠ 0 ∧
    (((LinearMap.id : ℚ →ₗ[ℚ] ℚ) ≠ 0 → (0 : ℝ) ≤ 0) ∧ (0 : ℝ) ≤ 0) ∧
    ¬ ((⊤ : Submodule ℚ ℚ).map (LinearMap.id : ℚ →ₗ[ℚ] ℚ) ≤ ⊥) := by
  have nonzero : (LinearMap.id : ℚ →ₗ[ℚ] ℚ) ≠ 0 := by
    intro h
    have h1 := DFunLike.congr_fun h (1 : ℚ)
    norm_num at h1
  simp [nonzero]

end RHHeight.P2
