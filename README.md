# LC005: P versus NP research program

Status: active research checkpoint, 11 December 2026.

This package begins a falsifier-driven attempt on P versus NP from the
post-ETH 2026 frontier. It does **not** claim a solution. The current attack
recasts the key interpolation construction behind the new subexponential
`#SAT` algorithm as a locality-constrained minimum-rank completion problem.

## Current result

- The newest literature materially changes the landscape: fixed-width CNF
  counting is now claimed in deterministic subexponential time, with a Lean
  formalization of a slightly weaker quantitative bound.
- A November 2026 PIT theorem proves an unconditional Boolean-arithmetic
  win-win, but one branch is an arithmetic separation that does not by itself
  settle P versus NP.
- The exact small instances in this repository reproduce the published
  symmetric matrix construction: a 16 by 16 completion factors through
  dimension 6, and a 64 by 64 completion factors through dimension 10.
- Public GitHub Actions run `48773669873` rebuilt the generator output and checked
  all four finite Lean declarations under Lean 4.36.0. `#print axioms`
  reported that every theorem is axiom-free.
- Continuous optimization repeatedly approaches a rank-9 completion of the
  64 by 64 instance to about `1e-15` on the fixed constraints. No exact
  rational certificate is known yet, so this remains a heuristic candidate.

## Reproduce

```bash
python3 experiments/generate_certificates.py
python3 experiments/generate_certificates.py --check
python3 -m unittest discover -s tests -v
python3 experiments/minrank_probe.py --q 3 --mismatch-budget 1 --rank 9 --seed 914
cd lean && lake build
```

## Evidence discipline

See `CLAIMS.md`. Finite certificates do not prove an asymptotic separation.
Numerical convergence does not prove exact feasibility. The Lean declarations
check only the stated finite identities and support constraints.

Formal receipt: public commit `fad880f728333114c6be505048a27bd56974ff88`,
GitHub Actions run `48773669873`.

## Publication and licensing

Public repository: <https://github.com/jdh1701/LC005-P-vs-NP>

Archived release: <https://doi.org/10.5281/zenodo.25088705>

The research report and non-software documentation are released under
CC BY 4.0 (`LICENSE-REPORT`). The Python, Lean, tests, and workflow code are
released under the MIT License (`LICENSE-CODE`).
