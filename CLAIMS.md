# Claim ledger

| ID | Statement | Status | Evidence | Remaining obligation |
|---|---|---|---|---|
| LC005-001 | P differs from NP. | UNKNOWN | No proof claimed. | A valid uniform separation or equivalent theorem. |
| LC005-002 | Fixed-width CNF counting has the 2026 subexponential deterministic algorithm stated by OpenAI. | PUBLISHED-PROOF; external formal artifact | OpenAI manuscript and Lean scope note. | Independent semantic audit and rebuild of the upstream formalization. |
| LC005-003 | Either NE has nearly maximal Boolean circuit hardness or constant-free VP differs from constant-free VNP over the integers. | PUBLISHED-PROOF | ECCC TR26-313, Theorem 1. | Independent proof audit. Neither disjunct alone has been converted here into P != NP. |
| LC005-004 | The q=2, zero-mismatch 16 by 16 completion factors through dimension 6 and obeys its support constraint. | FORMALLY-CHECKED | SymPy exact factorization; Lean 4.36.0 checks `rank6_factorization` and `rank6_support` in public runs 48773669873, 48989622520, and 48992278305. | Minimality and asymptotic generalization remain open. |
| LC005-005 | The q=3, mismatch-budget-one 64 by 64 symmetric completion factors through dimension 10 and obeys its support constraint. | FORMALLY-CHECKED | SymPy exact factorization; Lean 4.36.0 checks `rank10_factorization` and `rank10_support` in the public workflow. | Superseded as an upper bound by LC005-006 and LC005-008. |
| LC005-006 | The same 64 by 64 partial matrix has an exact rational completion of rank at most 9. | FORMALLY-CHECKED | Cleared-denominator integer replay of all 2,048 fixed equations; Lean theorem `LC005.rank9_completion`; run 48989622520. | Superseded as the finite optimum by LC005-008; retained as discovery history. |
| LC005-007 | Improving the finite-field constant-degree PIT time by a polynomial factor would cross a major lower-bound frontier. | PUBLISHED-PROOF | ECCC TR26-313, Theorem 3 and Corollary 4. | Audit theorem parameters before using any candidate PIT algorithm. |
| LC005-008 | The q=3, mismatch-budget-one 64 by 64 partial matrix has minimum completion rank exactly 8 over every field. | FORMALLY-CHECKED | Integral eight-color upper certificate; forced unit-triangular 8 by 8 lower witness; Python exact replay; Lean finite declarations; public run 48992278305 at commit 17bfef54b8414628d2887cd7ee57e8c771ae79d4. | Find or refute an asymptotic rank/locality improvement; the finite theorem does not imply P != NP. |

## Failed or narrowed attempts

1. **Hash variables and evaluate fewer points.** Arbitrary low-degree
   coefficients cancel under hashing; a black-box hitting set is too large.
   Surviving route: exploit the supplied circuit representation.
2. **Copy the integer sum-of-squares zero test to a finite field.** Finite
   fields admit cancellation; a scalar low-degree anisotropic invariant cannot
   simply replace the ordered integer norm. Surviving route: structured
   multi-output invariants or circuit-sensitive certificates.
3. **Treat numerical rank 9 or 8 as exact.** Numerical evidence was used only
   for discovery. Rank 9 was rationally reconstructed and replayed exactly.
   The rank-8 fit exposed a one-hot support that simplified to a 0/1 coloring;
   minimality then came from an independent triangular lower witness.
4. **Infer asymptotic progress from one finite optimum.** Rejected. The next
   test is the general conflict graph and its chromatic/minrank growth.
