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
- The 64 by 64 mismatch-budget-one instance has an **exact minimum completion
  rank of 8 over every field**. A 0/1 eight-color factorization gives the upper
  bound; a forced unit-triangular 8 by 8 submatrix gives the lower bound.
- Python replays all 2,048 fixed equations. Lean checks the exact eight-color
  completion and the finite hypotheses of the triangular lower witness.
- Public GitHub Actions run `48992278305` regenerated the certificates, passed
  all exact tests, built the Lean project under Lean 4.36.0, and completed the
  axiom audit successfully.
- This is one finite theorem. It does not provide an asymptotic family, a
  circuit lower bound, or a proof that P differs from NP.

## Reproduce

```bash
python3 experiments/generate_certificates.py --check
python3 experiments/generate_rank9_certificate.py --check
python3 experiments/generate_rank8_certificate.py --check
python3 experiments/triangular_lower_bound.py --check
python3 -m unittest discover -s tests -v
cd lean && lake build
```

## Evidence discipline

See `CLAIMS.md`. The rank-eight equality is exact for the stated finite partial
matrix only. The next discriminating question is whether the associated
conflict-graph chromatic number or true minrank has a scalable law at larger
alphabet sizes.

Current certificate receipt: public commit
`17bfef54b8414628d2887cd7ee57e8c771ae79d4`, GitHub Actions run
`48992278305`. Earlier rank-nine receipt: commit
`13a4104ebcf52ad72261701acc94c1ff9550191b`, run `48989622520`.

## Publication and licensing

Public repository: <https://github.com/jdh1701/LC005-P-vs-NP>

Archived release v1.0.0: <https://doi.org/10.5281/zenodo.25088705>

The archived v1.0.0 predates the exact rank-eight theorem. Edition 1.1 adds
the comprehensive report, both rank-eight certificates, the rank-nine
discovery trail, replay programs, and CI receipts.

The research report and non-software documentation are released under
CC BY 4.0 (`LICENSE-REPORT`). The Python, Lean, tests, and workflow code are
released under the MIT License (`LICENSE-CODE`).
