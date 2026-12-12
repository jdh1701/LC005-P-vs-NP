#!/usr/bin/env python3
"""Generate and exactly replay the rational rank-nine Lean certificate."""

from __future__ import annotations

import argparse
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CERTIFICATE = ROOT / "certificates" / "rank9_rational.json"
LEAN_OUT = ROOT / "lean" / "LC005" / "Rank9Certificate.lean"


def coordinates():
    seqs = list(itertools.product(range(2), repeat=3))
    return list(itertools.product(seqs, seqs))


def lean_array(matrix: list[list[int]]) -> str:
    return "#[\n" + ",\n".join(
        "  #[" + ", ".join(str(x) for x in row) + "]" for row in matrix
    ) + "\n]"


def bootstrap(npz_path: Path) -> None:
    import numpy as np

    saved = np.load(npz_path)
    u = [[Fraction(float(x)).limit_denominator(1_000_000) for x in row]
         for row in saved["u"]]
    v = [[Fraction(float(saved["v"][k, j])).limit_denominator(1_000_000)
          for j in range(64)] for k in range(9)]

    u_den = [math.lcm(*(u[i][k].denominator for i in range(64))) for k in range(9)]
    v_den = [math.lcm(*(v[k][j].denominator for j in range(64))) for k in range(9)]
    products = [u_den[k] * v_den[k] for k in range(9)]
    common_den = math.lcm(*products)
    scale = [common_den // products[k] for k in range(9)]
    u_int = [[int(u[i][k] * u_den[k]) for k in range(9)] for i in range(64)]
    v_int = [[int(v[k][j] * v_den[k]) for j in range(64)] for k in range(9)]

    data = {
        "format": "LC005 rank-nine rational certificate v1",
        "common_denominator": common_den,
        "u_column_denominators": u_den,
        "v_row_denominators": v_den,
        "coordinate_scales": scale,
        "u_integer": u_int,
        "v_integer": v_int,
    }
    CERTIFICATE.parent.mkdir(parents=True, exist_ok=True)
    CERTIFICATE.write_text(json.dumps(data, indent=2) + "\n")
    print(f"wrote {CERTIFICATE}")


def load_and_verify():
    data = json.loads(CERTIFICATE.read_text())
    common = int(data["common_denominator"])
    scale = [int(x) for x in data["coordinate_scales"]]
    u = [[int(x) for x in row] for row in data["u_integer"]]
    v = [[int(x) for x in row] for row in data["v_integer"]]
    assert len(u) == 64 and all(len(row) == 9 for row in u)
    assert len(v) == 9 and all(len(row) == 64 for row in v)
    assert common > 0 and len(scale) == 9

    checked = 0
    for i, (_a, d) in enumerate(coordinates()):
        for j, (ap, _dp) in enumerate(coordinates()):
            if sum(x != y for x, y in zip(ap, d)) > 1:
                value = sum(scale[k] * u[i][k] * v[k][j] for k in range(9))
                assert value == common * int(i == j), (i, j, value)
                checked += 1
    assert checked == 2048
    return data, checked


def source(data) -> str:
    common = int(data["common_denominator"])
    scale = [int(x) for x in data["coordinate_scales"]]
    u = [[int(x) for x in row] for row in data["u_integer"]]
    v = [[int(x) for x in row] for row in data["v_integer"]]
    return f'''import LC005.RankCertificates

/-!
An exact rational rank-nine completion for the LC005 q=3 finite instance.

The rational factors are encoded with per-coordinate denominators.  After
clearing them, `commonDen9` times every fixed partial-matrix entry equals a
nine-term integer dot product.  This is a finite result; it does not prove a
rank-nine asymptotic family or P != NP.
-/

namespace LC005

set_option maxRecDepth 100000
set_option maxHeartbeats 0

def commonDen9 : Int := {common}
def scale9 : Array Int := #[{", ".join(str(x) for x in scale)}]

def u9Int : Array (Array Int) := {lean_array(u)}

def v9Int : Array (Array Int) := {lean_array(v)}

def dot9Scaled (i : Fin 64) (j : Fin 64) : Int :=
  (List.range 9).foldl (fun acc k => acc +
    scale9[k]! * (u9Int[i.val]!)[k]! * (v9Int[k]!)[j.val]!) 0

/-- The q=3, mismatch-budget-one partial matrix has a rational completion
factoring through dimension nine. -/
theorem rank9_completion :
    ∀ i : Fin 64, ∀ j : Fin 64,
      hamming3 (aOf3 j.val) (dOf3 i.val) > 1 ->
      dot9Scaled i j = commonDen9 * delta i.val j.val := by
  decide

#print axioms LC005.rank9_completion

end LC005
'''


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--bootstrap-npz", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.bootstrap_npz:
        bootstrap(args.bootstrap_npz)
    data, checked = load_and_verify()
    generated = source(data)
    if args.check:
        if not LEAN_OUT.exists() or LEAN_OUT.read_text() != generated:
            raise SystemExit(f"generated Lean source is stale: {LEAN_OUT}")
        print(f"checked {checked} exact rational constraints and {LEAN_OUT}")
    else:
        LEAN_OUT.parent.mkdir(parents=True, exist_ok=True)
        LEAN_OUT.write_text(generated)
        print(f"verified {checked} exact rational constraints")
        print(f"wrote {LEAN_OUT}")


if __name__ == "__main__":
    main()
