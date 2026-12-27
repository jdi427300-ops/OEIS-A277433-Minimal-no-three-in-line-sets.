# 23 points suffice on the 26 × 26 grid

A construction for Martin Gardner’s minimum no-three-in-line problem. The 23 marked grid points are in general position, yet every one of the 653 remaining points lies on a line determined by two marked points. This proves **a(26) ≤ 23** for [OEIS A277433](https://oeis.org/A277433), improving on the upper bound 24 listed in the entry consulted for this project. No claim of optimality or historical priority is made.

[Proof by finite tables](PROOF.md) · [中文证明](中文证明.md) · [Coordinates](points.json) · [Witnesses](witnesses.csv)

![The 20-point core in teal and three additional points in orange](board.svg)

The [later 22-point construction](../../README.md) improves this bound.

## Construction

Use coordinates 0 through 25. Take the images of (6,10), (7,8) and (9,9) under the eight symmetries of the square [0,21]². This gives 20 distinct points centered two lattice steps southwest of the board center. Add (1,23), (19,22) and (22,19).

## Check the certificate

Python 3.10+ with no third-party libraries. Run these commands from this directory.

    python verify26.py
    python search26.py

The first command checks every triple by determinant and verifies a pair for every vacant point against witnesses.csv. Each row gives a vacancy (x,y) followed by the endpoints (p_x,p_y) and (q_x,q_y). The verifier checks the entire board independently of the CSV. The second command reproduces the construction from a smaller search space using primitive lattice steps. It searches two eight-point orbits and a diagonal four-point orbit, then tests all completions of size at most three for promising cores. The selected core has four minimal completions.

Open board.html locally to inspect witnesses interactively. The four buttons show 20, 21, 22 and 23 points. The optional make_tables.py regenerates the English tables, SVG and coordinates. The construction and exposition used AI assistance. This project has not undergone peer review.

## Background

- [OEIS A277433](https://oeis.org/A277433) defines the all-slopes version and lists upper bounds.
- [Aichholzer et al., Geometric dominating sets](https://arxiv.org/abs/2203.13170) discusses the general-position variant.
- [Ed Pegg Jr., The Min and Max of the No-3-in-Line Problem](https://community.wolfram.com/t/the-min-and-max-of-the-no-3-in-line-problem/27121) gives prior computational context.
