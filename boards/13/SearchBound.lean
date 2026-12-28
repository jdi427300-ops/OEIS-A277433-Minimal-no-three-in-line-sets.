import Std

/- Arithmetic checks for the 13 by 13 search. No assertion here about the
   correctness of the Java implementation or completion of an enumeration.
   Lists encode contributions with multiplicities. -/
namespace SearchBound

def total : List Nat → Nat
  | [] => 0
  | x :: xs => x + total xs

theorem total_le {xs : List Nat} {b : Nat} (hb : ∀ x ∈ xs, x ≤ b) :
    total xs ≤ xs.length * b := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    have h : x ≤ b := hb x (by simp)
    have hi := ih (fun a ha => hb a (by simp [ha]))
    simp only [total, List.length_cons, Nat.succ_mul]
    omega

theorem total_mono {xs ys : List Nat} (h : xs.Sublist ys) :
    total xs ≤ total ys := by
  induction h with
  | slnil => exact Nat.le_refl _
  | cons _ _ ih => simp only [total]; omega
  | cons₂ _ _ ih => simp only [total]; omega

/-- Contributions above a chosen threshold. -/
def extra (base : Nat) (xs : List Nat) := xs.map (fun x => x - base)

theorem threshold (base : Nat) (xs : List Nat) :
    total xs ≤ xs.length * base + total (extra base xs) := by
  induction xs with
  | nil => simp [total, extra]
  | cons x xs ih =>
    change x + total xs ≤ (xs.length + 1) * base +
      ((x - base) + total (extra base xs))
    rw [Nat.succ_mul]
    omega

/-- Greedy gain bound. Each future point gains at most g individually.
    The budget B accommodates the additional coverage of all new pairs. -/
theorem greedy {h g t B : Nat} {individual pairs : List Nat}
    (cover : h ≤ total individual + total pairs)
    (slots : individual.length ≤ t)
    (best : ∀ x ∈ individual, x ≤ g)
    (budget : total pairs ≤ B) :
    h ≤ t * g + B := by
  have s := Nat.le_trans (total_le best) (Nat.mul_le_mul_right g slots)
  omega

/-- Cap: each pair contributes at most the number of remaining holes on its
    line minus its endpoints. Bonuses above 5 for distinct future lines are
    represented by a sublist of the available bonuses (possibly padded by zeros). -/
theorem pairCap {m maxBonus maxPair : Nat} {hits bonuses : List Nat}
    (slots : hits.length ≤ m)
    (line : ∀ x ∈ hits, x ≤ maxPair)
    (subset : (extra 5 hits).Sublist bonuses)
    (top : ∀ e ∈ bonuses, e ≤ maxBonus) :
    total hits ≤ min (m * maxPair) (m * 5 + min (total bonuses) (maxBonus * m)) := by
  have bound := Nat.le_trans (total_le line) (Nat.mul_le_mul_right maxPair slots)
  have h := threshold 5 hits
  have hs := total_mono subset
  have h₂ : ∀ e ∈ extra 5 hits, e ≤ maxBonus :=
    fun e he => top e (subset.subset he)
  have h₃ := total_le h₂
  have h₄ : (extra 5 hits).length ≤ m := by simpa [extra] using slots
  have h₅ := Nat.mul_le_mul_right maxBonus h₄
  rw [Nat.mul_comm maxBonus m]
  omega

/-- Quick: after choosing a point of gain s, exactly r further points
    must be taken from the remaining candidates. This is used for the
    exact-size search after the smaller sizes have been excluded. -/
theorem quick {s r h B : Nat} {taken candidates : List Nat}
    (subset : taken.Sublist candidates)
    (slots : taken.length = r)
    (cover : h ≤ s + total taken + B) :
    r ≤ candidates.length ∧
    h + r * 3 ≤ (r + 1) * s + B + total (extra s (candidates.map (· + 3))) := by
  constructor
  · rw [← slots]; exact subset.length_le
  · have h₁ := threshold s (taken.map (· + 3))
    have h₂ : (extra s (taken.map (· + 3))).Sublist
        (extra s (candidates.map (· + 3))) :=
      (subset.map _).map _
    have h₃ := total_mono h₂
    have shift : ∀ zs : List Nat, total (zs.map (· + 3)) = total zs + zs.length * 3 := by
      intro zs
      induction zs with
      | nil => simp [total]
      | cons x xs ih =>
        simp only [List.map_cons, total, List.length_cons, Nat.succ_mul, ih]
        omega
    rw [List.length_map, shift, slots] at h₁
    rw [Nat.succ_mul]
    omega

#print axioms greedy
#print axioms pairCap
#print axioms quick
end SearchBound
