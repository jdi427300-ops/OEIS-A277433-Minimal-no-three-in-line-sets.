# A 22-point maximal no-three-in-line set on the 26 × 26 grid

[中文说明](README.zh-CN.md) · [Coordinates](upper/points.json) · [Proof and witnesses](upper/README.md) · [Lower bound](lower/LOWER.md)

**22 points suffice.** No three selected points lie on a line, yet adding any of the other 654 grid points creates a collinear triple. For the all-slopes minimum problem [OEIS A277433](https://oeis.org/A277433), this gives **a(26) ≤ 22**. The smallest possible size remains undetermined here.

![The 22 points on the grid. Orange marks the two points added last.](upper/board.svg)

## Reconstruct the set

On the integer grid from 0 through 25 in each coordinate, take the following 11 points and their images under the half-turn (x, y) → (25 − x, 25 − y).

    (4,9) (5,5) (8,7) (8,14) (9,4) (10,13)
    (10,14) (11,15) (11,17) (12,13) (12,15)

The 20 teal points are symmetric across both diagonals. Adding the orange pair (8,7) and (17,18) breaks the reflection symmetries while preserving the half-turn. The number of available cells falls from 20 to 8 to 0.

## Verify the construction

From the repository root, run the following with Python 3.10 or later. No dependencies are required.

    python upper/verify22.py

### Lean verification of the upper bound

[Grid26.lean](upper/Grid26.lean) is self-contained. Run with Lean 4.12.0 and its standard library. Allow several GB of RAM.

    lean -s65536 upper/Grid26.lean

The theorem `Grid26.upperBound` exhibits a duplicate-free list of 22 grid points in general position and proves that inserting any vacant point destroys general position. The kernel checks the determinant tests directly from the coordinates, independently of the CSV and Python code. The final axiom report lists only `propext`, `Classical.choice` and `Quot.sound`. This formalization covers the upper bound only.

The verifier checks the coordinates, all 1,540 triples and every vacant point using integer determinants. Each row of [witnesses.csv](upper/witnesses.csv) identifies a vacant point and two selected points on a common line. Download [board.html](upper/board.html) and open it locally to inspect the witnesses interactively.

## Further results

- [An integer certificate](lower/LOWER.md) excludes sizes below 12. Run `python lower/lower.py` to check it.
- With at least four board symmetries including the identity, the minimum is 24. [Computational notes in Chinese](analysis/NOTES.md) describe the enumeration, necessary conditions for a hypothetical 12-point set, and exclusions near the 22-point set.
- The search programs use JDK 21. Compile the Java files in each subdirectory separately.

AI assistance was used for the search, code and exposition. These results have not been peer reviewed. No claim of historical priority is made.
