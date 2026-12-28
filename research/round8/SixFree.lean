import Std

/- OEIS A277433, all slopes. Lean 4.12.0, no Mathlib.
   The two sides of the determinant are kept separate to avoid
   truncated subtraction on natural numbers. -/
namespace SixFree

abbrev Point := Nat × Nat
def inside (p : Point) : Prop := p.1 < 26 ∧ p.2 < 26

def collinear (p q r : Point) : Prop :=
  p.1*q.2 + q.1*r.2 + r.1*p.2 = p.2*q.1 + q.2*r.1 + r.2*p.1

def generalPosition (s : List Point) : Prop :=
  ∀ p ∈ s, ∀ q ∈ s, ∀ r ∈ s,
    p ≠ q → p ≠ r → q ≠ r → ¬ collinear p q r

def maximal (s : List Point) : Prop :=
  generalPosition s ∧ ∀ r : Point, inside r → r ∉ s → ¬ generalPosition (r :: s)

def points : List Point :=
  [(7,8),(8,11),(8,17),(9,9),(9,15),(10,11),(10,12),(11,14),(11,16),(12,10),
   (12,14),(13,8),(13,10),(14,12),(14,13),(15,9),(15,15),(16,7),(16,13),(17,16)]
def slots : List Point := [(2,18),(5,25),(6,2),(18,22),(22,6),(25,19)]
def finalSet := slots ++ points

set_option maxHeartbeats 0
set_option maxRecDepth 8192

theorem onBoard : ∀ p ∈ finalSet, inside p := by
  have h : finalSet.all (fun p => decide (p.1 < 26 ∧ p.2 < 26)) = true := by decide
  simpa only [List.all_eq_true, decide_eq_true_eq, inside] using h

theorem noThree : generalPosition finalSet := by
  have h : (finalSet.all fun p => finalSet.all fun q => finalSet.all fun r =>
    decide (p ≠ q → p ≠ r → q ≠ r →
      p.1*q.2 + q.1*r.2 + r.1*p.2 ≠ p.2*q.1 + q.2*r.1 + r.2*p.1)) = true := by decide
  simpa only [List.all_eq_true, decide_eq_true_eq, generalPosition, collinear, ne_eq] using h

def covered (r : Point) : Bool :=
  decide (r ∈ points) || points.any fun p => points.any fun q =>
    decide (p ≠ q ∧ p.1*q.2 + q.1*r.2 + r.1*p.2 = p.2*q.1 + q.2*r.1 + r.2*p.1)

theorem outside : ((List.range 26).all fun x =>
    (List.range 26).all fun y => decide ((x,y) ∈ slots) || covered (x,y)) = true := by decide

theorem onlySlots (r : Point) (hr : inside r) (absent : r ∉ points)
    (ext : generalPosition (r :: points)) : r ∈ slots := by
  have h := List.all_eq_true.mp (List.all_eq_true.mp outside r.1
    (List.mem_range.mpr hr.1)) r.2 (List.mem_range.mpr hr.2)
  change (decide (r ∈ slots) || covered r) = true at h
  simp only [covered, Bool.or_eq_true, List.any_eq_true, decide_eq_true_eq] at h
  rcases h with h | h | ⟨p,hp,q,hq,hpq,line⟩
  · exact h
  · exact False.elim (absent h)
  · exact False.elim (ext p (by simp [hp]) q (by simp [hq]) r (by simp)
      hpq (fun e => absent (e ▸ hp)) (fun e => absent (e ▸ hq)) line)

theorem restrictGP {s t : List Point} (sub : ∀ x ∈ s, x ∈ t)
    (gp : generalPosition t) : generalPosition s := by
  intro p hp q hq r hr
  exact gp p (sub p hp) q (sub q hq) r (sub r hr)

theorem contained (s : List Point) (base : ∀ x ∈ points, x ∈ s)
    (grid : ∀ x ∈ s, inside x) (gp : generalPosition s) :
    ∀ x ∈ s, x ∈ finalSet := by
  intro x hx
  simp only [finalSet, List.mem_append]
  by_cases h : x ∈ points
  · exact Or.inr h
  · refine Or.inl (onlySlots x (grid x hx) h (restrictGP ?_ gp))
    intro z hz
    rcases List.mem_cons.mp hz with e | h'
    · exact e.symm ▸ hx
    · exact base z h'

theorem forced (s : List Point) (base : ∀ x ∈ points, x ∈ s)
    (grid : ∀ x ∈ s, inside x) (sat : maximal s) :
    ∀ x, x ∈ s ↔ x ∈ finalSet := by
  intro x
  have sub := contained s base grid sat.1
  refine ⟨sub x, ?_⟩
  intro h
  by_cases hx : x ∈ s
  · exact hx
  · exfalso
    refine sat.2 x (onBoard x h) hx (restrictGP ?_ noThree)
    intro z hz
    rcases List.mem_cons.mp hz with e | h'
    · exact e.symm ▸ h
    · exact sub z h'

theorem fullBoard : points.length = 20 ∧ finalSet.length = 26 ∧ finalSet.Nodup ∧ maximal finalSet := by
  refine ⟨rfl, rfl, by decide, noThree, ?_⟩
  intro x hx absent gp
  refine absent (contained (x :: finalSet) ?_ ?_ gp x (by simp))
  · intro z hz
    simp [finalSet, hz]
  · intro z hz
    rcases List.mem_cons.mp hz with e | h'
    · exact e.symm ▸ hx
    · exact onBoard z h'

#print axioms forced
#print axioms fullBoard
end SixFree
