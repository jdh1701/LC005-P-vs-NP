#!/usr/bin/env python3
"""Sparse-Jacobian rank-eight least-squares probe (heuristic only)."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares
from scipy.sparse import csr_matrix

sys.path.insert(0, str(Path(__file__).resolve().parent))
from minrank_probe import completion_constraints
from rank8_refine import rebalance


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--load", type=Path, required=True)
    parser.add_argument("--save", type=Path)
    parser.add_argument("--max-nfev", type=int, default=5000)
    args = parser.parse_args()

    _coords, mask, target = completion_constraints(3, 1)
    ii, jj = np.nonzero(mask)
    observed = target[ii, jj]
    dim, rank = 64, 8
    saved = np.load(args.load)
    u, v = rebalance(saved["u"], saved["v"])
    x0 = np.r_[u.ravel(), v.ravel()]

    def residual(z):
        uu = z[: dim * rank].reshape(dim, rank)
        vv = z[dim * rank :].reshape(rank, dim)
        return np.sum(uu[ii, :] * vv[:, jj].T, axis=1) - observed

    jac_rows = np.repeat(np.arange(len(ii)), 2 * rank)

    def jacobian(z):
        uu = z[: dim * rank].reshape(dim, rank)
        vv = z[dim * rank :].reshape(rank, dim)
        cols_u = (ii[:, None] * rank + np.arange(rank)).ravel()
        cols_v = (dim * rank + np.arange(rank)[:, None] * dim + jj).T.ravel()
        cols = np.c_[cols_u.reshape(-1, rank), cols_v.reshape(-1, rank)].ravel()
        data = np.c_[vv[:, jj].T, uu[ii, :]].ravel()
        return csr_matrix((data, (jac_rows, cols)), shape=(len(ii), 2 * dim * rank))

    result = least_squares(
        residual,
        x0,
        jac=jacobian,
        method="trf",
        tr_solver="lsmr",
        x_scale="jac",
        ftol=1e-14,
        xtol=1e-14,
        gtol=1e-14,
        max_nfev=args.max_nfev,
        verbose=1,
    )
    u = result.x[: dim * rank].reshape(dim, rank)
    v = result.x[dim * rank :].reshape(rank, dim)
    err = residual(result.x)
    print(
        {
            "cost": float(result.cost),
            "max_error": float(np.max(np.abs(err))),
            "max_factor": float(max(np.max(np.abs(u)), np.max(np.abs(v)))),
            "optimality": float(result.optimality),
            "nfev": result.nfev,
            "success": bool(result.success),
            "message": result.message,
        }
    )
    if args.save is not None:
        u, v = rebalance(u, v)
        np.savez(args.save, u=u, v=v)


if __name__ == "__main__":
    main()
