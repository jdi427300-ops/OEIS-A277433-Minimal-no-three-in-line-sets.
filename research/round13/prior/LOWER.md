# An integer certificate for a(26) ≥ 12

Run `python lower.py` next to weights.json. Only the Python standard library is needed. The weights were found using linear programming. The certificate check is entirely in integers.

Suppose a saturated set S in general position has k points. Zero or one point cannot saturate the grid. For k ≥ 2, let F be the lines through pairs of S. Each point of S lies on exactly k−1 distinct lines in F. Each other cell lies on at least one. For nonnegative cell weights w, total weight T, and line weights W obtained by summing over the grid points on the line, double counting gives

    sum_F W(L) = T + (k−2) sum_S w(p) + E,

where E is the sum over unselected points of their weights times their excess multiplicities above one.

In any direction there are at most floor(k/2) secants by disjointness of the pairs. For k=11, at most ten lines of F are horizontal or vertical, and at most ten have slope ±1. If exactly ten are horizontal or vertical, there are five of each. On each such line at least three of its five intersections with the perpendicular family are unselected. In this case let f(L) be the sum of the three smallest weights anywhere on each horizontal or vertical line. Set f=0 elsewhere and in all other cases. Each unselected intersection contributes to at most two such line sums and contributes its weight at least once to E, so sum_F f(L) ≤ 2E.

Assign a discount d(L) of A for horizontal and vertical lines, D for slope ±1 and zero otherwise. For every grid point p on a grid line L assign an integer price c(p,L) so that for any two distinct grid points p,q on L,

    c(p,L) + c(q,L) ≥ 2W(L) − 2d(L) − f(L).

This is checked using the two smallest prices on each of the 104,374 lines. At each point take the sum of the k−1 highest incident prices minus 2(k−2)w(p), and let B be the maximum across the board. Sum the price inequalities at the selected endpoints of each secant. By the identity above and the bound on f,

    2T ≤ kB + 2 sum_F d(L) ≤ kB + 2(mA + 10D).

For k=2 through 10 both discounts vanish. For k=11 take m=9 if there are at most nine axis-parallel secants, and m=10 otherwise. The rightmost bound is strictly less than 2T in each case, a contradiction.

| Case | Upper bound on right side | 2T |
|---|---:|---:|
| k=2 through 10 | 1,320 | 1,352 |
| k=11 and m=9 | 19,967,508 | 19,999,984 |
| k=11 and m=10 | 198,202,857 | 200,000,040 |

The first 91 entries of each weight vector are cell weights indexed by sorted distances i ≤ j to the closest vertical and horizontal edges, using j(j+1)/2+i. Entries at zero-based indices 91,92 when present are A,D. In the first two cases prices equal W−d. In the last case prices start at a per-point threshold plus a sparse adjustment keyed by point and direction as in lower.py. Any deficiency of the two smallest prices is removed by raising all prices on that line by half that deficit rounded up. All inequalities are then checked again. Symmetry compresses the input data only. The verification evaluates every point and imposes no symmetry on S.
