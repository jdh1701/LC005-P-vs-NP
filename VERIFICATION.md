# Verification receipt

Current checkpoint: 12 December 2026.

- Formal source commit: `13a4104ebcf52ad72261701acc94c1ff9550191b`
- Public GitHub Actions run: `48989622520` (success)
- Lean version: 4.36.0
- Python replay: 4 exact tests passed
- Rank-nine replay: all 2,048 fixed equations checked with integer arithmetic
- Placeholder gate: passed
- Lean declarations checked:
  - `LC005.rank6_factorization`
  - `LC005.rank6_support`
  - `LC005.rank10_factorization`
  - `LC005.rank10_support`
  - `LC005.rank9_completion`
- Axiom audit: all five declarations reported that they do not depend on any
  axioms.

Formal scope: these are finite factorization, support, and completion
certificates. The rank-nine witness proves a rank-at-most-nine upper bound for
one 64 by 64 partial matrix. It does not prove minimal rank, an asymptotic
circuit lower bound, or P != NP.

Current workflow receipt:
https://github.com/jdh1701/LC005-P-vs-NP/actions/runs/48989622520

Initial publication receipt:
https://github.com/jdh1701/LC005-P-vs-NP/actions/runs/48773669873
