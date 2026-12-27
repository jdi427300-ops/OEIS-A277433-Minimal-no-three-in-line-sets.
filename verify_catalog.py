"""Verify all twelve 22-point witnesses and their distinct square-symmetry orbits."""
from itertools import combinations, product
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parent
def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))

def orbit(P):
    return {tuple(sorted((25-x if a else x, 25-y if b else y)
                         for x,y in ((v,u) if swap else (u,v) for u,v in P)))
            for a,b,swap in product((False,True),repeat=3)}

def points(row):
    return tuple(sorted(map(tuple,row["points"])))

def col(a,b,c):
    return (a[0]-c[0])*(b[1]-c[1]) == (a[1]-c[1])*(b[0]-c[0])

def check(P):
    if len(P)!=22 or len(set(P))!=22 or not all(type(x) is int and 0<=x<26 for p in P for x in p):
        raise ValueError("Expected 22 distinct grid points")
    if any(col(*t) for t in combinations(P,3)):
        raise ValueError("Collinear triple")
    for r in product(range(26),repeat=2):
        if r not in P and not any(col(a,b,r) for a,b in combinations(P,2)):
            raise ValueError(f"Unblocked vacancy {r}")

def build():
    out=[]
    for n in [6,7]:
        rows=read(f"research/round{n}/examples.json")
        for i,row in enumerate(rows):
            P=points(row)
            if len(P)!=22:continue
            O=orbit(P)
            if any(points(r) in O for r in out):continue
            out.append(dict(id=len(out)+1,source=f"round{n}",example_index=i,orbit_size=len(O),points=P))
    return json.loads(json.dumps(out))

if __name__=="__main__":
    items=build()
    if len(items)!=12 or points(items[0])!=points(read("upper/points.json")):
        raise ValueError("Unexpected classes or published witness")
    keys=set()
    for item in items:
        P=points(item)
        check(P)
        keys.add(min(orbit(P)))
    if len(keys)!=12:raise ValueError("Equivalent configurations")
    for file,key in [("research/round6/solutions.json","saturated"),("research/round7/family.json","layouts")]:
        expected={min(orbit(points(row))) for row in read(file)[key] if len(row["points"])==22}
        source=file.split("/")[1]
        if expected!={min(orbit(points(t))) for t in items if t["source"]==source}:
            raise ValueError("Missing or unexpected class in "+source)
    if "--write" in sys.argv:
        (ROOT/"catalog.json").write_text("[\n"+",\n".join(json.dumps(r) for r in items)+"\n]\n",encoding="utf-8",newline="\n")
    if read("catalog.json")!=items:raise ValueError("Catalog differs from recorded coordinates")
    print("PASS. 12 distinct classes, 18,480 triples and 7,848 vacant sites checked.")

