import LC005.RankCertificates

/-!
Finite combinatorial witness behind the rank-eight lower bound.

The selected row/column indices have fixed ones on the diagonal and fixed
zeros strictly above it.  Thus every completion contains a unit triangular
8 by 8 submatrix.  This file kernel-checks the finite part of that argument;
the standard linear-algebra implication from a unit triangular minor to rank
at least eight is stated in the accompanying research note.
-/

namespace LC005

def anchor8 : Array Nat := #[3, 51, 35, 43, 5, 53, 6, 7]

theorem anchor8_size : anchor8.size = 8 := by
  decide

theorem anchor8_distinct :
    ∀ i : Fin 8, ∀ j : Fin 8,
      (anchor8[i.val]!) = (anchor8[j.val]!) -> i = j := by
  decide

/-- On and above the diagonal, every selected entry is fixed. -/
theorem anchor8_upper_fixed :
    ∀ i : Fin 8, ∀ j : Fin 8,
      i.val ≤ j.val ->
      hamming3 (aOf3 (anchor8[j.val]!)) (dOf3 (anchor8[i.val]!)) > 1 := by
  decide

/-- The fixed target values on and above the diagonal are those of identity. -/
theorem anchor8_upper_delta :
    ∀ i : Fin 8, ∀ j : Fin 8,
      i.val ≤ j.val ->
      delta (anchor8[i.val]!) (anchor8[j.val]!) =
        (if i = j then 1 else 0) := by
  decide

#print axioms LC005.anchor8_size
#print axioms LC005.anchor8_distinct
#print axioms LC005.anchor8_upper_fixed
#print axioms LC005.anchor8_upper_delta

end LC005
