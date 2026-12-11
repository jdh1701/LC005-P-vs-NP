# Verification receipt

Publication checkpoint: 11 December 2026.

- Source commit: `9764c91cd358db714028a964d3e0662eec01a47b`
- Final GitHub Actions run: `48768582868` (success)
- Lean version: 4.36.0
- Python replay: 2 exact tests passed
- Placeholder gate: passed
- Lean declarations checked:
  - `LC005.rank6_factorization`
  - `LC005.rank6_support`
  - `LC005.rank10_factorization`
  - `LC005.rank10_support`
- Axiom audit: all four declarations reported that they do not depend on any axioms.

Formal scope: these are finite factorization and support certificates. They do
not prove minimal rank, an asymptotic circuit lower bound, or P != NP.

Workflow receipt:
https://github.com/jdh1701/Alexandria_Omega_New/actions/runs/48768582868
