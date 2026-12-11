#!/usr/bin/env python3
"""Exact and heuristic probes for the locality/min-rank completion.

Evidence policy:
- SymPy ranks and factorizations are exact over Q.
- SciPy low-rank fits are heuristic only.
- A small residual is not an exact completion and may be a border-rank
  artifact with diverging free entries.
"""

from __future__ import annotations

import argparse
import itertools

import numpy as np
import sympy as sp
from scipy.optimize import minimize


def coordinates(q: int):
    seqs = list(itertools.product(range(2), repeat=q))
    return seqs, list(itertools.product(seqs, seqs))


def completion_constraints(q: int, mismatch_budget: int):
    _seqs, coords = coordinates(q)
    dim = len(coords)
    mask = np.zeros((dim, dim), dtype=bool)
    target = np.zeros((dim, dim), dtype=float)
    for i, (_a, d) in enumerate(coords):
        for j, (a_prime, _d_prime) in enumerate(coords):
            if sum(x != y for x, y in zip(a_prime, d)) > mismatch_budget:
                mask[i, j] = True
                target[i, j] = float(i == j)
    return coords, mask, target


def symmetric_exact(q: int):
    seqs, coords = coordinates(q)
    dim = len(coords)
    index = {u: i for i, u in enumerate(coords)}
    identity = sp.eye(dim)
    swaps = []
    for s in range(q):
        p = sp.zeros(dim)
        for i, (a, d) in enumerate(coords):
            aa, dd = list(a), list(d)
            aa[s], dd[s] = dd[s], aa[s]
            p[i, index[(tuple(aa), tuple(dd))]] = 1
        swaps.append(p)
    complete = sp.eye(dim)
    for p in swaps:
        complete *= p
    if q == 2:
        m = complete
    elif q == 3:
        m = complete * (sum(swaps, sp.zeros(dim)) - 2 * identity)
    else:
        raise ValueError("exact built-in certificate supports q=2 or q=3")
    a = identity - m
    return a, a.rank()


def heuristic_fit(q: int, mismatch_budget: int, rank: int, seed: int):
    _coords, mask, target = completion_constraints(q, mismatch_budget)
    dim = target.shape[0]
    rng = np.random.default_rng(seed)
    x0 = rng.normal(scale=0.1, size=2 * dim * rank)

    def objective(x):
        u = x[: dim * rank].reshape(dim, rank)
        v = x[dim * rank :].reshape(rank, dim)
        error = (u @ v - target) * mask
        loss = 0.5 * np.sum(error * error)
        gradient = np.r_[(error @ v.T).ravel(), (u.T @ error).ravel()]
        return loss, gradient

    result = minimize(
        objective,
        x0,
        jac=True,
        method="L-BFGS-B",
        options={"maxiter": 12000, "ftol": 1e-15, "gtol": 1e-11, "maxls": 100},
    )
    u = result.x[: dim * rank].reshape(dim, rank)
    v = result.x[dim * rank :].reshape(rank, dim)
    residual = (u @ v - target) * mask
    return {
        "loss": float(0.5 * np.sum(residual * residual)),
        "max_fixed_entry_error": float(np.max(np.abs(residual))),
        "max_factor_magnitude": float(max(np.max(np.abs(u)), np.max(np.abs(v)))),
        "converged": bool(result.success),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--q", type=int, default=3)
    parser.add_argument("--mismatch-budget", type=int, default=1)
    parser.add_argument("--rank", type=int, default=9)
    parser.add_argument("--seed", type=int, default=914)
    args = parser.parse_args()

    if args.q in (2, 3):
        exact, exact_rank = symmetric_exact(args.q)
        print({"exact_symmetric_rank": exact_rank, "dimension": exact.rows})
    print(heuristic_fit(args.q, args.mismatch_budget, args.rank, args.seed))


if __name__ == "__main__":
    main()
