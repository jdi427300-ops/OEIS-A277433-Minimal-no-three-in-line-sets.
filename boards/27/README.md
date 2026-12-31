# A 23-point maximal set on the 27 × 27 grid

[中文说明](README.zh-CN.md) · [Proof](proof.md) · [Coordinates](points.json) · [Lean theorem](Grid27.lean) · [Interactive board](board.html)

**13 ≤ a(27) ≤ 23.** The [lower-bound proof](../../research/bounds-v2/EN.md) excludes 12 points using [801 weight certificates](../../research/bounds-v2/27/checks.csv). The construction below gives the upper bound. Of 729 grid points, 23 are selected. None of the 1,771 triples is collinear. Every one of the 706 vacancies lies on at least one line through two selected points. This improves the bound 24 in [Table 2 of Aichholzer, Eppstein and Hainzl](https://arxiv.org/pdf/2203.13170#page=8). No optimality or priority claim is made.

![Teal marks 14 points from the translated 26-grid subset. Orange marks the nine additions.](grid27.svg)

## Verify the result

Run in this directory with Python 3.10+ and Lean 4.12.0, using their standard libraries.

```sh
python -B certificate.py
python -B audit.py
python -B ideas/check.py
lean -s65536 Grid27.lean
```

The first script walks each of the 253 lines in primitive integer steps. It verifies the [CSV witnesses](witnesses.csv) and checks that the interactive board, Lean file and solution list agree. The determinant method in [verify.py](verify.py) can regenerate the CSV. The number of covering lines per vacancy gives a useful cross-check.

| Lines through a vacancy | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Vacancies | 186 | 234 | 165 | 75 | 29 | 13 | 2 | 1 | 1 |

## How the construction was found

Translate the 14-point subset C in [Center.java](search/Center.java) by (1, 1). Nine additions complete it. The [discovery log](search/center.log) uses point number 27x + y. The search code is optional for verifying the construction. With JDK 21 run

```sh
cd search
javac Grid.java Pivot.java Center.java
java -Xmx192m Center 160 23
```

## What remains open here

The earlier [integer certificate](ideas/bound.json) proves a(27) ≥ 12. For its argument see [the certificate notes](ideas/README.md). A [22-point trial](ideas/candidate.json) still allows play at (3, 26) and (26, 3). The [five-point repair search](../../research/bounds-v2/27/local/) excludes any 22-point solution sharing at least 17 points with that trial. Another [local search](next22/) starts from a different trial with seven holes. Neither excludes general 22-point solutions.

Lin Chen · AI assisted the research, implementation, verification and writing. This work has not been peer reviewed.
