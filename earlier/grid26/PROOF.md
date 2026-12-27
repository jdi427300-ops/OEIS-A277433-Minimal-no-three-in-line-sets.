# A 23-point maximal no-three-in-line set on the 26 × 26 grid

**Claim.** In the notation of [OEIS A277433](https://oeis.org/A277433), **a(26) ≤ 23**. All lines are allowed. This is an upper bound, with no claim of optimality or priority.

The grid is {0,…,25}². We first give a 20-point set C. In coordinates X = 2x − 21 and Y = 2y − 21, take all signed permutations of

    (1,9), (5,7), (3,3).

The three orbits have sizes 8, 8 and 4. The center in the original grid is (10.5,10.5), displaced by (−2,−2) from the board center. Only C needs to be symmetric.

## 1. No three core points are collinear

Each row below specifies a line aX + bY = c through the two indicated points in transformed coordinates. The incidences can be checked by substitution. Apply all signed permutations of the coordinates to each line. All resulting lines still pass through two points of C.

| ID | a | b | c | P | Q |
|---:|---:|---:|---:|---|---|
| 1 | 0 | 1 | 1 | (-9, 1) | (9, 1) |
| 2 | 0 | 1 | 3 | (-3, 3) | (3, 3) |
| 3 | 0 | 1 | 5 | (-7, 5) | (7, 5) |
| 4 | 0 | 1 | 7 | (-5, 7) | (5, 7) |
| 5 | 0 | 1 | 9 | (-1, 9) | (1, 9) |
| 6 | 1 | 1 | 0 | (-3, 3) | (3, -3) |
| 7 | 1 | 1 | 2 | (-5, 7) | (7, -5) |
| 8 | 1 | 1 | 8 | (-1, 9) | (9, -1) |
| 9 | 1 | 1 | 10 | (1, 9) | (9, 1) |
| 10 | 1 | 1 | 12 | (5, 7) | (7, 5) |
| 11 | 1 | 2 | 3 | (-7, 5) | (-3, 3) |
| 12 | 1 | 2 | 9 | (-5, 7) | (3, 3) |
| 13 | 1 | 2 | 17 | (-1, 9) | (7, 5) |
| 14 | 1 | 2 | 19 | (1, 9) | (5, 7) |
| 15 | 1 | 3 | 6 | (-3, 3) | (9, -1) |
| 16 | 1 | 3 | 12 | (3, 3) | (9, 1) |
| 17 | 1 | 3 | 26 | (-1, 9) | (5, 7) |
| 18 | 1 | 4 | 13 | (-7, 5) | (9, 1) |
| 19 | 1 | 5 | 18 | (-7, 5) | (3, 3) |
| 20 | 1 | 6 | 15 | (-3, 3) | (9, 1) |
| 21 | 1 | 6 | 37 | (-5, 7) | (7, 5) |
| 22 | 1 | 9 | 0 | (-9, 1) | (9, -1) |
| 23 | 2 | 3 | 15 | (3, 3) | (9, -1) |
| 24 | 2 | 3 | 29 | (1, 9) | (7, 5) |
| 25 | 3 | 7 | 34 | (-5, 7) | (9, 1) |
| 26 | 3 | 8 | 19 | (-7, 5) | (9, -1) |
| 27 | 4 | 5 | 3 | (-3, 3) | (7, -5) |
| 28 | 4 | 5 | 41 | (-1, 9) | (9, 1) |
| 29 | 4 | 7 | 29 | (-5, 7) | (9, -1) |
| 30 | 5 | 7 | 0 | (-7, 5) | (7, -5) |

The families are disjoint because the coefficients are primitive, sorted and nonnegative, and c is nonnegative. Rows 1–5 each give 4 lines, row 6 gives 2, rows 7–10 each give 4. Among rows 11–30, rows 22 and 30 give 4 each, the other 18 give 8 each. Thus there are

    5·4 + 2 + 4·4 + 2·4 + 18·8 = 190 = 20·19 / 2

distinct lines through pairs of C. This accounts for every pair exactly once. A collinear triple would force different pairs to give the same line, so none exists.

## 2. Ten cells remain

Sort |X| and |Y| as u ≤ v. Each is odd and between 1 and 29. Family (a,b,c) covers that point if and only if c equals one of

    au + bv,  |au − bv|,  av + bu,  |av − bu|.

For u ≤ 9 use rows 1–5. The table below gives a witnessing row number for each remaining pair. A dash means none of the 30 rows applies. For example, (11,15) is covered by row 14 because |11 − 2·15| = 19. The symmetry is used to test line membership, not to assume the board is symmetric about C.

| u / v | 11 | 13 | 15 | 17 | 19 | 21 | 23 | 25 | 27 | 29 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 11 | 6 | 7 | 14 | 24 | 8 | 9 | 10 | 11 | 15 | 21 |
| 13 |   | 6 | 7 | 12 | 25 | 8 | 9 | 10 | 16 | 11 |
| 15 |   |   | 6 | 7 | 17 | 12 | 8 | 9 | 10 | 28 |
| 17 |   |   |   | 6 | 7 | 24 | - | 8 | 9 | 10 |
| 19 |   |   |   |   | 6 | 7 | 27 | - | 8 | 9 |
| 21 |   |   |   |   |   | 6 | 7 | 13 | 27 | 8 |
| 23 |   |   |   |   |   |   | 6 | 7 | 14 | 13 |
| 25 |   |   |   |   |   |   |   | 6 | 7 | - |
| 27 |   |   |   |   |   |   |   |   | 6 | 7 |
| 29 |   |   |   |   |   |   |   |   |   | 6 |

The three exceptional pairs are (17,23), (19,25) and (25,29). Undoing the signs and permutation **and restricting X and Y to [−21,29]** gives exactly the ten uncovered cells below in original coordinates.

    (1,23)   (2,22)   (19,22)  (20,23)  (22,2)
    (22,19)  (23,1)   (23,20)  (23,25)  (25,23)

## 3. Finish with three points

Add A = (1,23), B = (19,22), D = (22,19). All three were uncovered, so no new point is collinear with two old ones. Their three pair lines are x + 18y = 415, 4x + 21y = 487 and x + y = 41. None meets C, since both original coordinates in C are at most 15. Also A does not satisfy x + y = 41, so the three new points are not collinear.

The remaining seven cells have the following witnesses. Each listed line contains a newly added point and a core point.

| Remaining cells | New point | Core point |
|---|---|---|
| (2,22), (22,2), (23,1) | A | (12,12) |
| (20,23) | B | (9,12) |
| (23,25) | B | (7,13) |
| (23,20) | D | (12,9) |
| (25,23) | D | (13,7) |

All earlier covered cells remain covered. Thus C ∪ {A,B,D} is a 23-point set in general position to which no grid point can be added. This proves the claim. ∎
