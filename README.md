# LC005: P versus NP research program

Status: active research checkpoint, 12 December 2026.

This package records a falsifier-driven attempt on P versus NP from the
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
- The exact small instances reproduce the published symmetric construction:
  a 16 by 16 completion factors through dimension 6, and a symmetric 64 by 64
  completion factors through dimension 10.
- The 64 by 64 instance now has an **exact rational completion factoring
  through dimension 9**. The certificate clears denominators, checks all 2,048
  fixed equations with integer arithmetic, and is independently replayed in
  Lean theorem `LC005.rank9_completion`.
- Public GitHub Actions run `48989622520` regenerated both certificate sets,
  passed four exact Python tests, built all five finite Lean declarations under
  Lean 4.36.0, and reported each theorem axiom-free.
- This proves only a finite upper bound (completion rank at most 9). Rank-8
  impossibility, an asymptotic family, and P versus NP remain open.

## Reproduce

```bash
python3 experiments/generate_certificates.py --check
python3 experiments/generate_rank9_certificate.py --check
python3 -m unittest discover -s tests -v
cd lean && lake build
```

## Evidence discipline

See `CLAIMS.md`. Finite certificates do not prove an asymptotic separation.
The new rank-at-most-9 witness is exact, but minimality has not been established.
The Lean declarations check only the stated finite identities and support
constraints.

Current formal receipt: public commit
`13a4104ebcf52ad72261701acc94c1ff9550191b`, GitHub Actions run
`48989622520`. The initial publication receipt remains commit
`fad880f728333114c6be505048a27bd56974ff88`, run `48773669873`.

## Publication and licensing

Public repository: <https://github.com/jdh1701/LC005-P-vs-NP>

Archived release v1.0.0: <https://doi.org/10.5281/zenodo.25088705>

The archived v1.0.0 predates the rank-nine certificate. A later archive version
is required to preserve the new certificate and revised report.

The research report and non-software documentation are released under
CC BY 4.0 (`LICENSE-REPORT`). The Python, Lean, tests, and workflow code are
released under the MIT License (`LICENSE-CODE`).
