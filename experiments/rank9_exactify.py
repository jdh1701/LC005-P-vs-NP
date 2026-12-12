#!/usr/bin/env python3
"""Diagnose and attempt to exactify the LC005 rank-nine candidate.

The 64 by 64 partial matrix has rows (a,d) and columns (a',d').  Whenever
Hamming(d,a') > 1, its fixed 8 by 8 block is the matrix unit e_{a'} e_d^T.
We fit U V to those fixed entries, then remove the GL(9) gauge by making nine
well-conditioned rows of U the identity.  The normalized factors are tested
against rational grids.  Passing the numerical test is not an exact proof.
"""

from __future__ import annotations

import argparse
import itertools
from fractions import Fraction

import numpy as np
from scipy.linalg import qr
from scipy.optimize import minimize
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import svds


def coordinates(q: int = 3):
    seqs = list(itertools.product(range(2), repeat=q))
    return list(itertools.product(seqs, seqs))


def constraints():
    coords = coordinates()
    dim = len(coords)
    mask = np.zeros((dim, dim), dtype=bool)
    target = np.zeros((dim, dim), dtype=float)
    for i, (_a, d) in enumerate(coords):
        for j, (ap, _dp) in enumerate(coords):
            if sum(x != y for x, y in zip(ap, d)) > 1:
                mask[i, j] = True
                target[i, j] = float(i == j)
    return coords, mask, target


def fit(seed: int, rank: int = 9, maxiter: int = 30000):
    _coords, mask, target = constraints()
    dim = target.shape[0]
    rng = np.random.default_rng(seed)
    x0 = rng.normal(scale=0.1, size=2 * dim * rank)

    def objective(x):
        u = x[: dim * rank].reshape(dim, rank)
        v = x[dim * rank :].reshape(rank, dim)
        error = (u @ v - target) * mask
        loss = 0.5 * np.sum(error * error)
        grad = np.r_[(error @ v.T).ravel(), (u.T @ error).ravel()]
        return loss, grad

    result = minimize(
        objective,
        x0,
        jac=True,
        method="L-BFGS-B",
        options={"maxiter": maxiter, "ftol": 1e-15, "gtol": 1e-12, "maxls": 100},
    )
    u = result.x[: dim * rank].reshape(dim, rank)
    v = result.x[dim * rank :].reshape(rank, dim)
    error = (u @ v - target) * mask
    return u, v, {
        "seed": seed,
        "success": bool(result.success),
        "iterations": int(result.nit),
        "loss": float(0.5 * np.sum(error * error)),
        "max_error": float(np.max(np.abs(error))),
        "max_factor": float(max(np.max(np.abs(u)), np.max(np.abs(v)))),
    }


def normalize_gauge(u: np.ndarray, v: np.ndarray):
    # QR with column pivoting on U^T selects independent rows of U.
    _q, _r, piv = qr(u.T, pivoting=True, mode="economic")
    rows = np.asarray(piv[: u.shape[1]], dtype=int)
    basis = u[rows, :]
    un = u @ np.linalg.inv(basis)
    vn = basis @ v
    return un, vn, rows, float(np.linalg.cond(basis))


def rationalize(x: np.ndarray, denominator: int):
    flat = [Fraction(float(z)).limit_denominator(denominator) for z in x.ravel()]
    y = np.array([float(z) for z in flat], dtype=float).reshape(x.shape)
    return flat, y


def rational_diagnostics(u: np.ndarray, v: np.ndarray):
    _coords, mask, target = constraints()
    results = []
    for denominator in (2, 3, 4, 6, 8, 12, 16, 24, 32, 64, 128, 256, 1024, 10000):
        _uf, ur = rationalize(u, denominator)
        _vf, vr = rationalize(v, denominator)
        fixed_error = (ur @ vr - target) * mask
        results.append({
            "denominator": denominator,
            "u_rounding": float(np.max(np.abs(u - ur))),
            "v_rounding": float(np.max(np.abs(v - vr))),
            "fixed_error": float(np.max(np.abs(fixed_error))),
        })
    return results


def block_residuals(u: np.ndarray, v: np.ndarray):
    coords, _mask, _target = constraints()
    by_d = {d: [i for i, (_a, dd) in enumerate(coords) if dd == d]
            for d in itertools.product(range(2), repeat=3)}
    by_ap = {a: [j for j, (aa, _dp) in enumerate(coords) if aa == a]
             for a in itertools.product(range(2), repeat=3)}
    out = []
    eye_units = np.eye(8)
    seqs = list(itertools.product(range(2), repeat=3))
    index = {x: i for i, x in enumerate(seqs)}
    for d, rows in by_d.items():
        for ap, cols in by_ap.items():
            dist = sum(x != y for x, y in zip(d, ap))
            if dist > 1:
                target = np.outer(eye_units[:, index[ap]], eye_units[index[d], :])
                out.append(float(np.max(np.abs(u[rows] @ v[:, cols] - target))))
    return {"fixed_blocks": len(out), "max_block_error": max(out)}


def gauge_fixed_jacobian(u: np.ndarray, v: np.ndarray, gauge_rows: np.ndarray):
    """Jacobian after deleting the 9x9 GL(9) gauge variables from U."""
    _coords, mask, _target = constraints()
    fixed_u = set(int(i) for i in gauge_rows)
    free_rows = [i for i in range(64) if i not in fixed_u]
    ubase = {i: 9 * k for k, i in enumerate(free_rows)}
    vbase = 9 * len(free_rows)
    rr, cc, data = [], [], []
    equation = 0
    for i, j in zip(*np.nonzero(mask)):
        if i in ubase:
            for k in range(9):
                rr.append(equation)
                cc.append(ubase[i] + k)
                data.append(v[k, j])
        for k in range(9):
            rr.append(equation)
            cc.append(vbase + 9 * j + k)
            data.append(u[i, k])
        equation += 1
    jac = coo_matrix((data, (rr, cc)), shape=(equation, vbase + 9 * 64)).tocsr()
    return jac


def jacobian_diagnostics(u: np.ndarray, v: np.ndarray, gauge_rows: np.ndarray):
    jac = gauge_fixed_jacobian(u, v, gauge_rows)
    # Small singular values discriminate an isolated solution (full column
    # rank after gauge fixing) from a positive-dimensional family.
    singular = svds(jac, k=12, which="SM", return_singular_vectors=False,
                    tol=1e-10, maxiter=100000)
    singular.sort()
    return {
        "shape": list(jac.shape),
        "smallest_singular_values": [float(x) for x in singular],
        "numerical_nullity_below_1e-8": int(np.sum(singular < 1e-8)),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seeds", default="914")
    parser.add_argument("--maxiter", type=int, default=30000)
    parser.add_argument("--load", default="")
    parser.add_argument("--save", default="")
    args = parser.parse_args()

    best = None
    if args.load:
        saved = np.load(args.load)
        x = saved["x"]
        u = x[: 64 * 9].reshape(64, 9)
        v = x[64 * 9 :].reshape(9, 64)
        _coords, mask, target = constraints()
        error = (u @ v - target) * mask
        metrics = {
            "seed": "loaded",
            "success": True,
            "iterations": 0,
            "loss": float(0.5 * np.sum(error * error)),
            "max_error": float(np.max(np.abs(error))),
            "max_factor": float(max(np.max(np.abs(u)), np.max(np.abs(v)))),
        }
        print({"fit": metrics})
        best = (u, v, metrics)
    else:
        for seed in (int(x) for x in args.seeds.split(",")):
            u, v, metrics = fit(seed, maxiter=args.maxiter)
            print({"fit": metrics})
            if best is None or metrics["max_error"] < best[2]["max_error"]:
                best = (u, v, metrics)

    assert best is not None
    u, v, metrics = best
    un, vn, rows, condition = normalize_gauge(u, v)
    print({"gauge_rows": rows.tolist(), "gauge_condition": condition,
           "normalized_max_factor": float(max(np.max(np.abs(un)), np.max(np.abs(vn))))})
    print({"blocks": block_residuals(un, vn)})
    print({"jacobian": jacobian_diagnostics(un, vn, rows)})
    for row in rational_diagnostics(un, vn):
        print({"rational_grid": row})

    if args.save:
        np.savez(args.save, u=u, v=v, un=un, vn=vn, gauge_rows=rows,
                 metrics=np.array([metrics["max_error"], metrics["max_factor"], condition]))


if __name__ == "__main__":
    main()
