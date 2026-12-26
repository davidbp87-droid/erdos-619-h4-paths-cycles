#!/usr/bin/env python3
"""Exact h_4(P_n), h_4(C_n) via ILP (SciPy/HiGHS). Solver-trusted optimality.
Usage: compute.py P 5 14 out.json   |   compute.py C 5 24 out.json
h_4(G): min edges added, final graph triangle-free, diameter <= 4."""
import json, sys, itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

def solve(kind, n, tlim=180):
    base = [(i, i+1) for i in range(n-1)] + ([(0, n-1)] if kind == 'C' else [])
    baseset = {tuple(sorted(e)) for e in base}
    cand = [e for e in itertools.combinations(range(n), 2) if e not in baseset]
    # variables: x_e (cand), y[s,v,t] t=0..4, z[s,e,t] t=0..3 (use added edge e at step t->t+1)
    nx = len(cand)
    def yi(s, v, t): return nx + (s*n + v)*5 + t
    ny = n*n*5
    def zi(s, ei, t): return nx + ny + (s*nx + ei)*4 + t
    N = nx + ny + n*nx*4
    c = np.zeros(N); c[:nx] = 1.0
    rows, lo, hi = [], [], []
    def add(coefs, l, u):
        r = lil_matrix((1, N))
        for j, v in coefs.items(): r[0, j] = v
        rows.append(r); lo.append(l); hi.append(u)
    # triangle-free final graph: each triple at most 2 final edges
    for a, b, d in itertools.combinations(range(n), 3):
        co, const = {}, 0
        for e in [(a, b), (a, d), (b, d)]:
            if e in baseset: const += 1
            else: co[cand.index(e)] = 1.0
        if co: add(co, -np.inf, 2 - const)
    adj = {i: set() for i in range(n)}
    for u, v in base: adj[u].add(v); adj[v].add(u)
    for s in range(n):
        for v in range(n):
            add({yi(s, v, 0): 1.0}, 1.0 if v == s else 0.0, 1.0 if v == s else 0.0)
            add({yi(s, v, 4): 1.0}, 1.0, 1.0)
            for t in range(4):
                add({yi(s, v, t+1): 1.0, yi(s, v, t): -1.0}, 0.0, np.inf)
        for t in range(4):
            for v in range(n):
                # y[s,v,t+1] <= y[s,v,t] + sum base-nbr y + sum z over cand edges incident v
                co = {yi(s, v, t+1): 1.0, yi(s, v, t): -1.0}
                for u in adj[v]: co[yi(s, u, t)] = co.get(yi(s, u, t), 0) - 1.0
                for ei, (a, b) in enumerate(cand):
                    if a == v or b == v: co[zi(s, ei, t)] = -1.0
                add(co, -np.inf, 0.0)
            for ei, (a, b) in enumerate(cand):
                add({zi(s, ei, t): 1.0, ei: -1.0}, -np.inf, 0.0)          # z<=x
                add({zi(s, ei, t): 1.0, yi(s, a, t): -1.0, yi(s, b, t): -1.0}, -np.inf, 0.0)
    from scipy.sparse import vstack
    A = vstack(rows).tocsr()
    res = milp(c, integrality=np.ones(N), bounds=Bounds(0, 1),
               constraints=LinearConstraint(A, np.array(lo), np.array(hi)),
               options={'time_limit': tlim, 'mip_rel_gap': 0.0})
    if not res.success:
        return {'kind': kind, 'n': n, 'status': str(res.message)}
    added = [list(cand[i]) for i in range(nx) if res.x[i] > 0.5]
    return {'kind': kind, 'n': n, 'h': len(added), 'added': added, 'status': 'optimal'}

if __name__ == '__main__':
    kind, a, b, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    data = {}
    try: data = json.load(open(out))
    except Exception: pass
    for n in range(a, b+1):
        r = solve(kind, n)
        data[f'{kind}{n}'] = r
        print(kind, n, r.get('h'), r['status'], flush=True)
        json.dump(data, open(out, 'w'), indent=1)
