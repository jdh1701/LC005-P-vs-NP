#!/usr/bin/env python3
"""Generate and exactly replay the rank-eight coloring certificate."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CERTIFICATE = ROOT / "certificates" / "rank8_coloring.json"
LEAN_OUT = ROOT / "lean" / "LC005" / "Rank8Certificate.lean"


def bit(x: int, s: int) -> int:
    return (x >> s) & 1


def hamming3(x: int, y: int) -> int:
    return sum(bit(x, s) != bit(y, s) for s in range(3))


def load_and_verify():
    data = json.loads(CERTIFICATE.read_text())
    colors = [int(x) for x in data["colors"]]
    groups = [[int(x) for x in group] for group in data["groups"]]
    assert len(colors) == 64
    assert len(groups) == 8 and all(len(group) == 4 for group in groups)
    assert sorted(x for group in groups for x in group) == [
        i for i, color in enumerate(colors) if color < 8
    ]
    for color, group in enumerate(groups):
        assert all(colors[i] == color for i in group)

    checked = 0
    for i in range(64):
        d = i % 8
        for j in range(64):
            ap = j // 8
            if hamming3(d, ap) > 1:
                value = int(colors[i] < 8 and colors[i] == colors[j])
                assert value == int(i == j), (i, j, value)
                checked += 1
    assert checked == 2048
    return data, checked


def source(data) -> str:
    colors = ", ".join(str(int(x)) for x in data["colors"])
    return f'''import LC005.RankCertificates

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

def colorOf8 : Array Nat := #[{colors}]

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
'''


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    data, checked = load_and_verify()
    generated = source(data)
    if args.write:
        LEAN_OUT.write_text(generated)
    if args.check:
        assert LEAN_OUT.read_text() == generated
    print({"fixed_equations": checked, "colors": 8, "class_size": 4})


if __name__ == "__main__":
    main()
