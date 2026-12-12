# Complexity frontier update — 12 December 2026

No source checked here proves `P = NP` or `P != NP`. The following recent
results change restricted frontiers or sharpen interfaces relevant to LC005.

1. **General Boolean circuits.** Mishra and Santhanam's revised ECCC
   TR26-260 proves a `4n-O(log n)` lower bound for an explicit function in P.
   This improves the constant in the strongest explicit unrestricted Boolean
   circuit lower bounds, but remains linear and far below the superpolynomial
   bound needed for `P != NP`.
   <https://eccc.weizmann.ac.il/report/2026/260/>
2. **Low-degree PIT win-win.** Chukhin, Gajulapalli, Golovnev, and Mihajlin,
   ECCC TR26-313, prove an unconditional Boolean/arithmetic lower-bound
   win-win and show that even a polynomial-factor improvement to a specified
   finite-field PIT running time crosses a major lower-bound frontier. This
   remains the most actionable general interface for LC005, but neither
   disjunct currently settles P versus NP.
   <https://eccc.weizmann.ac.il/report/2026/313/>
3. **Noncommutative arithmetic circuits.** Ran Raz, ECCC TR26-359, proves
   exponential lower bounds over every field for explicit noncommutative
   polynomials and for determinant and permanent in the noncommutative model.
   The model restriction is essential; this does not imply a Boolean P-versus-
   NP separation.
   <https://eccc.weizmann.ac.il/report/2026/359/>
4. **Bounded-read PIT.** Shiva Kintali's 10 December preprint claims
   polynomial-time white-box PIT for every fixed read bound and
   quasipolynomial black-box PIT for arbitrary-depth bounded-read formulas.
   This is a recent preprint rather than an independently audited theorem and
   concerns a restricted formula class, so LC005 records it without importing
   it as a verified premise.
   <https://hexagonmath.org/2612.01020v1>
5. **Proof complexity and formalization.** Uezato and Sonoda's arXiv
   2612.06123 gives uniform subexponential `TC^0`-Frege refutations for CNFs
   and reports a Lean 4 formalization. These are strong proof-system upper
   bounds, not circuit lower bounds or a P-versus-NP resolution.
   <https://arxiv.org/abs/2612.06123>

The new LC005 rank-eight result is independent of these papers: it exactly
solves one 64 by 64 finite completion instance. Its research value is as a
falsifier and structural clue. The earlier conjecture that this instance might
force rank nine was false; the eight-color construction shows why. Any viable
asymptotic route must now rule out analogous bounded-color partitions as the
dimension grows or prove that their required number of colors grows fast
enough to cross the relevant complexity threshold.
