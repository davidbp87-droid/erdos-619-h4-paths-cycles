# Adversarial checks — #619
- Optimality: exhaustive subsets of <h candidate edges for EVERY row
  (largest: C(136,3)-scale for C18/P17), feasible = triangle-free +
  diameter ≤4 by bitmask BFS. No smaller witness exists; witnesses check
  by a second, independent BFS/triangle implementation in verify.py.
- Solver failure caught: ILP pilot returned h4(P14)=4; brute force found
  a 3-edge witness (0,5),(2,9),(5,13). Final table uses brute-force
  values throughout; ILP is only a witness-finding heuristic here.
  (Pilot reachability encoding evidently over-constrained; not relied on.)
- Randomised witness search for larger rows was always paired with
  exhaustive <h subset check before recording a value; rows where that
  check was infeasible in time (e.g. C19) were dropped, not claimed.
- Negative controls: triangle-creating chord rejected; P6 with no added
  edge rejected (diameter 5); witness minus one edge rejected.
- Definition risk: diameter "at most 4" (EGR98 convention) vs website
  wording "diameter r"; triangle-free preservation required. Declared.
- Not proved: h4 beyond stated ranges; anything about the general problem
  (already resolved negatively in 2026, declared).
