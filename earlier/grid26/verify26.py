"""Check a(26) <= 23 using integer determinants alone. No dependencies."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import csv

GRID = set(product(range(26), repeat=2))
CORE = (
    (6, 10), (6, 11), (7, 8), (7, 13), (8, 7), (8, 14),
    (9, 9), (9, 12), (10, 6), (10, 15), (11, 6), (11, 15),
    (12, 9), (12, 12), (13, 7), (13, 14), (14, 8), (14, 13),
    (15, 10), (15, 11),
)
EXTRA = ((1, 23), (19, 22), (22, 19))
POINTS = tuple(sorted(CORE + EXTRA))


def collinear(p, q, r):
    x, y = p
    u, v = q
    s, t = r
    return (u-x)*(t-y) == (v-y)*(s-x)


def check(points):
    if len(set(points)) != len(points) or not set(points) <= GRID:
        raise ValueError("Duplicate or out-of-bounds point")
    for triple in combinations(points, 3):
        if collinear(*triple):
            raise ValueError(f"Collinear triple {triple}")
    pairs = list(combinations(points, 2))
    return {r: [(p, q) for p, q in pairs if collinear(p, q, r)]
            for r in sorted(GRID.difference(points))}


def verify():
    if len(POINTS) != 23:
        raise ValueError("Wrong cardinality")
    hits = check(POINTS)
    for r, pairs in hits.items():
        if not pairs:
            raise ValueError(f"Unblocked point {r}")
    print("PASS: 23 distinct points, 1771 noncollinear triples, 653 blocked vacancies")
    print("Number of witnessing pairs -> vacancies:", dict(sorted(Counter(map(len, hits.values())).items())))
    with Path(__file__).with_name("witnesses.csv").open(encoding="ascii") as file:
        rows = list(csv.DictReader(file))
    if len(rows) != len(hits):
        raise ValueError("Wrong certificate length")
    for row, r in zip(rows, hits):
        x, y, a, b, c, d = map(int, row.values())
        if (x, y) != r or ((a, b), (c, d)) not in hits[r]:
            raise ValueError(f"Bad certificate at {r}")
    print("PASS: every row of witnesses.csv")


if __name__ == "__main__":
    verify()
