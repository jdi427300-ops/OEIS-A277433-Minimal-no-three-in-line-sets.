# The minimum size of a maximal no-three-in-line set on the 13 × 13 grid

A construction and an exhaustive search for arbitrary slopes

**Lin Chen**

Abstract

We prove that a smallest maximal set in general position on the 13 × 13 grid has 12 points. A table of 28 witnesses makes the construction easy to verify by hand. For the lower bound we classify a first pair of points and bound how many grid points each extension can cover. Exhaustive search excludes every set of at most 11 points. A second implementation reproduces the counts at every depth for all 1,366 search tasks.

## 1   The problem

Let G = {0, …, 12}². A subset of G is in general position if no three of its points are collinear. It is maximal if adding any other grid point creates a collinear triple. All slopes are allowed, including the vertical direction. A pair covers every grid point on its entire line, even beyond the segment joining the pair.

On the n × n grid write a(n) for the minimum cardinality of such a maximal set, as in OEIS A277433 [1]. Aichholzer, Eppstein and Hainzl [2] give exact values for 2 ≤ n ≤ 12 in Table 1 and the bound a(13) ≤ 12 in Table 2. The remaining question for this bound is whether a smaller set could suffice.

**Theorem 1 · a(13) = 12 · Computer-assisted proof**

    A(0, 0)    B(0, 4)    C(1, 1)    D(2, 5)
    E(2, 8)    F(4, 0)    G(5, 2)    H(5, 11)
    I(8, 2)    J(8, 11)    K(11, 5)    L(11, 8)

*Figure 1. The twelve points. Shading marks rows and columns containing two points each. The diagonal passes through A and C.*

## 2   Twelve points suffice

### 2.1   General position

Use the labels in Figure 1. Interchanging the coordinates fixes A and C and exchanges the pairs BF, DG, EI, HK and JL. Thus it suffices to check directions from the seven points below. In each row the targets run from A to L, omitting the source. V denotes a vertical line.

| From | Slopes to the other points in label order |
|---|---|
| A |      V      1    5/2      4      0    2/5   11/5    1/4   11/8   5/11   8/11 |
| B |      V     -3    1/2      2     -1   -2/5    7/5   -1/4    7/8   1/11   4/11 |
| C |      1     -3      4      7   -1/3    1/4    5/2    1/7   10/7    2/5   7/10 |
| D |    5/2    1/2      4      V   -5/2     -1      2   -1/2      1      0    1/3 |
| E |      4      2      7      V     -4     -2      1     -1    1/2   -1/3      0 |
| H |   11/5    7/5    5/2      2      1     11      V     -3      0     -1   -1/2 |
| J |   11/8    7/8   10/7      1    1/2   11/4      3      0      V     -2     -1 |

The eleven entries in each row are distinct. Hence no three points are collinear. As a separate check, the minimum absolute determinant among the 220 triples is 3, where for points p, q, r we use

> D(p, q, r) = (q_x − p_x)(r_y − p_y) − (q_y − p_y)(r_x − p_x).

### 2.2   A short certificate of maximality

Each row and column indexed by U = {0, 2, 5, 8, 11} contains two selected points. Removing those rows and columns leaves the grid T × T for T = {1, 3, 4, 6, 7, 9, 10, 12}. Line AC covers its diagonal. Reflection pairs the remaining 56 points, so we need only check the 28 with x < y.

| x / y | 1 | 3 | 4 | 6 | 7 | 9 | 10 | 12 |
|---|---|---|---|---|---|---|---|---|
| 1 | AC | BF | AE | BE | EH | EI | EG | EF |
| 3 |  | AC | DG | CH | DH | CD | BE | AE |
| 4 |  |  | AC | BD | DJ | DH | AD | BE |
| 6 |  |  |  | AC | BD | DJ | EJ | EH |
| 7 |  |  |  |  | AC | HK | DJ | JL |
| 9 |  |  |  |  |  | AC | FG | DJ |
| 10 |  |  |  |  |  |  | AC | EJ |
| 12 |  |  |  |  |  |  |  | AC |

*Table 1. Row x and column y give a pair whose line contains (x, y).*

For example, the entry for (4, 10) is AD. The line through A = (0, 0) and D = (2, 5) passes through (4, 10). Reflection gives AG for (10, 4). Substitution gives determinant zero for every one of the 28 entries. This proves maximality.

A cross-check counts the lines through each vacancy. For multiplicities 1 through 6 the respective counts are 87, 54, 13, 2, 0 and 1. They account for all 157 vacancies.

## 3   Covering the search space

### 3.1   A longest line determines the first pair

Consider a solution with at least two and at most k points. Let L be the largest number of grid points on a line through two selected points, including its endpoints. Each pair covers at most L − 2 additional points. Even allowing all overlaps to count more than once, the total must reach 169. Hence

> 169 ≤ k + k(k − 1)(L − 2) / 2.   (1)

For k = 10 and L ≤ 5 the right side is at most 145. For k = 11 and L ≤ 4 it is at most 121. We therefore need L ≥ 6 and L ≥ 5, respectively. Sets of zero or one point clearly admit another point.

Number (x, y) by 13x + y. Order unordered pairs by decreasing line length, then lexicographically by the two endpoint numbers in increasing order. The canonical rank of a pair is the earliest position of any of its eight images under the symmetries of the square.

Choose a pair of earliest canonical rank in a solution. Transform the entire solution to put this pair in its earliest orientation. No other pair can now have earlier canonical rank. We start one search at each such representative and forbid all earlier ranks throughout that search. Equal ranks remain allowed. This reduction works even for a solution with no symmetry.

| Length L | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|
| Roots | 98 | 84 | 87 | 16 | 20 | 25 | 30 | 36 | 336 |

*Table 2. First pairs by line length. The phase with k = 10 omits the 98 pairs of length 5.*

### 3.2   Uncovered points and eligible points

For a partial set P of size d ≥ 2, let H contain all grid points off every line through two points of P. The candidate list C contains only points of H that survive the rank and ordering tests. A point removed from C still needs to be covered if it belongs to H. Success means that H is empty.

For each q in C let F(q) consist of the points of H on lines through q and a member of P, including q itself. Its gain is g(q) = |F(q)|. Give priority to higher gains, breaking ties by smaller point number. Try each q in turn. Remove F(q) from H and discard from C all covered points, all points forming an earlier pair with q and all points having priority over q at this node.

Why is this complete? In a proposed completion, take the highest-priority remaining point q of that completion. Its other points survive all three tests by general position, canonical rank and the choice of q. They therefore remain available in the child, where gains are recomputed.

## 4   Bounds on new coverage

### 4.1   New points and new pairs

Write h = |H|, t = k − d and m = t(t − 1)/2. In the branch for q let s = g(q). Every point of a completion in this branch has gain at most s at the parent. Its lines to P already count the point itself. The combined contribution of these lines is at most ts.

Each pair of new points can add at most L − 2 further points, as its two endpoints have already been counted. There are at most m pairs. With B an upper bound on this extra contribution we obtain the necessary condition

> h ≤ ts + B,       B = m(L − 2).   (2)

This holds even if fewer than t points are used. With one slot left, a candidate must have gain h. The search detects an empty H or a candidate covering H before any further branching.

### 4.2   Accounting for long lines

A line containing at most seven points of H can contribute at most five beyond two new endpoints. Only lines of length at least eight can exceed this allowance. There are 48 such lines, comprising 26 rows and columns and 22 diagonals. For each compute e(ℓ) = max(0, |H ∩ ℓ| − 7).

Distinct new pairs determine distinct lines in any completion in general position. The total excess over five per pair is bounded both by the sum of all e(ℓ) and by m times the largest. Thus we may replace B in (2) by

> B = min{m(L − 2),  5m + min{Σ e(ℓ),  m max e(ℓ)}}.   (3)

When enabled, this refinement is used at d ≥ 4, t ≥ 3 and L ≥ 8. Elsewhere (2) suffices.

### 4.3   An additional test for exactly eleven points

Once sizes up to ten have been excluded, a completion at k = 11 must use all t slots. After choosing q there must be at least r = t − 1 further candidates in the surviving list R. For any r-element subset W of R, using gains from before q was placed, we have

> Σ[p∈W] g(p) ≤ r(s − 3) + Σ[p∈R] max(0, g(p) + 3 − s).   (4)

Bound each gain by s − 3 plus its positive excess above that level. Extending the sum of nonnegative excesses from W to R proves (4), even for s < 3. We discard the branch if the right side plus s + B falls short of h.

Section 3 gives every putative solution a root and a surviving branch at each step. Conditions (2)–(4) are necessary, so none can remove this branch. Each step adds one point. Thus every solution must be detected within the depth limit.

## 5   Results and reproducibility

### 5.1   Two exclusion searches

The first phase used (2) for all sizes up to ten. Of 732 tasks in the second phase, 452 used the basic bound, 101 also used (3), and 179 used all three tests. All tasks finished without a solution. By Sections 3 and 4 this gives a(13) ≥ 12. Together with Section 2 it proves Theorem 1.

| Size | Roots | Recursive calls | Matched | Solutions |
|---|---|---|---|---|
| ≤ 10 | 634 | 9,825,948,956 | 634 / 634 | 0 |
| 11 | 732 | 112,029,537,861 | 732 / 732 | 0 |

*Table 3. Both runs agree at every depth. Each recursive call counts as one node.*

The counts refer to one run and may include repeated configurations. Roots occur at depth two. The last point is tested at the preceding depth without a further recursive call.

### 5.2   Cross-checks and scope

The first implementation walks along each line by dividing the coordinate differences by their greatest common divisor. The second tests determinants at every grid point, constructs the symmetries separately and compares gains and identifiers directly. For some costly tasks it reuses the parent coverage. Since the child holes are a subset of the parent holes, it suffices to add the newest line and intersect with the child holes.

Both implementations use the same mathematical bounds. The first pair, line length and counts by depth agreed in every task. We also placed 125 known solutions of size twelve in three restricted candidate lists each. Each of nine combinations of program and mode found a solution on every test. These 3,375 positive tests help detect errors but cannot replace enumeration.

In the archive run python -B audit.py to check the construction and both sets of logs. Run python -B hand.py for Section 2. README.md gives full rerun commands for JDK 21.

Lean 4.12.0 checks the construction in Grid13.lean and the arithmetic of the pruning bounds under stated hypotheses in SearchBound.lean. The lower bound relies on the search code and its execution. The enumeration has no end-to-end formal proof.

## References

[1  OEIS Foundation Inc. A277433. Martin Gardner’s minimal no-3-in-a-line problem, all slopes version.](https://oeis.org/A277433)

[2  O. Aichholzer, D. Eppstein and E.-M. Hainzl. Geometric Dominating Sets. arXiv:2203.13170 (2022), p. 8, Tables 1 and 2. Journal version in Computational Geometry 108 (2023), 101913.](https://arxiv.org/pdf/2203.13170#page=8)

Research manuscript, not peer reviewed. Generative AI assisted with algorithm design, programming, verification and exposition. No priority claim is made.
