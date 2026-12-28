import Std

/- OEIS A277433, all slopes. Lean 4.12.0, no Mathlib.
   The two sides of the determinant are kept separate to avoid
   truncated subtraction on natural numbers. -/
namespace Grid27

abbrev Point := Nat × Nat
def inside (p : Point) : Prop := p.1 < 27 ∧ p.2 < 27

def collinear (p q r : Point) : Prop :=
  p.1*q.2 + q.1*r.2 + r.1*p.2 = p.2*q.1 + q.2*r.1 + r.2*p.1

def generalPosition (s : List Point) : Prop :=
  ∀ p ∈ s, ∀ q ∈ s, ∀ r ∈ s,
    p ≠ q → p ≠ r → q ≠ r → ¬ collinear p q r

def maximal (s : List Point) : Prop :=
  generalPosition s ∧ ∀ r : Point, inside r → r ∉ s → ¬ generalPosition (r :: s)

def points : List Point :=
  [(0,0),(0,5),(2,10),(5,0),(5,10),(6,6),(9,15),
   (10,5),(11,14),(11,15),(12,16),(12,18),(13,14),(13,16),
   (14,11),(14,13),(15,9),(15,11),(16,12),(16,13),(18,12),
   (18,19),(19,18)]

set_option maxHeartbeats 0
set_option maxRecDepth 8192

theorem onBoard : ∀ p ∈ points, inside p := by
  have h : points.all (fun p => decide (p.1 < 27 ∧ p.2 < 27)) = true := by decide
  simpa only [List.all_eq_true, decide_eq_true_eq, inside] using h

theorem noThree : generalPosition points := by
  have h : (points.all fun p => points.all fun q => points.all fun r =>
    decide (p ≠ q → p ≠ r → q ≠ r →
      p.1*q.2 + q.1*r.2 + r.1*p.2 ≠ p.2*q.1 + q.2*r.1 + r.2*p.1)) = true := by decide
  simpa only [List.all_eq_true, decide_eq_true_eq, generalPosition, collinear, ne_eq] using h

def covered (r : Point) : Bool :=
  decide (r ∈ points) || points.any fun p => points.any fun q =>
    decide (p ≠ q ∧ p.1*q.2 + q.1*r.2 + r.1*p.2 = p.2*q.1 + q.2*r.1 + r.2*p.1)

theorem full : ((List.range 27).all fun x =>
    (List.range 27).all fun y => covered (x,y)) = true := by decide

theorem saturated : maximal points := by
  refine ⟨noThree, ?_⟩
  intro r hr absent extend
  have h := List.all_eq_true.mp (List.all_eq_true.mp full r.1
    (List.mem_range.mpr hr.1)) r.2 (List.mem_range.mpr hr.2)
  change covered r = true at h
  simp only [covered, Bool.or_eq_true, List.any_eq_true, decide_eq_true_eq] at h
  obtain hmem | ⟨p, hp, q, hq, hpq, line⟩ := h
  · exact absent hmem
  have hpr : p ≠ r := by intro e; exact absent (e ▸ hp)
  have hqr : q ≠ r := by intro e; exact absent (e ▸ hq)
  exact extend p (List.mem_cons_of_mem _ hp) q (List.mem_cons_of_mem _ hq)
    r (by simp) hpq hpr hqr line

/-- A witness of size 23 gives the upper bound. No optimality claim. -/
theorem upperBound :
    ∃ s : List Point, s.length = 23 ∧ s.Nodup ∧ (∀ p ∈ s, inside p) ∧ maximal s :=
  ⟨points, rfl, by decide, onBoard, saturated⟩

#print axioms upperBound
end Grid27


