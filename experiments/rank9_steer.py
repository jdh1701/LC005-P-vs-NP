#!/usr/bin/env python3
"""Steer the four-dimensional rank-nine solution family toward rational data."""

from __future__ import annotations

import argparse
from fractions import Fraction

import numpy as np
from scipy.linalg import qr
from scipy.optimize import least_squares
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import svds

from rank9_exactify import constraints, normalize_gauge


def load_normalized(path: str):
    saved = np.load(path)
    x = saved["x"]
    u = x[: 64 * 9].reshape(64, 9)
    v = x[64 * 9 :].reshape(9, 64)
    un, vn, rows, condition = normalize_gauge(u, v)
    # Make the gauge exact and delete numerically irrelevant free-entry dust.
    un[np.abs(un) < 1e-2] = 0.0
    vn[np.abs(vn) < 1e-2] = 0.0
    un[rows, :] = np.eye(9)
    return un, vn, rows, condition


def layout(gauge_rows):
    fixed = set(int(i) for i in gauge_rows)
    free_rows = [i for i in range(64) if i not in fixed]
    u_slots = [(i, k) for i in free_rows for k in range(9)]
    v_slots = [(k, j) for j in range(64) for k in range(9)]
    return u_slots, v_slots


def pack(u, v, gauge_rows):
    us, vs = layout(gauge_rows)
    return np.array([u[i, k] for i, k in us] + [v[k, j] for k, j in vs])


def unpack(z, gauge_rows):
    us, vs = layout(gauge_rows)
    u = np.zeros((64, 9))
    u[gauge_rows, :] = np.eye(9)
    v = np.zeros((9, 64))
    n = len(us)
    for value, (i, k) in zip(z[:n], us):
        u[i, k] = value
    for value, (k, j) in zip(z[n:], vs):
        v[k, j] = value
    return u, v


def equations():
    _coords, mask, target = constraints()
    ii, jj = np.nonzero(mask)
    return ii, jj, target[ii, jj]


def residual(z, gauge_rows):
    u, v = unpack(z, gauge_rows)
    ii, jj, target = equations()
    return np.einsum("ij,ji->i", u[ii, :], v[:, jj]) - target


def jacobian(z, gauge_rows):
    u, v = unpack(z, gauge_rows)
    us, _vs = layout(gauge_rows)
    u_index = {slot: q for q, slot in enumerate(us)}
    vbase = len(us)
    ii, jj, _target = equations()
    rr, cc, data = [], [], []
    for eq, (i, j) in enumerate(zip(ii, jj)):
        for k in range(9):
            q = u_index.get((int(i), k))
            if q is not None:
                rr.append(eq); cc.append(q); data.append(v[k, j])
            rr.append(eq); cc.append(vbase + 9 * int(j) + k); data.append(u[i, k])
    return coo_matrix((data, (rr, cc)), shape=(len(ii), len(z))).tocsr()


def slot_name(index, gauge_rows):
    us, vs = layout(gauge_rows)
    if index < len(us):
        i, k = us[index]
        return f"U[{i},{k}]"
    k, j = vs[index - len(us)]
    return f"V[{k},{j}]"


def exact_rational_check(u, v, max_denominator):
    ur = [[Fraction(float(x)).limit_denominator(max_denominator) for x in row] for row in u]
    vr = [[Fraction(float(v[k, j])).limit_denominator(max_denominator) for j in range(64)] for k in range(9)]
    max_round = max(
        max(abs(float(ur[i][k]) - u[i, k]) for i in range(64) for k in range(9)),
        max(abs(float(vr[k][j]) - v[k, j]) for k in range(9) for j in range(64)),
    )
    ii, jj, target = equations()
    failures = []
    for i, j, b in zip(ii, jj, target):
        value = sum(ur[int(i)][k] * vr[k][int(j)] for k in range(9))
        if value != int(b):
            failures.append((int(i), int(j), str(value), int(b)))
            if len(failures) == 5:
                break
    return max_round, failures, ur, vr


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--load", required=True)
    parser.add_argument("--denominators", default="8,16,32,64,128,256")
    parser.add_argument("--save", default="")
    args = parser.parse_args()

    u0, v0, gauge_rows, condition = load_normalized(args.load)
    z0 = pack(u0, v0, gauge_rows)
    j0 = jacobian(z0, gauge_rows)
    _s, singular, vt = svds(j0, k=4, which="SM", tol=1e-11, maxiter=100000)
    order = np.argsort(singular)
    singular, vt = singular[order], vt[order, :]
    _q, _r, piv = qr(vt, pivoting=True, mode="economic")
    parameters = np.asarray(piv[:4], dtype=int)
    print({"gauge_condition": condition,
           "family_singular_values": singular.tolist(),
           "parameters": [(slot_name(int(q), gauge_rows), float(z0[q])) for q in parameters]})

    movable = np.array([q for q in range(len(z0)) if q not in set(parameters)], dtype=int)
    best = None
    for denominator in (int(x) for x in args.denominators.split(",")):
        fixed_values = np.array([
            float(Fraction(float(z0[q])).limit_denominator(denominator)) for q in parameters
        ])
        template = z0.copy()
        template[parameters] = fixed_values

        def fun(y):
            z = template.copy(); z[movable] = y
            return residual(z, gauge_rows)

        def jac(y):
            z = template.copy(); z[movable] = y
            return jacobian(z, gauge_rows)[:, movable]

        result = least_squares(fun, template[movable], jac=jac, method="trf",
                               ftol=1e-14, xtol=1e-14, gtol=1e-14,
                               max_nfev=300, verbose=0)
        z = template.copy(); z[movable] = result.x
        u, v = unpack(z, gauge_rows)
        u[np.abs(u) < 1e-11] = 0.0
        v[np.abs(v) < 1e-11] = 0.0
        err = residual(pack(u, v, gauge_rows), gauge_rows)
        metrics = {"parameter_denominator": denominator,
                   "fixed_values": fixed_values.tolist(),
                   "nfev": int(result.nfev),
                   "cost": float(0.5 * np.dot(err, err)),
                   "max_error": float(np.max(np.abs(err))),
                   "max_factor": float(max(np.max(np.abs(u)), np.max(np.abs(v))))}
        print({"steered": metrics})
        for exact_denominator in (16, 64, 256, 1024, 10000, 1000000):
            max_round, failures, _ur, _vr = exact_rational_check(u, v, exact_denominator)
            print({"rational_check": {"parameter_denominator": denominator,
                                      "exact_denominator": exact_denominator,
                                      "max_rounding": max_round,
                                      "failures": failures}})
            if not failures:
                print({"EXACT_RATIONAL_CERTIFICATE": exact_denominator})
                if args.save:
                    np.savez(args.save, u=u, v=v, gauge_rows=gauge_rows,
                             parameter_indices=parameters, parameter_values=fixed_values)
                return
        if best is None or metrics["max_error"] < best[0]:
            best = (metrics["max_error"], u, v, parameters, fixed_values)

    if args.save and best is not None:
        _, u, v, parameters, fixed_values = best
        np.savez(args.save, u=u, v=v, gauge_rows=gauge_rows,
                 parameter_indices=parameters, parameter_values=fixed_values)


if __name__ == "__main__":
    main()
