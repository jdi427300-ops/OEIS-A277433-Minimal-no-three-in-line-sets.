# OEIS A277433 · Minimal no-three-in-line sets

[中文首页](README.zh-CN.md) · [OEIS A277433](https://oeis.org/A277433) · [Verification script](verify_boards.py) · [Original 26 × 26 dataset](https://doi.org/10.5281/zenodo.25689978)

How few counters can be placed on an **n × n** grid so that no three are collinear, yet adding any one more creates a collinear triple? Write **a(n)** for this minimum. Every direction counts, including vertical lines. The origin is at the lower left, with both coordinates running from 0 to n − 1.

![Verified examples on the 13, 26 and 27 grids](boards/overview.svg)

## Results by grid size

These are the bounds supported by the files in this repository. A placement proves an upper bound. An exact value also needs an exclusion of all smaller sizes.

| Grid | Result | Evidence |
| --- | --- | --- |
| [13 × 13](boards/13/) | **a(13) = 12** | [English paper](boards/13/output/pdf/Grid13-en.pdf) · [中文论文](boards/13/output/pdf/Grid13-zh.pdf) · [All 1,366 comparisons](boards/13/comparison.csv) |
| [14 × 14](boards/14/) | **a(14) = 12** | [Construction](research/bounds-v2/14/construction.md) · [Proof](research/bounds-v2/EN.md) · [780 roots](research/bounds-v2/roots.csv) |
| [17 × 17](boards/17/) | 11 ≤ a(17) ≤ 15 | [A 15-point set](boards/17/solutions.json) · [Lower bound](research/bounds-v2/EN.md) · [Checks](research/bounds-v2/17/checks.csv) |
| [23 × 23](boards/23/) | 12 ≤ a(23) ≤ 20 | [Eight completions of one core](boards/23/solutions.json) · [Lower bound](research/bounds-v2/EN.md) · [Checks](research/bounds-v2/23/checks.csv) |
| [25 × 25](earlier/grid25-22/) | a(25) ≤ 22 | [32 completions of one core](earlier/grid25-22/solutions.json) |
| [26 × 26](boards/26/) | 13 ≤ a(26) ≤ 22 | [12 inequivalent sets](catalog.json) · [Lower bound](research/round13/NOTE.md) |
| [27 × 27](boards/27/) | **13 ≤ a(27) ≤ 23** | [Proof](boards/27/proof.md) · [Lean 4](boards/27/Grid27.lean) · [706 witnesses](boards/27/witnesses.csv) · [Lower bound](research/bounds-v2/EN.md) |

**The 14 × 14 minimum** · Integer weights exclude up to eight points. Exhaustive searches exclude nine, ten and eleven. The 11-point run spans 780 groups and 84,199,387,016 recursive calls. It awaits independent replay and has no Lean formalization. [Proof](research/bounds-v2/EN.md) · [中文证明](research/bounds-v2/README.md) · [All 184 vacancy witnesses](research/bounds-v2/14/witnesses.csv)

**In progress** · The [28 × 28 search](boards/28/) has a 23-point trial with seven playable sites. It does not establish a(28) ≤ 23.

[Aichholzer, Eppstein and Hainzl, Tables 1–2](https://arxiv.org/pdf/2203.13170#page=8) give exact results through size 12 and list upper bounds of 12 for n = 13 and 24 for n = 27. Here the 13-grid exclusion is computer-assisted. Two implementations use the same bounds and agree by root and depth. Lean verifies the 12-point witness and conditional arithmetic lemmas. The enumeration has no end-to-end formal proof. For n = 27, the 23-point construction alone leaves open whether 22 suffice.

## Reproduce the checks

**Check the new results for sizes 14, 17, 23 and 27** with Python 3.10+ and JDK 21 from the repository root. This checks constructions, weights and log coverage. See the [reproduction guide](research/bounds-v2/EN.md) to rerun the searches.

```sh
python -B research/bounds-v2/verify.py
```

### Original cross-board checks

From the repository root with Python 3.10 or newer and no third-party packages, run

```sh
python -B verify_boards.py
```

This checks 56 recorded placements across seven sizes, integer certificates, selected search records and the two archived runs at n = 13. It compares counts without rerunning the enumeration. For full search and Lean commands see [13](boards/13/README.md), [26](boards/26/README.md) and [27](boards/27/README.md). Download interactive HTML files and open them locally. The repository keeps the original 26-grid paths so earlier links still work.

Lin Chen · Generative AI assisted in search, implementation, verification and writing. These research notes have not been peer reviewed. No priority claim is made.

---

## 26 × 26 research guide

[中文说明](README.zh-CN.md) · [12 configurations](catalog.json) · [Original dataset on Zenodo](https://doi.org/10.5281/zenodo.25689978) · [OEIS A277433](https://oeis.org/A277433)

How few counters can block every remaining grid point without placing three counters on a line? Lines of **all slopes** count. A legal placement is *maximal* when no single counter can be added. We seek the smallest size of such a placement.

**This repository establishes 13 ≤ a(26) ≤ 22.** We exhibit at least **12 inequivalent 22-point configurations** under the rotations and reflections of the square. Whether 21 or fewer counters can suffice remains unresolved here.

![Twelve distinct maximal 22-point sets, numbered as in catalog.json](catalog.svg)

Teal marks the fixed subset used in each search, 14 points for 01–07 and 16 for 08–12. Orange marks the remaining points. The coordinate origin is at the lower left. [Data](catalog.json) includes the index of each example in its source file, starting at zero.

## Try the last two moves

[Download the interactive board](https://raw.githubusercontent.com/jdi427300-ops/grid26-no-three-in-line/main/research/round7/board.html) and open it locally. The starting 20 counters leave exactly four playable points.

    (2,19)    (4,17)    (17,4)    (19,2)

They lie on x + y = 21, a line containing no old counter. Placing the first new counter leaves the other three playable. Any second choice blocks the last two. The six pairs give four classes up to symmetry. [Lean proof](research/round7/FourSlots.lean) · [Witness table](research/round7/witnesses.csv)

## Rounds 11–15 on the 26 × 26 grid

[English paper](research/Grid26-EN.pdf) · [中文论文](research/Grid26-ZH.pdf) · [Interactive board](research/round13/board.html)

[Round 11](research/round11/) forces two sites in the outer two rings for any saturated 12-point set. After partial exclusions in [Round 12](research/round12/), [Round 13](research/round13/NOTE.md) excludes all 18,336 pairs in those rings in 2,353 steps. This raises the lower bound to 13.

The papers cover results through [Round 14](research/round14/). [Round 15](research/round15/NOTE.md) further proves that a saturated 13-point set must have at least one site in the outer three rings and at least three in the outer four. Under either contrary restriction the minimum lies between 14 and 22. These computer-assisted lower bounds have not been formalized in Lean.

Run the first command from the repository root for the global bounds. The remaining checks for the location constraints require JDK 17 or later.

    python research/round13/check_all.py
    java research/round14/Check13.java research/round14/steps.txt
    java research/round15/Check15.java research/round15/proof.txt
    java research/round15/CheckInner.java research/round15/inner.txt
    python research/round15/check_witness.py

## Rounds 8–10 (historical)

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
