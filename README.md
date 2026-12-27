# Erdős problem #619 — h₄ of paths and cycles

Finite partial result. Not a complete solution; nothing prize-eligible.
This problem is **not untouched in substance**: Erdős–Gyárfás–Ruszinkó (1998)
proved h₃(G) ≤ n−1 and h₅(G) ≤ (n−1)/2 (appropriate conditions); the
h₄ question (exists c>0 with h₄(G) < (1−c)n for all connected triangle-free
G?) was resolved negatively in 2026 by a construction credited to Claude
Fable 5 prompted by Nikolas Kuhn, giving h₄(G) ≥ n − O(n^{8/9}(log n)^{2/9})
for infinitely many n; a Palomar record dated 19 December 2026 formalised
diameter-3 completion / h₃ ≤ n. All declared, none claimed here.

For triangle-free G, h₄(G) = minimum edges added so the final graph is
triangle-free with diameter at most 4.

## Result (exact, witnesses in `data/results.json`)
- Paths, n=5…17: h₄(Pₙ) = 0,1,1,1,1,2,2,2,3,3,3,4,4
- Cycles, n=5…18: h₄(Cₙ) = 0,0,0,0,0,2,2,2,2,2,3,3,4,4

Note the jump h₄(C₉)=0 to h₄(C₁₀)=2: one chord never suffices for C₁₀.

## Method
Witnesses found by ILP (SciPy/HiGHS, `code/compute.py`, `nice -n 10`) and
randomised search; **optimality is not solver-trusted**: `code/verify.py`
(stdlib Python) checks every witness (triangle-free, diameter ≤4) and
brute-forces every subset of <h candidate edges for every row, confirming
none is feasible. Adversarial brute force in fact corrected an ILP pilot
value (P₁₄: pilot said 4, true value 3, witness (0,5),(2,9),(5,13)) —
see `ADVERSARIAL.md`. Negative controls included.

## Novelty check (2026-12-26)
OEIS searched by description and by values, including b-files/Links of
returned sequences: no matching sequence located. Zenodo/DataCite and
Erdős Problem a Day December 2026 searched by problem number/topic: no
record with these path/cycle values located (2026 negative resolution and
Palomar h₃ formalisation declared above). Negative searches are not a
priority proof.

Reproduce: `python3 code/verify.py` (brute force, ~20 s).

## Reviewer note (2026-12-27)
Erdős Problem a Day review (submission xnnrih) VERIFIED all 27 values by an
independent exhaustive search. Per that review, the values are not claimed
new here: the literature on diameter augmentation of paths and cycles
should be searched before any novelty claim. The stale "not yet published"
note and the `.pyc` line in SHA256SUMS have been removed.
