# At least 13 points are needed for a saturated no-three-in-line set on the 26 × 26 grid

Lin Chen · A277433 · Research note 13. AI-assisted search, code and exposition. This computer-assisted proof has not been peer reviewed. No priority claim is made.

**Theorem.** Let G = {0,…,25}². A subset S is saturated if no three of its points are collinear and every point of G outside S is collinear with two points of S. Lines of all slopes are allowed, including vertical lines. Then the minimum size a(26) satisfies

    13 ≤ a(26) ≤ 22.

This note rules out size 12. The [previous lower-bound proof](prior/LOWER.md) rules out all sizes through 11. A [22-point witness](prior/points.json) gives the upper bound. We do not determine the minimum.

## The boundary

Assume |S| = 12. Let F be the 192 sites outside {2,…,23}². We use the [boundary lemma](boundary/NOTE.md) that |S ∩ F| ≥ 2. Its proof chooses a point nearest the boundary under the opposite assumption. Up to symmetries there are 88 cases verified by integer inequalities and three cases ruled out by row capacity. These checks do not depend on the pair exclusions below.

## A bound for a prescribed pair

Fix two distinct points H,K of S in F and let Q be the ten remaining points. Suppose U contains Q and is disjoint from the line HK. Assign nonnegative integer weights w to all sites. Let T be their sum and W(L) the sum on the full line L inside G. In particular, weights at sites omitted from U are still counted.

The 66 secants of S are distinct. Each selected point belongs to exactly 11 secants and each vacancy to at least one. Thus

    2T ≤ 2 Σ_{secants L} W(L) − 20 Σ_{p in S} w(p).

For p in U, consider all lines through p containing at least two grid points and avoiding both anchors. Let A(p) be the sum of the nine largest line weights in this list. Define

    s(p) = 2W(Hp) + 2W(Kp) − 20w(p) + A(p).

For p in Q its nine lines to the rest of Q are distinct members of the list. Summing over p in Q counts each of the 45 secants internal to Q twice. The two other line terms in s(p) account for the 20 secants from Q to the anchors, each with coefficient two. If B is the sum of the ten largest scores in U, the remaining secant HK gives the necessary inequality

    2T ≤ 2W(HK) − 20(w(H)+w(K)) + B.

A row of [pairs.txt](pairs.txt) contains the two anchor indices followed by 676 weights ordered by index 26x+y. The verifier computes both sides from scratch. Each row strictly violates the inequality.

## Induction

Start with no forbidden pairs. At each step U is G with the line HK and all sites already forbidden with either H or K removed. Under the hypothesis H,K ∈ S, this retains every member of Q. Only after validating the strict inequality do we forbid the current pair and all its images under the eight symmetries of the square. There is no symmetry assumption on S.

| Anchors | Steps | Pairs covered |
|---|---:|---:|
| Both on the outermost ring | 650 | 4,950 |
| One on each of the first two rings | 1,151 | 9,200 |
| Both on the second ring | 552 | 4,186 |
| Total | 2,353 | 18,336 |

The verifiers explicitly check that all unordered pairs in F have been forbidden. This contradicts the boundary lemma. The smallest integer gap is 91,796 at step 204, where H=(0,6), K=(25,16), and the upper bound 1,351,908,210 is below 2T = 1,352,000,006.

## Reproducibility

Run `python check_all.py` from this directory with Python 3.10 or later. It needs only the standard library. The chain in [verify_pairs.py](verify_pairs.py) groups grid pairs by primitive integer line equations. An alternative implementation in [CheckPairs.java](CheckPairs.java) walks lines from their first site along primitive directions. Run `java CheckPairs.java` with JDK 17 or later. The boundary lemma has a second checker at `python boundary/audit.py`.

The two pair verifiers produced identical integer rows for all 2,353 steps. [checks.csv](checks.csv) records the step, anchors, candidate count, upper bound, target and gap. Both implementations belong to this project. This is not a formalization in a proof assistant.

The optional search script uses NumPy and SciPy. It minimizes a sum of squared positive parts of score violations with L-BFGS-B. A first pass tries lines of at least four sites for the nine free terms. Candidates are then checked against all directions and converted to integers. Earlier exclusions narrow the available pool for subsequent trials. Neither floating-point precision nor optimizer convergence is an assumption of the proof.
