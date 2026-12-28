# A 23-point maximal no-three-in-line set on the 27 × 27 grid

Let G be the integer grid {0, …, 26}². Let a(27) denote the least size of an inclusion-maximal subset of G with no three collinear points, allowing all slopes. We prove **a(27) ≤ 23**.

Take the following set S in (x,y) coordinates.

```text
(0,0) (0,5) (2,10) (5,0) (5,10) 
(6,6) (9,15) (10,5) (11,14) (11,15) 
(12,16) (12,18) (13,14) (13,16) (14,11) 
(14,13) (15,9) (15,11) (16,12) (16,13) 
(18,12) (18,19) (19,18)
```

All 23 points are distinct and in G. For points A, B, Q use the integer determinant

    Δ(A,B,Q) = (Bx−Ax)(Qy−Ay) − (By−Ay)(Qx−Ax).

Evaluating Δ on the 1771 unordered triples in S gives no zero. For each of the 706 points Q in G outside S, witnesses.csv supplies distinct A,B in S with Δ(A,B,Q) = 0. Thus S is in general position and every proper superset in G contains a collinear triple. This proves the upper bound.

The accompanying verify.py performs both finite checks and writes the witness table. In Grid27.lean, the theorem Grid27.upperBound proves existence directly using Lean 4.12.0 and its standard library. Neither check requires the discovery algorithm.

This improves the upper bound 24 listed in [Aichholzer, Eppstein and Hainzl, Table 2](https://arxiv.org/pdf/2203.13170#page=8). Whether 22 or fewer points suffice is unresolved by this construction.

Generative AI assisted with the search, implementation, verification and exposition. This work has not been peer reviewed.
