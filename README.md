# Maximal no-three-in-line sets on the 26 × 26 grid

[中文说明](README.zh-CN.md) · [12 configurations](catalog.json) · [Original dataset on Zenodo](https://doi.org/10.5281/zenodo.25689978) · [OEIS A277433](https://oeis.org/A277433)

How few counters can block every remaining grid point without placing three counters on a line? Lines of **all slopes** count. A legal placement is *maximal* when no single counter can be added. We seek the smallest size of such a placement.

**This repository establishes 12 ≤ a(26) ≤ 22.** We exhibit at least **12 inequivalent 22-point configurations** under the rotations and reflections of the square. Whether 21 or fewer counters can suffice remains unresolved here. The lower bound and the number of examples happen to be the same.

![Twelve distinct maximal 22-point sets, numbered as in catalog.json](catalog.svg)

Teal marks the fixed subset used in each search, 14 points for 01–07 and 16 for 08–12. Orange marks the remaining points. The coordinate origin is at the lower left. [Data](catalog.json) includes the index of each example in its source file, starting at zero.

## Try the last two moves

[Download the interactive board](https://raw.githubusercontent.com/jdi427300-ops/grid26-no-three-in-line/main/research/round7/board.html) and open it locally. The starting 20 counters leave exactly four playable points.

    (2,19)    (4,17)    (17,4)    (19,2)

They lie on x + y = 21, a line containing no old counter. Placing the first new counter leaves the other three playable. Any second choice blocks the last two. The six pairs give four classes up to symmetry. [Lean proof](research/round7/FourSlots.lean) · [Witness table](research/round7/witnesses.csv)

## Rounds 8–10

**If a 12-point set lies in the central 20 × 20 and saturates the entire 26 × 26 grid, it must determine at least 22 lines in the horizontal, vertical and two 45° directions combined.** This counts lines. The global minimum number of points remains open here.

[Download the 35-step board](https://raw.githubusercontent.com/jdi427300-ops/grid26-no-three-in-line/main/research/round10/board.html) and open it locally to see how 200 of the 400 positions are eliminated before the final contradiction. See the [Round 10 proof](research/round10/README.md).

Use Python 3.10 or later from the repository root. The Round 8 verifier reads its inputs from its own directory.

    cd research/round8
    python verify.py
    cd ../..
    python research/round9/verify.py
    python research/round10/verify.py
    python research/round10/compare.py

## Verify the results

Use Python 3.10 or later, without third-party packages. From the repository root run

    python verify_catalog.py
    python upper/verify22.py
    python lower/lower.py

The [catalog verifier](verify_catalog.py) checks every triple and vacant point for each representative using exact integer arithmetic. It also compares all eight images of each set and cross-checks the two families. The other commands check the [original witness](upper/README.md) and the [lower-bound certificate](lower/LOWER.md).

Lean 4.12.0 with its standard library checks the following constructions. Run one file at a time and allow several GB of RAM.

    lean -s65536 upper/Grid26.lean
    lean -s65536 research/round5/Corner26.lean
    lean -s65536 research/round6/Third26.lean
    lean -s65536 research/round7/FourSlots.lean
    lean -s65536 research/round8/SixFree.lean

The formal proofs cover specific constructions. The lower bound and computer enumerations have separate verification procedures. To repeat the search, compile the Java sources in each directory separately with JDK 21. The research notes include commands and the assumptions behind each exclusion.

## Research guide

| Material | Scope |
|---|---|
| [Original proof](upper/Proof22.pdf) and [coordinates](upper/points.json) | A half-turn symmetric solution with 22 counters |
| [Symmetry and necessary conditions](analysis/NOTES.md) | The minimum is 24 under at least four board symmetries, including identity |
| [Round 4](research/round4/README.md) | Extensions of symmetric 18- and 20-point subsets |
| [Round 5](research/round5/README.md) | A one-corner solution and restrictions on symmetric solutions |
| [Round 6](research/round6/README.md) | Seven classes with a fixed 14-point subset and a counterexample to a greedy strategy |
| [Round 7](research/round7/README.md) | Five more classes, including two with no nonidentity symmetry. A restricted search of 14,633 types of 16-point subsets |
| [Round 8](research/round8/README.md) | Off-center symmetries, three outcomes with six playable points and a [Lean proof](research/round8/SixFree.lean) |
| [Round 9](research/round9/README.md) | At least 13 points are needed if all counters lie in the central 18 × 18 and must block the whole board |
| [Round 10](research/round10/README.md) | Direction counts for the central 20 × 20, boundary constraints and 89 integer certificates |
| [Earlier work](earlier/README.md) | [25 × 25](earlier/grid25-22/README.md) and a [23-counter construction on 26 × 26](earlier/grid26/README.md) |

## Reconstruct configuration 01

On the integer grid from 0 through 25 in each coordinate, take the following 11 points and their images under the half-turn (x, y) → (25 − x, 25 − y).

    (4,9) (5,5) (8,7) (8,14) (9,4) (10,13)
    (10,14) (11,15) (11,17) (12,13) (12,15)

The 20 teal points are symmetric across both diagonals. Adding the orange pair (8,7) and (17,18) breaks the reflection symmetries while preserving the half-turn. The number of available cells falls from 20 to 8 to 0.

![The 20-point subset and the two counters added last](upper/board.svg)

Lin Chen · AI assisted the search, programming and exposition. The results have not undergone peer review. No claim of historical priority is made. The [Zenodo record](https://doi.org/10.5281/zenodo.25689978) covers the original construction. Later work is collected here.

