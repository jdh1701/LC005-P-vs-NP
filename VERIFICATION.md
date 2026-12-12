# Verification receipt

Current checkpoint: 12 December 2026.

- Certificate source commit: `17bfef54b8414628d2887cd7ee57e8c771ae79d4`
- Public GitHub Actions run: `48992278305` (success)
- Lean version: 4.36.0
- Python replay: all exact regression tests passed
- Rank-eight upper replay: all 2,048 fixed equations checked with integer arithmetic
- Rank-eight lower replay: unit-triangular witness checked; exhaustive search confirms length 8 is maximal for this witness method
- Placeholder gate: passed
- Lean declarations checked:
  - `LC005.rank6_factorization`
  - `LC005.rank6_support`
  - `LC005.rank10_factorization`
  - `LC005.rank10_support`
  - `LC005.rank9_completion`
  - `LC005.rank8_completion`
  - `LC005.anchor8_size`
  - `LC005.anchor8_distinct`
  - `LC005.anchor8_upper_fixed`
  - `LC005.anchor8_upper_delta`
- Axiom audit: the workflow completed successfully and printed the theorem dependencies.

Formal scope: these are finite factorization, support, completion, and witness
certificates. Together with the standard unit-triangular-minor lemma, the
upper and lower certificates establish exact minimum rank 8 for one 64 by 64
partial matrix over every field. They do not prove an asymptotic circuit lower
bound or P != NP.

Current workflow receipt:
https://github.com/jdh1701/LC005-P-vs-NP/actions/runs/48992278305

Earlier exact rank-nine receipt:
https://github.com/jdh1701/LC005-P-vs-NP/actions/runs/48989622520

Initial publication receipt:
https://github.com/jdh1701/LC005-P-vs-NP/actions/runs/48773669873
