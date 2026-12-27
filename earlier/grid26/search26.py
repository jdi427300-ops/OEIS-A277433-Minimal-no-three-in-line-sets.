"""Reconstruct the off-center search independently using primitive lattice steps."""
from itertools import combinations, product
from math import gcd
from functools import lru_cache

N = 26
ALL = (1 << (N*N)) - 1

def orbit(x, y):
    # The working square is [0,21]^2 within [0,25]^2.
    return {(i, j) for a, b in ((x,y), (y,x))
            for i in (a, 21-a) for j in (b, 21-b)}

@lru_cache(None)
def line(p, q):
    x, y = p
    u, v = q
    g = gcd(u-x, v-y)
    dx, dy = (u-x)//g, (v-y)//g
    while 0 <= x-dx < N and 0 <= y-dy < N:
        x, y = x-dx, y-dy
    bits = 0
    while 0 <= x < N and 0 <= y < N:
        bits |= 1 << (N*x + y)
        x, y = x+dx, y+dy
    return bits

def extend(old, free, more):
    points = list(old)
    for p in sorted(more):
        if not free & (1 << (N*p[0] + p[1])):
            return None
        for q in points:
            free &= ~line(p, q)
        points.append(p)
    return free

def holes(mask):
    return [divmod(i, N) for i in range(N*N) if mask >> i & 1]

def search():
    # Two eight-point orbits and one diagonal four-point orbit.
    rings = [orbit(x,y) for x,y in combinations(range(11), 2)]
    diagonals = [orbit(x,x) for x in range(11)]
    legal = attempted = 0
    for a,b in combinations(rings,2):
        seed = a | b
        free = extend([], ALL, seed)
        if free is None:
            continue
        for c in diagonals:
            attempted += 1
            left = extend(seed, free, c)
            if left is None:
                continue
            legal += 1
            if left.bit_count() > 10:
                continue
            core = seed | c
            cells = holes(left)
            for k in range(4):
                options = [t for t in combinations(cells, k) if extend(core, left, t) == 0]
                if options:
                    print("Core:", sorted(core))
                    print("Free:", cells)
                    print("Minimal completions:", options)
                    print("Legal cores inspected:", legal)
                    return
    raise RuntimeError("No solution")

if __name__ == "__main__":
    search()
