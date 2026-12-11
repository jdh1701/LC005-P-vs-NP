import Std

/-!
Exact finite certificates for the LC005 P-vs-NP research program.

These theorems do NOT prove P != NP.  They check two low-dimensional
matrix completions arising in the locality/min-rank reformulation of the
OpenAI 2026 subexponential #SAT construction.
-/

namespace LC005

-- The largest certificate reduces 64^2 finite cases in the kernel.
set_option maxRecDepth 100000
set_option maxHeartbeats 0

def delta (i j : Nat) : Int := if i = j then 1 else 0

def bit (x s : Nat) : Nat := (x / (2 ^ s)) % 2

def hamming3 (x y : Nat) : Nat :=
  (if bit x 0 = bit y 0 then 0 else 1) +
  (if bit x 1 = bit y 1 then 0 else 1) +
  (if bit x 2 = bit y 2 then 0 else 1)

def aOf3 (i : Nat) : Nat := i / 8
def dOf3 (i : Nat) : Nat := i % 8

def swapAll3 (i : Nat) : Nat := 8 * dOf3 i + aOf3 i

def toggleBit (x s : Nat) : Nat :=
  if bit x s = 0 then x + 2 ^ s else x - 2 ^ s

def swapAt3 (i s : Nat) : Nat :=
  let a := aOf3 i
  let d := dOf3 i
  if bit a s = bit d s then i
  else 8 * (toggleBit a s) + toggleBit d s

def swapAllExcept3 (i s : Nat) : Nat := swapAt3 (swapAll3 i) s

def m3 (i j : Nat) : Int :=
  (if j = swapAllExcept3 i 0 then 1 else 0) +
  (if j = swapAllExcept3 i 1 then 1 else 0) +
  (if j = swapAllExcept3 i 2 then 1 else 0) -
  2 * (if j = swapAll3 i then 1 else 0)

def a3 (i j : Nat) : Int := delta i j - m3 i j

def u3 : Array (Array Int) := #[
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[-1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, -1, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 1, 0, -1, 0, -1, 0],
  #[0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[-1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, -1, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, -1, 0, 1, 0, -1, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
  #[1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, -1, 0, 0, 0, 0, 2, 0],
  #[0, 0, 0, 0, 0, -1, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, -1, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, -1, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, -1, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, -1, 0, -1, 0, 1, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
  #[0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, -1, 0, 0, 2, 0, 0, 0],
  #[0, 0, 0, 0, 0, -1, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, -1],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, -1, 2, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, -1, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, -1],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 2, -1, 0, -1, 0, -1, 0],
  #[0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
]

def v3 : Array (Array Int) := #[
  #[0, 0, 0, 1, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0]
]

def u3Entry (i : Fin 64) (k : Fin 10) : Int := (u3[i.val]!)[k.val]!
def v3Entry (k : Fin 10) (j : Fin 64) : Int := (v3[k.val]!)[j.val]!

def dot10 (i : Fin 64) (j : Fin 64) : Int :=
  (List.range 10).foldl (fun acc k => acc +
    (u3[i.val]!)[k]! * (v3[k]!)[j.val]!) 0

/-- The 64 by 64 completion factors through dimension 10. -/
theorem rank10_factorization :
    ∀ i : Fin 64, ∀ j : Fin 64, a3 i.val j.val = dot10 i j := by
  decide

/-- Every nonzero entry of M obeys the mismatch budget one support rule. -/
theorem rank10_support :
    ∀ i : Fin 64, ∀ j : Fin 64,
      hamming3 (aOf3 j.val) (dOf3 i.val) > 1 -> m3 i.val j.val = 0 := by
  decide

def aOf2 (i : Nat) : Nat := i / 4
def dOf2 (i : Nat) : Nat := i % 4
def swapAll2 (i : Nat) : Nat := 4 * dOf2 i + aOf2 i
def m2 (i j : Nat) : Int := if j = swapAll2 i then 1 else 0
def a2 (i j : Nat) : Int := delta i j - m2 i j

def pair2 (k : Nat) : Nat × Nat :=
  match k with
  | 0 => (0, 1)
  | 1 => (0, 2)
  | 2 => (0, 3)
  | 3 => (1, 2)
  | 4 => (1, 3)
  | _ => (2, 3)

def feature2 (i k : Nat) : Int :=
  let p := pair2 k
  if i = 4 * p.1 + p.2 then 1
  else if i = 4 * p.2 + p.1 then -1
  else 0

def dot6 (i j : Fin 16) : Int :=
  (List.range 6).foldl (fun acc k => acc + feature2 i.val k * feature2 j.val k) 0

/-- The 16 by 16 zero-mismatch swap completion factors through dimension 6. -/
theorem rank6_factorization :
    ∀ i : Fin 16, ∀ j : Fin 16, a2 i.val j.val = dot6 i j := by
  decide

/-- The zero-mismatch support rule for the 16 by 16 completion. -/
theorem rank6_support :
    ∀ i : Fin 16, ∀ j : Fin 16,
      aOf2 j.val ≠ dOf2 i.val -> m2 i.val j.val = 0 := by
  decide

#print axioms LC005.rank10_factorization
#print axioms LC005.rank10_support
#print axioms LC005.rank6_factorization
#print axioms LC005.rank6_support

end LC005
