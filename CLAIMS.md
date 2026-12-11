# Claim ledger

| ID | Statement | Status | Evidence | Remaining obligation |
|---|---|---|---|---|
| LC005-001 | P differs from NP. | UNKNOWN | No proof claimed. | A valid uniform separation or equivalent theorem. |
| LC005-002 | Fixed-width CNF counting has the 2026 subexponential deterministic algorithm stated by OpenAI. | PUBLISHED-PROOF; external formal artifact | OpenAI manuscript and Lean scope note. | Independent semantic audit and rebuild of the upstream formalization. |
| LC005-003 | Either NE has nearly maximal Boolean circuit hardness or constant-free VP differs from constant-free VNP over the integers. | PUBLISHED-PROOF | ECCC TR26-313, Theorem 1. | Independent proof audit. Neither disjunct alone has been converted here into P != NP. |
| LC005-004 | The q=2, zero-mismatch 16 by 16 completion factors through dimension 6 and obeys its support constraint. | FORMALLY-CHECKED | SymPy exact factorization; Lean 4.36.0 checks `rank6_factorization` and `rank6_support` with no axioms in public GitHub Actions run 48773669873. | Minimality and asymptotic generalization remain open. |
| LC005-005 | The q=3, mismatch-budget-one 64 by 64 symmetric completion factors through dimension 10 and obeys its support constraint. | FORMALLY-CHECKED | SymPy exact factorization; Lean 4.36.0 checks `rank10_factorization` and `rank10_support` with no axioms in public GitHub Actions run 48773669873. | Rank 9 exactification/refutation and asymptotic generalization remain open. |
| LC005-006 | The same 64 by 64 partial matrix has an exact rank-9 completion. | HYPOTHESIS | Repeated bounded-factor nonlinear fits; best fixed-entry error about 1.2e-15 after refinement. | Exact rational/algebraic witness or a proof of infeasibility. |
| LC005-007 | Improving the finite-field constant-degree PIT time by a polynomial factor would cross a major lower-bound frontier. | PUBLISHED-PROOF | ECCC TR26-313, Theorem 3 and Corollary 4. | Audit theorem parameters before using any candidate PIT algorithm. |

## Failed or narrowed attempts

1. **Hash variables and evaluate fewer points.** Arbitrary low-degree
   coefficients cancel under hashing; a black-box hitting set is too large.
   Surviving route: exploit the supplied circuit representation.
2. **Copy the integer sum-of-squares zero test to a finite field.** Finite
   fields admit cancellation; a scalar low-degree anisotropic invariant cannot
   simply replace the ordered integer norm. Surviving route: structured
   multi-output invariants or circuit-sensitive certificates.
3. **Treat numerical rank 9 as exact.** Rejected. The fixed constraints are
   nearly satisfied, but floating optimization is not a proof. The candidate
   is retained only because its factors remain bounded after refinement.
