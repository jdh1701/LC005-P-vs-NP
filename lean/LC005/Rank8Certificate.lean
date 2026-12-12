import LC005.RankCertificates

/-!
Exact rank-eight completion for the LC005 q=3 finite instance.

The 32 states with fixed diagonal one are partitioned into eight color
classes.  Two states receive completion value one exactly when they have the
same genuine color; invalid states use sentinel color eight.  The factorization
is the pair of one-hot color maps through dimension eight.
-/

namespace LC005

set_option maxRecDepth 100000
set_option maxHeartbeats 0

def colorOf8 : Array Nat := #[8, 8, 8, 4, 8, 0, 1, 3, 8, 8, 4, 8, 0, 8, 5, 2, 8, 4, 8, 8, 1, 5, 8, 7, 4, 8, 8, 8, 3, 2, 7, 8, 8, 0, 1, 5, 8, 8, 8, 6, 0, 8, 3, 2, 8, 8, 6, 8, 1, 3, 8, 7, 8, 6, 8, 8, 5, 2, 7, 8, 6, 8, 8, 8]

def colorFeature8 (i : Fin 64) (k : Nat) : Int :=
  if colorOf8[i.val]! = k then 1 else 0

def dot8Color (i : Fin 64) (j : Fin 64) : Int :=
  (List.range 8).foldl (fun acc k => acc +
    colorFeature8 i k * colorFeature8 j k) 0

/-- The q=3 mismatch-budget-one partial matrix has an exact integral
completion factoring through dimension eight. -/
theorem rank8_completion :
    ∀ i : Fin 64, ∀ j : Fin 64,
      hamming3 (aOf3 j.val) (dOf3 i.val) > 1 ->
      dot8Color i j = delta i.val j.val := by
  decide

#print axioms LC005.rank8_completion

end LC005
