# Claim ledger

| ID | Statement | Status | Evidence | Remaining obligation |
|---|---|---|---|---|
| LC005-001 | P differs from NP. | UNKNOWN | No proof claimed. | A valid uniform separation or equivalent theorem. |
| LC005-002 | Fixed-width CNF counting has the 2026 subexponential deterministic algorithm stated by OpenAI. | PUBLISHED-PROOF; external formal artifact | OpenAI manuscript and Lean scope note. | Independent semantic audit and rebuild of the upstream formalization. |
| LC005-003 | Either NE has nearly maximal Boolean circuit hardness or constant-free VP differs from constant-free VNP over the integers. | PUBLISHED-PROOF | ECCC TR26-313, Theorem 1. | Independent proof audit. Neither disjunct alone has been converted here into P != NP. |
| LC005-004 | The q=2, zero-mismatch 16 by 16 completion factors through dimension 6 and obeys its support constraint. | FORMALLY-CHECKED | SymPy exact factorization; Lean 4.36.0 checks `rank6_factorization` and `rank6_support` with no axioms in public GitHub Actions runs 48773669873 and 48989622520. | Minimality and asymptotic generalization remain open. |
| LC005-005 | The q=3, mismatch-budget-one 64 by 64 symmetric completion factors through dimension 10 and obeys its support constraint. | FORMALLY-CHECKED | SymPy exact factorization; Lean 4.36.0 checks `rank10_factorization` and `rank10_support` with no axioms in public GitHub Actions runs 48773669873 and 48989622520. | Superseded as the best upper bound by LC005-006; asymptotic generalization remains open. |
| LC005-006 | The same 64 by 64 partial matrix has an exact rational completion of rank at most 9. | FORMALLY-CHECKED | Exact cleared-denominator factors; two independent integer replays of all 2,048 fixed equations; Lean 4.36.0 theorem `LC005.rank9_completion`, axiom-free in public GitHub Actions run 48989622520. | Prove rank 8 impossible (or find a rank-8 witness) and obtain an asymptotic construction. |
| LC005-007 | Improving the finite-field constant-degree PIT time by a polynomial factor would cross a major lower-bound frontier. | PUBLISHED-PROOF | ECCC TR26-313, Theorem 3 and Corollary 4. | Audit theorem parameters before using any candidate PIT algorithm. |

## Failed or narrowed attempts

1. **Hash variables and evaluate fewer points.** Arbitrary low-degree
   coefficients cancel under hashing; a black-box hitting set is too large.
   Surviving route: exploit the supplied circuit representation.
2. **Copy the integer sum-of-squares zero test to a finite field.** Finite
   fields admit cancellation; a scalar low-degree anisotropic invariant cannot
   simply replace the ordered integer norm. Surviving route: structured
   multi-output invariants or circuit-sensitive certificates.
3. **Treat numerical rank 9 as exact.** Numerical evidence alone was rejected.
   The bounded floating candidate was retained as a hypothesis, then converted
   by sparse rational reconstruction into the exact certificate now recorded
   as LC005-006. The surviving open question is minimality, not feasibility.
