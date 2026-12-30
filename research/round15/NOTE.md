# Two boundary conditions for 13-point saturation on a 26 by 26 grid

Lin Chen · A277433 · Round 15. AI-assisted research note. Not peer reviewed.

Let S be a subset of {0,…,25}² with no three points collinear and with every vacancy on a line through two selected points. All slopes are allowed. Write F(j) for the outer j rings, i.e. sites of minimum distance less than j from a side.

**Theorem.** If |S| = 13, then |S ∩ F(4)| ≥ 3 and |S ∩ F(3)| ≥ 1.

Either of two restrictions therefore forces at least 14 points. One permits at most two sites outside the central 18 by 18 square. The other requires every point to lie in the central 20 by 20 square. The round 13 proof excludes sizes through 12 on the full grid. Its 22-point example meets both restrictions. The unrestricted bounds in this project remain 13 and 22.

### Weighted test

For nonnegative integer site weights w let T denote their sum and W(L) their sum on the full grid line L. Every selected site belongs to exactly twelve secants and every other site to at least one. Twice the sum of secant weights minus 22 times the sum of selected weights is therefore at least 2T.

Fix a set A of two or three selected points. Write m = 13−|A|. Let U contain the remaining selected points, excluding A and all lines joining pairs in A. For p in U let P(p) be the sum of the m−1 largest weights of distinct lines through p avoiding A and containing at least two points of U. Pad with zeros if necessary. Let B be the sum of the m largest values over U of

    P(p) + 2 sum_{h in A} W(hp) − 22w(p).

Every free secant is counted once at each endpoint and every mixed secant twice at its free endpoint. Consequently

    2T ≤ B + 2 sum_{unordered h,k in A} W(hk) − 22 sum_{h in A} w(h).

Each weighted row strictly contradicts this necessary inequality. The two verifiers rebuild the full grid lines and compute both sides.

### First assertion

By the [previous lemma](../round14/README.md), F(5) contains at least two points of S. Assume F(4) contains at most two. We exclude every possible pair H,K in F(5). When both belong to F(4), the remaining sites must lie outside F(4). Also omit sites already incompatible with either anchor by earlier proved exclusions.

In proof.txt the first three numbers of a row are H,K,t. If t is nonnegative we temporarily fix this third site, apply the test and discard only t for the remainder of this pair's block. For t = −1 test the pair alone with all remaining candidates. Only then record the pair and its square symmetries as incompatible. There are 660 third-site tests and 11,140 pair tests. All 87,990 unordered pairs are covered, a contradiction.

### Second assertion

If F(3) were empty, at least three selected sites would lie in the fourth ring. Pick the two with smallest values of max(min(x,25−x),min(y,25−y)), breaking ties arbitrarily. Other selected fourth-ring sites have value at least the larger of these two scores. The score is invariant under square symmetries.

Check all 380 pair classes independently in inner.txt. Begin with eligible sites inside the central 20 by 20 square respecting the ordering. As above, eliminate a third candidate using each nonnegative t. In 114 classes a final pair test closes the case. In 266 classes t = −2 certifies directly that no fourth-ring site remains available as a third point. This exhausts all 2,850 pairs. No symmetry of S is assumed.

### Verification

Run java Check15.java and java CheckInner.java with JDK 17 or later. The alternative audit.py and audit_inner.py use Python and NumPy. See [README.md](README.md) for commands checking the prior lemmas and the example. Weighted rows store 676 weights after the three indices, ordered by 26x+y. Rows marked −2 have no weights. Both implementations agree on all 21,665 rows, including the 266 non-weighted exhaustion checks. No claim of optimality or priority is made.
