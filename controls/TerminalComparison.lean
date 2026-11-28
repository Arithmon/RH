import Mathlib

namespace RHHeight

variable {W : Type*} (lat guard : W → Prop) (lower stored offset cap : W → ℝ)

/-- Keep the same installed height on both sides, at a fixed choice of constants. -/
theorem fixedHeight :
    (∀ w, lat w ∧ (guard w → lower w ≤ stored w) ∧ offset w + stored w ≤ cap w) ↔
      (∀ w, lat w) ∧ (∀ w, stored w ≤ cap w - offset w) ∧
      (∀ w, guard w → lower w ≤ stored w) := by
  constructor
  · intro h
    exact ⟨fun w => (h w).1, fun w => by linarith [(h w).2.2], fun w => (h w).2.1⟩
  · rintro ⟨hl, hu, hg⟩ w
    exact ⟨hl w, hg w, by linarith [hu w]⟩

/-- Eliminating a freely chosen height changes the quantifier. -/
theorem existsHeight :
    (∃ h : W → ℝ, ∀ w, lat w ∧ (guard w → lower w ≤ h w) ∧ offset w + h w ≤ cap w) ↔
      (∀ w, lat w) ∧ (∀ w, guard w → offset w + lower w ≤ cap w) := by
  constructor
  · rintro ⟨h, hh⟩
    exact ⟨fun w => (hh w).1, fun w hw => by linarith [(hh w).2.1 hw, (hh w).2.2]⟩
  · rintro ⟨hl, hg⟩
    exact ⟨fun w => cap w - offset w, fun w => ⟨hl w, fun hw => by linarith [hg w hw], by linarith⟩⟩

theorem zeroWordCounterexample :
    (∀ _ : Unit, False → (0 : ℝ) ≤ 0) ∧
    ¬ (∀ _ : Unit, (False → (0 : ℝ) ≤ 1) ∧ (0 : ℝ) + 1 ≤ 0) := by
  exact ⟨fun _ _ => le_rfl, fun h => by linarith [(h ()).2]⟩

/-- Scalar consequence once the same retained and image dimensions have been identified. -/
theorem positiveJointRank {ambient kept image δ sg : ℝ}
    (ha : 0 < ambient) (hd : δ < 1/2) (hs : sg ≤ 1/20)
    (hk : (1-δ)*ambient ≤ kept) (hi : kept-image ≤ (6*sg)*ambient) :
    ambient / 5 < image := by
  nlinarith [mul_pos (sub_pos.mpr hd) ha, mul_nonneg (sub_nonneg.mpr hs) ha.le]

/-- A positive joint rank gives a word and a pair of vectors detecting its map. -/
theorem nonzeroEvaluationOfRank {I R K U : Type*} {V : I → Type*}
    [CommRing R] [Field K] [Algebra R K] [AddCommGroup U] [Module K U]
    [∀ i, AddCommGroup (V i)] [∀ i, Module R (V i)] [∀ i, Module K (V i)]
    [∀ i, IsScalarTower R K (V i)]
    (N : ∀ i, Submodule R (V i)) (B : ∀ i, V i →ₗ[K] Module.Dual K U)
    (hr : 0 < Module.finrank K
      (Submodule.span K ((⨆ i, (N i).map ((B i).restrictScalars R)) : Submodule R (Module.Dual K U)).carrier)) :
    ∃ i v y, B i v y ≠ 0 := by
  classical
  by_contra! hz
  have hB : ∀ i, B i = 0 := fun i => LinearMap.ext fun v => LinearMap.ext fun y => hz i v y
  have bottom : (⨆ i, (N i).map ((B i).restrictScalars R)) = (⊥ : Submodule R (Module.Dual K U)) := by
    apply le_bot_iff.mp
    apply iSup_le
    intro i
    rw [hB i]
    simp
  rw [bottom] at hr
  change 0 < Module.finrank K (Submodule.span K ({0} : Set (Module.Dual K U))) at hr
  rw [Submodule.span_zero_singleton, finrank_bot] at hr
  exact (Nat.lt_irrefl 0) hr

end RHHeight
