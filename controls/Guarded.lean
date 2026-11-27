namespace HeightComparison

/-- Apply the same increasing quantity to both sides at a fixed word. -/
theorem eliminate {α : Type} [LE α] (G : Prop) (p h bound : α) (f : α → α)
    (trans : ∀ {x y z : α}, x ≤ y → y ≤ z → x ≤ z)
    (mono : ∀ {x y : α}, x ≤ y → f x ≤ f y)
    (lower : G → p ≤ h) (upper : f h ≤ bound) :
    G → f p ≤ bound :=
  fun g => trans (mono (lower g)) upper

theorem shifted (G : Prop) (p h mu offset bound : Int)
    (low : G → p ≤ h) (high : mu + h - offset ≤ bound) :
    G → mu + p - offset ≤ bound :=
  eliminate G p h bound (fun x => mu + x - offset)
    (fun a b => Int.le_trans a b) (by intros; omega) low high

theorem guard_matters :
    (False → (1 : Int) ≤ 0) ∧ (0 : Int) ≤ 0 ∧ ¬ (1 : Int) ≤ 0 :=
  ⟨False.elim, by decide, by decide⟩

#print axioms eliminate
#print axioms shifted
#print axioms guard_matters
end HeightComparison
