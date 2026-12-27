import Std

/- OEIS A277433, all slopes. Lean 4.12.0, no Mathlib.
   The two sides of the determinant are kept separate to avoid
   truncated subtraction on natural numbers. -/
namespace FourSlots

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
  [(0,0),(0,10),(3,9),(3,17),(5,10),(5,20),(7,22),(9,3),(10,0),(10,5),
   (15,20),(15,25),(16,22),(17,3),(20,5),(20,15),(22,7),(22,16),(25,15),(25,25)]

def slots : List Point := [(2,19),(4,17),(17,4),(19,2)]

set_option maxHeartbeats 0
set_option maxRecDepth 8192

theorem onBoard : ∀ p ∈ points, inside p := by
  have h : points.all (fun p => decide (p.1 < 26 ∧ p.2 < 26)) = true := by decide
  simpa only [List.all_eq_true, decide_eq_true_eq, inside] using h

theorem noThree : generalPosition points := by
  have h : (points.all fun p => points.all fun q => points.all fun r =>
    decide (p ≠ q → p ≠ r → q ≠ r →
      p.1*q.2 + q.1*r.2 + r.1*p.2 ≠ p.2*q.1 + q.2*r.1 + r.2*p.1)) = true := by decide
  simpa only [List.all_eq_true, decide_eq_true_eq, generalPosition, collinear, ne_eq] using h

def covered (r : Point) : Bool :=
  decide (r ∈ points) || points.any fun p => points.any fun q =>
    decide (p ≠ q ∧ p.1*q.2 + q.1*r.2 + r.1*p.2 = p.2*q.1 + q.2*r.1 + r.2*p.1)

theorem outside : ((List.range 26).all fun x =>
    (List.range 26).all fun y => decide ((x,y) ∈ slots) || covered (x,y)) = true := by decide

def checkGP (s : List Point) : Bool :=
  s.all fun p => s.all fun q => s.all fun r =>
    decide (p ≠ q → p ≠ r → q ≠ r →
      p.1*q.2 + q.1*r.2 + r.1*p.2 ≠ p.2*q.1 + q.2*r.1 + r.2*p.1)

theorem pairs : ∀ a ∈ slots, ∀ b ∈ slots, a ≠ b →
    generalPosition (a :: b :: points) := by
  have h : (slots.all fun a => slots.all fun b =>
      decide (a = b) || checkGP (a :: b :: points)) = true := by decide
  simp only [List.all_eq_true, Bool.or_eq_true, decide_eq_true_eq, checkGP] at h
  intro a ha b hb hab
  simpa only [generalPosition, collinear, ne_eq] using (h a ha b hb).resolve_left hab

theorem onLine : ∀ a ∈ slots, ∀ b ∈ slots, ∀ c ∈ slots, collinear a b c := by
  have h : (slots.all fun a => slots.all fun b => slots.all fun c =>
    decide (a.1*b.2 + b.1*c.2 + c.1*a.2 = a.2*b.1 + b.2*c.1 + c.2*a.1)) = true := by decide
  simpa only [List.all_eq_true, decide_eq_true_eq, collinear] using h

theorem allSix (a b : Point) (ha : a ∈ slots) (hb : b ∈ slots) (hab : a ≠ b) :
    let s := a :: b :: points
    s.length = 22 ∧ s.Nodup ∧ (∀ p ∈ s, inside p) ∧ maximal s := by
  have hs : ∀ p ∈ slots, p ∉ points ∧ inside p := by
    have h : (slots.all fun p => decide (p ∉ points ∧ p.1 < 26 ∧ p.2 < 26)) = true := by decide
    simpa only [List.all_eq_true, decide_eq_true_eq, inside] using h
  refine ⟨rfl, ?_, ?_, pairs a ha b hb hab, ?_⟩
  · simp only [List.nodup_cons, List.mem_cons, not_or]
    exact ⟨⟨hab, (hs a ha).1⟩, (hs b hb).1, by decide⟩
  · intro p hp
    simp only [List.mem_cons] at hp
    rcases hp with rfl | rfl | hp
    · exact (hs p ha).2
    · exact (hs p hb).2
    · exact onBoard p hp
  · intro r hr absent ext
    have h := List.all_eq_true.mp (List.all_eq_true.mp outside r.1
      (List.mem_range.mpr hr.1)) r.2 (List.mem_range.mpr hr.2)
    change (decide (r ∈ slots) || covered r) = true at h
    simp only [covered, Bool.or_eq_true, List.any_eq_true, decide_eq_true_eq] at h
    have block : ∀ p ∈ a :: b :: points, ∀ q ∈ a :: b :: points, p ≠ q → ¬ collinear p q r := by
      intro p hp q hq hpq
      exact ext p (List.mem_cons_of_mem _ hp) q (List.mem_cons_of_mem _ hq)
        r (by simp) hpq (fun e => absent (e ▸ hp)) (fun e => absent (e ▸ hq))
    rcases h with h | h | ⟨p,hp,q,hq,hpq,line⟩
    · exact block a (by simp) b (by simp) hab (onLine a ha b hb r h)
    · exact absent (by simp [h])
    · exact block p (by simp [hp]) q (by simp [hq]) hpq line

def playable (s : List Point) (r : Point) :=
  inside r ∧ r ∉ s ∧ generalPosition (r :: s)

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

theorem afterOne (a : Point) (ha : a ∈ slots) (r : Point) :
    playable (a :: points) r ↔ r ∈ slots ∧ r ≠ a := by
  constructor
  · rintro ⟨hr, hn, hg⟩
    have sub : ∀ p ∈ r :: points, p ∈ r :: a :: points := by
      intro p hp
      simp only [List.mem_cons] at hp ⊢
      exact hp.imp_right Or.inr
    refine ⟨onlySlots r hr (fun h => hn (by simp [h])) ?_, fun e => hn (by simp [e])⟩
    intro p hp q hq t ht
    exact hg p (sub p hp) q (sub q hq) t (sub t ht)
  · rintro ⟨hr, ne⟩
    obtain ⟨_, nd, onB, gp, _⟩ := allSix r a hr ha ne
    exact ⟨onB r (by simp), (List.nodup_cons.mp nd).1, gp⟩

#print axioms allSix
#print axioms afterOne
end FourSlots
