#!/usr/bin/env python3
"""Generate exact integer rank-factorization data for the Lean checker.

The q=3 certificate is the symmetric construction from OpenAI's 2026
subexponential #SAT paper, specialized to r=2 and mismatch budget 1.
The matrix A = I - M has rank 10.  A rank factorization A = U*V is
computed over the rationals; for this instance SymPy returns integers.
"""

from __future__ import annotations

import itertools
import sys
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
LEAN_OUT = ROOT / "lean" / "LC005" / "RankCertificates.lean"


def coordinates(q: int):
    seqs = list(itertools.product(range(2), repeat=q))
    return seqs, list(itertools.product(seqs, seqs))


def symmetric_completion(q: int) -> sp.Matrix:
    seqs, coords = coordinates(q)
    dim = len(coords)
    index = {u: i for i, u in enumerate(coords)}
    identity = sp.eye(dim)
    swaps = []
    for s in range(q):
        p = sp.zeros(dim)
        for i, (a, d) in enumerate(coords):
            aa, dd = list(a), list(d)
            aa[s], dd[s] = dd[s], aa[s]
            p[i, index[(tuple(aa), tuple(dd))]] = 1
        swaps.append(p)
    complete_swap = sp.eye(dim)
    for p in swaps:
        complete_swap *= p
    # For q=3, f(z)=1-2z and W=(q I-sum(P_s))/2, hence
    # f(W)=sum(P_s)-(q-1)I.
    m = complete_swap * (sum(swaps, sp.zeros(dim)) - (q - 1) * identity)
    return identity - m


def rank_factorization(a: sp.Matrix):
    _rref, pivots = a.rref()
    u = a[:, list(pivots)]
    _rref_t, pivot_rows = u.T.rref()
    rows = list(pivot_rows)
    v = u[rows, :].inv() * a[rows, :]
    assert u * v == a
    return u, v


def lean_array(matrix: sp.Matrix) -> str:
    rows = []
    for i in range(matrix.rows):
        values = ", ".join(str(int(matrix[i, j])) for j in range(matrix.cols))
        rows.append(f"  #[{values}]")
    return "#[\n" + ",\n".join(rows) + "\n]"


def generate(*, check: bool = False) -> None:
    a3 = symmetric_completion(3)
    u3, v3 = rank_factorization(a3)
    assert a3.rank() == 10
    assert all(x.q == 1 for x in u3) and all(x.q == 1 for x in v3)

    source = f'''import Std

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

def u3 : Array (Array Int) := {lean_array(u3)}

def v3 : Array (Array Int) := {lean_array(v3)}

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
'''
    if check:
        if not LEAN_OUT.exists() or LEAN_OUT.read_text() != source:
            raise SystemExit(f"generated Lean source is stale: {LEAN_OUT}")
        print(f"checked {LEAN_OUT}")
        return
    LEAN_OUT.parent.mkdir(parents=True, exist_ok=True)
    LEAN_OUT.write_text(source)
    print(f"wrote {LEAN_OUT}")


if __name__ == "__main__":
    generate(check="--check" in sys.argv[1:])
