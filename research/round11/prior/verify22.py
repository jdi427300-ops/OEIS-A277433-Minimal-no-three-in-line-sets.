"""Check a(26) <= 22 using integer determinants alone. No dependencies."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import csv
import json

GRID = set(product(range(26), repeat=2))
CORE = ((4,9),(5,5),(8,14),(9,4),(10,13),(10,14),(11,15),(11,17),(12,13),(12,15),
        (13,10),(13,12),(14,8),(14,10),(15,11),(15,12),(16,21),(17,11),(20,20),(21,16))
EXTRA = ((8,7),(17,18))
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
    if len(POINTS) != 22:
        raise ValueError("Wrong cardinality")
    data = json.loads(Path(__file__).with_name("points.json").read_text())
    for field, expected in (("core", CORE), ("extra", EXTRA), ("points", POINTS)):
        if sorted(map(tuple, data[field])) != sorted(expected):
            raise ValueError(f"Coordinate mismatch in {field}")
    hits = check(POINTS)
    for r, pairs in hits.items():
        if not pairs:
            raise ValueError(f"Unblocked point {r}")
    print("PASS: 22 distinct points, 1540 noncollinear triples, 654 blocked vacancies")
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
