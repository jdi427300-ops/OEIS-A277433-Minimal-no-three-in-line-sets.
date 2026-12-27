"""Generate the finite tables in PROOF.md and a static diagram."""
from itertools import combinations
from math import gcd
from verify26 import CORE, EXTRA, POINTS, check
from pathlib import Path
from collections import Counter
import json

C = [(2*x-21, 2*y-21) for x,y in CORE]
reps = {}
mult = Counter()
for p,q in combinations(C,2):
    (x,y),(u,v) = p,q
    a,b = v-y,x-u
    g = gcd(a,b)
    a,b = a//g,b//g
    c = a*x+b*y
    key = (*sorted([abs(a),abs(b)]),abs(c))
    mult[key] += 1
    if (a,b,c) == key or (-a,-b,-c) == key:
        reps[key] = p,q
lines = sorted(reps)
assert len(lines)==30
for a,b,c in lines:
    assert mult[a,b,c] == (4 if a==0 or a==b else 8)//(2 if c==0 else 1)

def cover(x,y):
    for i,(a,b,c) in enumerate(lines,1):
        if c in (a*x+b*y, abs(a*x-b*y), a*y+b*x, abs(a*y-b*x)):
            return str(i)
    return '-'

rows = ['| ID | a | b | c | P | Q |','|---:|---:|---:|---:|---|---|']
for i,(a,b,c) in enumerate(lines,1):
    p,q = reps[a,b,c]
    rows.append(f'| {i} | {a} | {b} | {c} | {p} | {q} |')
values = list(range(11,30,2))
tri = ['| u / v | '+' | '.join(map(str,values))+' |','|---|'+'---:|'*10]
for u in values:
    tri.append(f'| {u} | '+' | '.join(cover(u,v) if u<=v else ' ' for v in values)+' |')

proof = r"""# A 23-point maximal no-three-in-line set on the 26 × 26 grid

**Claim.** In the notation of [OEIS A277433](https://oeis.org/A277433), \(a(26) \le 23\). All lines are allowed. This is an upper bound, with no claim of optimality or priority.

The grid is {0,…,25}². We first give a 20-point set C. In coordinates X = 2x − 21 and Y = 2y − 21, take all signed permutations of

    (1,9), (5,7), (3,3).

The three orbits have sizes 8, 8 and 4. The center in the original grid is (10.5,10.5), displaced by (−2,−2) from the board center. Only C needs to be symmetric.

## 1. No three core points are collinear

Each row below specifies a line aX + bY = c through the two indicated points in transformed coordinates. The incidences can be checked by substitution. Apply all signed permutations of the coordinates to each line. All resulting lines still pass through two points of C.

TABLE_ONE

The families are disjoint because the coefficients are primitive, sorted and nonnegative, and c is nonnegative. Rows 1–5 each give 4 lines, row 6 gives 2, rows 7–10 each give 4. Among rows 11–30, rows 22 and 30 give 4 each, the other 18 give 8 each. Thus there are

    5·4 + 2 + 4·4 + 2·4 + 18·8 = 190 = 20·19 / 2

distinct lines through pairs of C. This accounts for every pair exactly once. A collinear triple would force different pairs to give the same line, so none exists.

## 2. Ten cells remain

Sort |X| and |Y| as u ≤ v. Each is odd and between 1 and 29. Family (a,b,c) covers that point if and only if c equals one of

    au + bv,  |au − bv|,  av + bu,  |av − bu|.

For u ≤ 9 use rows 1–5. The table below gives a witnessing row number for each remaining pair. A dash means none of the 30 rows applies. For example, (11,15) is covered by row 14 because |11 − 2·15| = 19. The symmetry is used to test line membership, not to assume the board is symmetric about C.

TABLE_TWO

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
"""
proof=proof.replace(r'\(a(26) \le 23\)','**a(26) ≤ 23**')
Path('PROOF.md').write_text(proof.replace('TABLE_ONE','\n'.join(rows)).replace('TABLE_TWO','\n'.join(tri)),encoding='utf-8')
data = dict(core=CORE,extra=EXTRA,points=POINTS)
Path('points.json').write_text(json.dumps(data,indent=2)+'\n')
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="580" height="580" viewBox="-48 -30 580 580">',
     '<rect x="-48" y="-30" width="580" height="580" fill="#f9faf6"/>']
for i in range(26):
    t=20*i
    svg.append(f'<path d="M{t} 0v500 M0 {t}h500" stroke="#cedbd8"/>')
    if i%5==0:
        svg.append(f'<g font-family="sans-serif" font-size="13" fill="#25464b" text-anchor="middle"><text x="{t}" y="525">{i}</text><text x="-22" y="{505-t}">{i}</text></g>')
for x,y in POINTS:
    color='#de541f' if (x,y) in EXTRA else '#145d60'
    svg.append(f'<circle cx="{x*20}" cy="{500-y*20}" r="7" fill="{color}"/>')
svg.append('</svg>')
Path('board.svg').write_text('\n'.join(svg))
