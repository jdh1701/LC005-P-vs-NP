#!/usr/bin/env python3
"""Search the sparse rank-nine support component for an exact rational point."""

from __future__ import annotations

import argparse
from fractions import Fraction

import numpy as np
from scipy.linalg import qr
from scipy.optimize import least_squares
from scipy.sparse import coo_matrix

from rank9_exactify import constraints, normalize_gauge


def initial(path: str):
    p = np.load(path)
    x = p["x"]
    u = x[:576].reshape(64, 9)
    v = x[576:].reshape(9, 64)
    u, v, gauge, condition = normalize_gauge(u, v)
    u[np.abs(u) < 1e-2] = 0.0
    v[np.abs(v) < 1e-2] = 0.0
    u[gauge, :] = np.eye(9)
    gauge_set = set(int(i) for i in gauge)
    uslots = [(i, k) for i in range(64) for k in range(9)
              if i not in gauge_set and u[i, k] != 0]
    vslots = [(k, j) for j in range(64) for k in range(9) if v[k, j] != 0]
    return u, v, gauge, condition, uslots, vslots


def pack(u, v, uslots, vslots):
    return np.array([u[i, k] for i, k in uslots] + [v[k, j] for k, j in vslots])


def unpack(z, gauge, uslots, vslots):
    u = np.zeros((64, 9)); v = np.zeros((9, 64))
    u[gauge, :] = np.eye(9)
    n = len(uslots)
    for value, (i, k) in zip(z[:n], uslots): u[i, k] = value
    for value, (k, j) in zip(z[n:], vslots): v[k, j] = value
    return u, v


def equations():
    _coords, mask, target = constraints()
    ii, jj = np.nonzero(mask)
    return ii, jj, target[ii, jj]


def residual(z, gauge, uslots, vslots):
    u, v = unpack(z, gauge, uslots, vslots)
    ii, jj, b = equations()
    return np.einsum("ij,ji->i", u[ii, :], v[:, jj]) - b


def jacobian(z, gauge, uslots, vslots):
    u, v = unpack(z, gauge, uslots, vslots)
    ui = {slot: q for q, slot in enumerate(uslots)}
    vi = {slot: len(uslots) + q for q, slot in enumerate(vslots)}
    ii, jj, _b = equations()
    rr, cc, data = [], [], []
    for eq, (i, j) in enumerate(zip(ii, jj)):
        for k in range(9):
            q = ui.get((int(i), k))
            if q is not None:
                rr.append(eq); cc.append(q); data.append(v[k, j])
            q = vi.get((k, int(j)))
            if q is not None:
                rr.append(eq); cc.append(q); data.append(u[i, k])
    return coo_matrix((data, (rr, cc)), shape=(len(ii), len(z))).tocsr()


def name(q, uslots, vslots):
    if q < len(uslots):
        i, k = uslots[q]; return f"U[{i},{k}]"
    k, j = vslots[q-len(uslots)]; return f"V[{k},{j}]"


def exact_check(u, v, max_denominator):
    ur = [[Fraction(float(x)).limit_denominator(max_denominator) for x in row] for row in u]
    vr = [[Fraction(float(v[k, j])).limit_denominator(max_denominator) for j in range(64)] for k in range(9)]
    rounding = max(
        max(abs(float(ur[i][k])-u[i,k]) for i in range(64) for k in range(9)),
        max(abs(float(vr[k][j])-v[k,j]) for k in range(9) for j in range(64)))
    ii, jj, b = equations(); failures=[]
    for i,j,t in zip(ii,jj,b):
        value=sum(ur[int(i)][k]*vr[k][int(j)] for k in range(9))
        if value != int(t):
            failures.append((int(i),int(j),str(value),int(t)))
            if len(failures)==5: break
    return rounding, failures, ur, vr


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--load",required=True)
    ap.add_argument("--parameter-denominators",default="4,8,16,32,64")
    ap.add_argument("--save",default="")
    args=ap.parse_args()

    u0,v0,gauge,condition,uslots,vslots=initial(args.load)
    z0=pack(u0,v0,uslots,vslots)
    j0=jacobian(z0,gauge,uslots,vslots).toarray()
    _left,s,vt=np.linalg.svd(j0,full_matrices=False)
    rank=int(np.sum(s>1e-8)); nullity=len(z0)-rank
    nullspace=vt[rank:,:]
    _q,_r,piv=qr(nullspace,pivoting=True,mode="economic")
    parameters=np.asarray(piv[:nullity],dtype=int)
    movable=np.array([q for q in range(len(z0)) if q not in set(parameters)],dtype=int)
    print({"support_variables":len(z0),"equations":j0.shape[0],"rank":rank,
           "nullity":nullity,"smallest_nonzero_singular":float(s[rank-1]),
           "gauge_condition":condition})
    print({"parameters":[(name(int(q),uslots,vslots),float(z0[q])) for q in parameters]})

    for denominator in (int(x) for x in args.parameter_denominators.split(",")):
        fixed=np.array([float(Fraction(float(z0[q])).limit_denominator(denominator)) for q in parameters])
        template=z0.copy();template[parameters]=fixed
        def fun(y):
            z=template.copy();z[movable]=y
            return residual(z,gauge,uslots,vslots)
        def jac(y):
            z=template.copy();z[movable]=y
            return jacobian(z,gauge,uslots,vslots)[:,movable]
        result=least_squares(fun,template[movable],jac=jac,method="trf",
                             ftol=1e-14,xtol=1e-14,gtol=1e-14,max_nfev=1000)
        z=template.copy();z[movable]=result.x
        u,v=unpack(z,gauge,uslots,vslots)
        err=residual(z,gauge,uslots,vslots)
        print({"steered":{"parameter_denominator":denominator,"nfev":int(result.nfev),
              "cost":float(.5*np.dot(err,err)),"max_error":float(np.max(np.abs(err))),
              "max_factor":float(max(np.max(np.abs(u)),np.max(np.abs(v))))}})
        for exact_denominator in (16,64,256,1024,10000,1000000,100000000):
            rounding,failures,ur,vr=exact_check(u,v,exact_denominator)
            print({"rational_check":{"parameter_denominator":denominator,
                  "exact_denominator":exact_denominator,"max_rounding":rounding,
                  "failures":failures}})
            if not failures:
                print({"EXACT_RATIONAL_CERTIFICATE":{"denominator":exact_denominator}})
                if args.save:
                    np.savez(args.save,u=np.array([[float(x) for x in row] for row in ur]),
                             v=np.array([[float(x) for x in row] for row in vr]),gauge_rows=gauge,
                             parameter_indices=parameters,parameter_values=fixed)
                return


if __name__=="__main__":main()
