import Lean

namespace Calibration

def height (n : Nat) := n + 1
theorem height_eq (n : Nat) : height n = n + 1 := rfl
theorem lower (n : Nat) : n ≤ height n := Nat.le_succ n
theorem conditional (target : Prop) (hTarget : target) : True ∧ target := ⟨trivial, hTarget⟩

structure Sample where
  n : Nat
  certificate : True
  i : Fin (n + 1)
  small : n ≤ 9

theorem bound (s : Sample) : s.n ≤ 9 := s.small
def position (s : Sample) : Fin (s.n + 1) := s.i
theorem emptyDomain (P : Empty → Prop) : ∀ e, P e := fun e => nomatch e
theorem impossible (P : Prop) : False → P := False.elim
def mapEmpty {α : Type} : Empty → α := Empty.elim

structure Row where
  value : Nat
def copy (r : Row) := r.value
theorem copyBound (r : Row) : copy r ≤ height r.value := lower r.value

def surrogate (r : Row) := r.value
theorem surrogate_eq (r : Row) : surrogate r = r.value := rfl
def specifiedMeasure (r : Row) := r.value + 1
theorem mismatch : surrogate ⟨0⟩ ≠ specifiedMeasure ⟨0⟩ := by decide

axiom planted : False
theorem wrapped : False := planted
theorem twiceWrapped : False := wrapped
theorem essential (P : Prop) (hp : P) (_flag : True) : P := hp

#check conditional
#print axioms lower
#print axioms copyBound
#print axioms mismatch
#print axioms twiceWrapped
open Lean Elab Command in
run_cmd do
  let env ← getEnv
  for (name, required, excluded) in [
      (``bound, ``Sample.small, ``Sample.certificate),
      (``position, ``Sample.i, ``Sample.certificate),
      (``twiceWrapped, ``wrapped, ``planted)] do
    let some value := (env.find? name).bind (·.value? true) | throwError "missing control body"
    let refs := value.getUsedConstants
    unless refs.contains required && !refs.contains excluded do throwError "wrong direct reference in {name}"
  let some decl := env.find? ``position | throwError "missing dependent result"
  unless decl.type.getUsedConstants.contains ``Sample.n do throwError "missing dependent index"

structure IndexedByProof (P : Prop) where
  witness : P
  fiber : P → Type
  point : fiber witness

def atWitness {P : Prop} (s : IndexedByProof P) : s.fiber s.witness := s.point

open Lean Elab Command in
run_cmd do
  let env ← getEnv
  let some decl := env.find? ``atWitness | throwError "missing proof-indexed result"
  unless decl.type.getUsedConstants.contains ``IndexedByProof.witness do
    throwError "proof field is missing from dependent type"
  let some term := (env.find? ``essential).bind (·.value? true) | throwError "missing binder control"
  let .lam _ _ (.lam _ _ (.lam _ _ body _) _) _ := term | throwError "unexpected binders"
  unless body.consumeMData == .bvar 1 do throwError "expected hp under the unused flag binder"

end Calibration
