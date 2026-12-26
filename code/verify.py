#!/usr/bin/env python3
"""Verify witnesses in data/results.json independently of the ILP:
final graph triangle-free, diameter <=4, added edges new.
Optimality: brute force over all subsets of <h candidate edges for
every row (ILP used only to find witnesses/values initially).
Negative controls included."""
import itertools, json
from collections import deque

def base_edges(kind, n):
    e = [(i, i+1) for i in range(n-1)]
    if kind == 'C':
        e.append((0, n-1))
    return [tuple(sorted(x)) for x in e]

def check(kind, n, added):
    edges = set(base_edges(kind, n))
    for e in added:
        e = tuple(sorted(e))
        assert e not in edges and e[0] != e[1], ('bad added', e)
        edges.add(e)
    adj = {i: set() for i in range(n)}
    for u, v in edges:
        adj[u].add(v); adj[v].add(u)
    for a, b, c in itertools.combinations(range(n), 3):
        assert not (b in adj[a] and c in adj[a] and c in adj[b]), 'triangle'
    for s in range(n):
        dist = {s: 0}; q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1; q.append(v)
        assert len(dist) == n and max(dist.values()) <= 4, ('diameter', s)
    return True

def feasible(kind, n, added):
    # fast bitmask version, independent of check() above
    adj = [0]*n
    for u, v in base_edges(kind, n) + [tuple(sorted(e)) for e in added]:
        if u == v or (adj[u] >> v) & 1:
            return False
        adj[u] |= 1 << v; adj[v] |= 1 << u
    for u in range(n):
        m = adj[u]
        while m:
            lsb = m & -m; v = lsb.bit_length() - 1; m ^= lsb
            if adj[v] & adj[u]:
                return False
    full = (1 << n) - 1
    for s in range(n):
        seen = frontier = 1 << s
        for _ in range(4):
            nxt = 0; m = frontier
            while m:
                lsb = m & -m; v = lsb.bit_length() - 1; m ^= lsb
                nxt |= adj[v]
            frontier = nxt & ~seen; seen |= frontier
        if seen != full:
            return False
    return True

def main():
    data = json.load(open('data/results.json'))
    rows = [r for r in data.values() if r.get('status') == 'optimal']
    assert rows
    for r in sorted(rows, key=lambda r: (r['kind'], r['n'])):
        assert len(r['added']) == r['h']
        check(r['kind'], r['n'], r['added'])
        print(r['kind'], r['n'], 'h =', r['h'], 'witness OK')
    # brute-force optimality for every row: no feasible subset of <h edges
    for r in rows:
        kind, n, h = r['kind'], r['n'], r['h']
        if h == 0:
            continue
        cand = [e for e in itertools.combinations(range(n), 2)
                if e not in set(base_edges(kind, n))]
        for k in range(h):
            for sub in itertools.combinations(cand, k):
                assert not feasible(kind, n, [list(e) for e in sub]), \
                    ('smaller witness', kind, n, sub)
        print(kind, n, 'brute-force: no witness with <', h, 'edges')
    # negative controls
    assert not feasible('P', 9, [[0, 2]])          # creates a triangle
    assert not feasible('P', 6, [])                # diameter 5
    r = next(r for r in rows if r['h'] >= 2)
    assert not feasible(r['kind'], r['n'], r['added'][:-1])  # h-1 edges insufficient
    print('negative controls PASS')
    print('PASS')

if __name__ == '__main__':
    main()
