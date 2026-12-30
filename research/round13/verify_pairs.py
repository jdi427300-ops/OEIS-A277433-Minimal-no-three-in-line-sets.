"""Integer-only verification of the two-point exclusion chain (standard library)."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
from math import gcd
import sys

ROOT = Path(__file__).resolve().parent
G = range(676)

def require(condition, message):
    if not condition:
        raise ArithmeticError(message)

def grid():
    # Each line is indexed by the primitive normal and the constant in Ax+By=C.
    groups = defaultdict(set)
    for i, j in combinations(G, 2):
        x, y = divmod(i, 26)
        u, v = divmod(j, 26)
        g = gcd(v-y, u-x)
        a, b = (v-y)//g, (x-u)//g
        groups[a, b, a*x+b*y].update((i, j))
    lines = [tuple(group) for group in groups.values()]
    require(len(lines) == 104374, "line count")
    star = [[] for _ in G]
    joins = [[None]*676 for _ in G]
    for n, points in enumerate(lines):
        for p in points:
            star[p].append(n)
        for p, q in combinations(points, 2):
            joins[p][q] = joins[q][p] = n
    for i in G:
        require(joins[i].count(None) == 1, "some pair has no line")
    return lines, star, joins

def images(i):
    x, y = divmod(i, 26)
    return [26*u+v for a,b in ((x,y),(y,x))
            for u in (a,25-a) for v in (b,25-b)]

def verify(out=None):
    boundary = {i for i in G if not (2 <= i//26 <= 23 and 2 <= i%26 <= 23)}
    todo = {frozenset(f) for f in combinations(boundary, 2)}
    lines, star, joins = grid()
    smallest = None
    stats = [0,0,0]
    first = {i for i in G if i//26 in (0,25) or i%26 in (0,25)}
    with (ROOT/'pairs.txt').open('r', encoding='ascii') as stream:
        for step, row in enumerate(stream, 1):
            h, k, *w = map(int, row.split())
            require(frozenset((h,k)) in todo, f"unexpected pair at {step}")
            require(len(w)==676 and min(w)>=0, "invalid weights")
            fixed = joins[h][k]
            # A point is omitted only for collinearity or an already proved conflict.
            possible = set(G).difference(lines[fixed])
            for p in boundary.difference(lines[fixed]):
                if frozenset((h,p)) not in todo or frozenset((k,p)) not in todo:
                    possible.discard(p)
            require(len(possible) >= 10, "too few candidates")
            sums = [sum(map(w.__getitem__, line)) for line in lines]
            scores = []
            for p in possible:
                a, b = joins[h][p], joins[k][p]
                # Exactly two directions through p meet either anchor.
                masses = list(map(sums.__getitem__, star[p]))
                masses.remove(sums[a])
                masses.remove(sums[b])
                free = sum(sorted(masses)[-9:])
                scores.append(free + 2*(sums[a]+sums[b])-20*w[p])
            upper = 2*sums[fixed] - 20*(w[h]+w[k]) + sum(sorted(scores)[-10:])
            target = 2*sum(w)
            gap = target - upper
            require(gap > 0, f"unproved step {step} with margin {gap}")
            if smallest is None or gap<smallest[0]:
                smallest = (gap,step,h,k)
            if out is not None:
                print(step,h,k,len(possible),upper,target,gap,sep=',',file=out)
            stats[int(h not in first)+int(k not in first)] += 1
            orbit = {frozenset(ij) for ij in zip(images(h),images(k))}
            require(orbit <= todo, "invalid symmetry step")
            todo -= orbit
            if step%250==0:
                print(step, "checked,",len(todo),"pairs left",flush=True)
    require(not todo and stats==[650,1151,552], "incomplete coverage")
    print("PASS: all 18336 pairs excluded. Minimum (gap, step, h, k):",smallest)

if __name__ == '__main__':
    if len(sys.argv)>1:
        with open(sys.argv[1],'x',encoding='ascii') as report:
            verify(report)
    else:
        verify()

