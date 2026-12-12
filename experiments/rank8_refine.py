#!/usr/bin/env python3
"""Heuristic rank-eight continuation probe (not a proof certificate)."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

sys.path.insert(0, str(Path(__file__).resolve().parent))
from minrank_probe import completion_constraints


def rebalance(u: np.ndarray, v: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    q, r = np.linalg.qr(u)
    p, s, wt = np.linalg.svd(r @ v, full_matrices=False)
    root = np.sqrt(s)
    return (q @ p) * root, root[:, None] * wt


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=3)
    parser.add_argument("--stages", type=int, default=8)
    parser.add_argument("--maxiter", type=int, default=30000)
    parser.add_argument("--save", type=Path)
    parser.add_argument("--load", type=Path)
    args = parser.parse_args()

    _coords, mask, target = completion_constraints(3, 1)
    dim, rank = 64, 8
    if args.load is None:
        rng = np.random.default_rng(args.seed)
        x = rng.normal(scale=0.1, size=2 * dim * rank)
    else:
        saved = np.load(args.load)
        x = np.r_[saved["u"].ravel(), saved["v"].ravel()]

    def objective(z):
        u = z[: dim * rank].reshape(dim, rank)
        v = z[dim * rank :].reshape(rank, dim)
        error = (u @ v - target) * mask
        loss = 0.5 * np.sum(error * error)
        gradient = np.r_[(error @ v.T).ravel(), (u.T @ error).ravel()]
        return loss, gradient

    result = None
    for stage in range(args.stages):
        result = minimize(
            objective,
            x,
            jac=True,
            method="L-BFGS-B",
            options={
                "maxiter": args.maxiter,
                "maxfun": args.maxiter * 3,
                "ftol": 1e-15,
                "gtol": 1e-13,
                "maxls": 200,
                "maxcor": 50,
            },
        )
        u = result.x[: dim * rank].reshape(dim, rank)
        v = result.x[dim * rank :].reshape(rank, dim)
        residual = (u @ v - target) * mask
        print(
            {
                "stage": stage,
                "loss": float(0.5 * np.sum(residual * residual)),
                "max_error": float(np.max(np.abs(residual))),
                "max_factor": float(max(np.max(np.abs(u)), np.max(np.abs(v)))),
                "nit": result.nit,
                "success": bool(result.success),
                "message": str(result.message),
            },
            flush=True,
        )
        u, v = rebalance(u, v)
        x = np.r_[u.ravel(), v.ravel()]

    if args.save is not None and result is not None:
        u = x[: dim * rank].reshape(dim, rank)
        v = x[dim * rank :].reshape(rank, dim)
        np.savez(args.save, u=u, v=v, seed=args.seed)


if __name__ == "__main__":
    main()
