# The 14 × 14 minimum and three lower bounds

[中文证明](README.md) · [Project index](../../README.md) · [Search roots](roots.csv) · [Verification code](verify.py)

A set of grid points is in general position if no three lie on one line. It is saturated if every vacant point lies on a line through two selected points. Write a(n) for the smallest size of such a set in the n × n grid. Coordinates start at zero. We allow every slope.

| Grid | Result | Last size excluded by weights | Additional exhaustive searches |
|---|---|---:|---|
| 14 × 14 | **a(14) = 12** | 8 | 9, 10, 11 |
| 17 × 17 | **11 ≤ a(17) ≤ 15** | 9 | 10 |
| 23 × 23 | **12 ≤ a(23) ≤ 20** | 11 | None |
| 27 × 27 | **13 ≤ a(27) ≤ 23** | 12 | None |

## Why 12 counters suffice on the 14 × 14 grid

Take these six points and their reflections across x = 6.5.

    (4,1) (4,4) (5,7) (5,9) (6,6) (6,8)

All 220 determinants of triples are nonzero. Six rows and six columns contain two counters apiece, covering 120 vacancies. Reflection reduces the remaining 64 to the [32 cases in this table](14/construction.md). The [complete list](14/witnesses.csv) supplies one pair per vacancy and counts the pairs covering it. The [other constructions](../../README.md) use the same determinant test.

## Why smaller sets fail

For nonnegative weights w on the board let T denote their sum and W(L) the weight on line L. Each selected point belongs to j−1 secants of a saturated j-point set S. Every vacancy belongs to at least one. Consequently

    2T ≤ 2 sum_{unordered pairs p,q in S} W(pq) − 2(j−2) sum_{p in S} w(p).

Sets of size zero or one can be extended. For sizes from 2 to the penultimate weight test, the files named `bound.json` assign point potentials and direction prices. For each ordered pair use W(pq) + u(p) − u(q) − c(direction). Potentials cancel. For each undirected slope, at most floor(j/2) pairs have that slope. Adding twice this many times the sum of prices over all slopes compensates for every price. At each point take the maximum score on each line, sum the largest j−1 such scores and subtract 2(j−2)w(p). The sum of the j largest point scores plus compensation is strictly below 2T.

For the last size k in the weights column, fix two selected boundary points if possible. No other selected point lies on their line. Otherwise fix a selected point nearest the edge, at depth d. All other points have depth at least max(1,d). Capacity excludes 2(n−2d) < k. Rotations and reflections reduce these cases to 209, 314, 578 and 801 representatives in table order.

Let R denote the fixed points, U the remaining candidates and m = k−|R|. For each p in U add twice the sum of weights of lines from p to R, subtract 2(k−2)w(p), then add the largest m−1 line weights through p avoiding R and meeting U in at least two points, padding with zeros. Each secant between free points contributes once at each end. Sum the largest m scores, add twice the weight of the fixed pair's line if present, and deduct 2(k−2) times the weight of R. The result bounds the right side above. For every row it is strictly less than 2T. The minimum gaps are 358403, 236492, 1534566 and 11721421.

## Exhaustive search

Choose a longest secant of length L, breaking ties by the smallest symmetric image of its endpoint pair. There is no assumption that the set itself is symmetric. Discard a root if k + C(k,2)(L−2) < n². Keep later pairs in the same orbit or a later one.

With h sites still uncovered and t points to place, let g(q) count sites newly covered by joining q to the existing points, including q itself. The sum of the t gains plus C(t,2)(L−2) must reach h. Branch on the largest gain among future points, breaking ties by point number. The programs tighten the contribution from future pairs using the uncovered lengths of distinct long lines. The [Chinese derivation](README.md) gives the gain thresholds and the additional pruning tests.

| Board | Size excluded | Root groups | Recursive calls |
|---|---:|---:|---:|
| 14 | 9 | 561 | 147,623,103 |
| 14 | 10 | 741 | 3,924,099,715 |
| 14 | 11 | 780 | 84,199,387,016 |
| 17 | 10 | 1,206 | 3,186,253,737 |

For size 11, [Fast14](Fast14.java) covers roots 0 and 1 and [Close14](Close14.java) covers 2 through 779. The restricted axis experiments are supplementary. They do not count towards the 780 groups. A [separate local search](27/local/) rules out changing at most five points of one 22-point trial on the 27 × 27 board. The general 22-point question remains open here.

## Reproduction

From this directory use Python 3.10+ and JDK 21.

```sh
python -B verify.py
python -B planted.py
python -B second.py
python -B replay.py --threads 4
```

The first command checks all constructions, integer certificates and log coverage. The second checks recovery of known solutions on restricted candidate pools. The third uses NumPy for a second implementation of the anchor checks. Only the last command repeats the searches, which can take many hours. To replay one batch, run e.g. `python -B replay.py pilot11 --threads 2`. The [checksum list](SHA256SUMS) covers the original 59 evidence files.

Lin Chen · AI assisted the research, programming, verification and exposition. This computer-assisted result has not been peer reviewed. The 11-point exclusion has not been independently enumerated a second time or formalized in Lean. No priority claim is made.
