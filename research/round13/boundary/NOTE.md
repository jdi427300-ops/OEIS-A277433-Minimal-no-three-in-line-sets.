# A boundary condition for saturated 12-point sets on the 26 × 26 grid

Lin Chen · AI-assisted computational research note, round 11. Not peer reviewed.

**Claim.** If a set of 12 points in G = {0,…,25}² has no three collinear and its secants cover every vacancy, at least two points lie outside C = {2,…,23}². All slopes count.

**Reduction.** Suppose at most one point lies outside C. Pick a selected point H nearest to the boundary. A symmetry of the board puts H at (d,b) with 0 ≤ d ≤ b ≤ 12. If d ≥ 11, there are at most four rows available, each of capacity two. Otherwise there are 88 cases. For each case all 11 remaining points lie in U = {s,…,25−s}² ∖ {H}, where s = max(2,d). For d < 2 this uses the assumption that H is the only point outside C. No symmetry of the solution is assumed.

**Certificate.** Assign nonnegative integer weights w to all sites, with total T. Write W(L) for the weight of a line on the full board. For each p in U let Lp be the line through H and p. A pair p,q in U is admissible only if Lp differs from Lq. Give each point-line incidence a price c(p,L). Compute the least nonnegative integer g such that every admissible pair satisfies

    W(pq) ≤ c(p,pq) + c(q,pq) + g.

Let A(p) sum the ten largest prices at p on distinct lines arising from admissible pairs through p. For nonnegative adjustments r on lines through H, set

    B = max_{p in U} [ W(Lp) + A(p) − 10 w(p) − r(Lp) ].

Every selected point is covered by eleven secants and every vacancy by at least one. Hence the weight of the 66 secants is at least T plus ten times the weight of the selected set. On the other hand each of the 11 points other than H uses exactly ten of the 55 secants avoiding H. For the other 11 secants the lines Lp are distinct, so each r is used at most once. Summing the price bounds and cancelling gives

    T ≤ 11 B + Σ r(L) + 55 g − 10 w(H).

The right side is strictly smaller than T in all 88 cases, a contradiction. The integer coefficients are in certificates.json and [checks.csv](checks.csv) gives the comparison for each case. The optional optimization code is not needed for verification.

**Reproduce.** Run python verify.py and python audit.py with Python 3.10 or later. The first checks every admissible pair. The second independently groups all grid pairs by line equation and checks the two lowest prices per eligible line. Both use only the standard library.
