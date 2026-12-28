"""Small independent checks for the two tables in the article. Run with Python 3.10+."""
from pathlib import Path
from math import gcd
from itertools import combinations, product
from collections import Counter
import json

def check(ok):
    if not ok: raise ValueError("certificate mismatch")

points = list(map(tuple,json.loads(Path("points.json").read_text(encoding="utf-8-sig"))))
S = dict(zip("ABCDEFGHIJKL",points,strict=True))
V = set(points)
check(len(V)==12 and V=={(y,x) for x,y in V})
def direction(p,q):
    a,b = q[0]-p[0],q[1]-p[1]
    t = gcd(a,b)*(-1 if a<0 or (a==0 and b<0) else 1)
    return a//t,b//t

def slope(d):
    x,y=d
    return "inf" if not x else str(y) if x==1 else f"{y}/{x}"

T=[1,3,4,6,7,9,10,12]
witnesses=[
    "BF AE BE EH EI EG EF",
    "DG CH DH CD BE AE",
    "BD DJ DH AD BE",
    "BD DJ EJ EH",
    "HK DJ JL",
    "FG DJ",
    "EJ",
    ""
]
def verify():
    for a,p in S.items():
        dirs = [direction(p,q) for q in points if p!=q]
        check(len(set(dirs))==11)
        if a in "ABCDEHJ": print(a,*map(slope,dirs))
    G=set(product(range(13),repeat=2))
    check(V<=G)
    for i in (0,2,5,8,11):
        check(sum(x==i for x,y in V)==2)
    check(S["A"]==(0,0) and S["C"]==(1,1))
    left={(x,y) for x,y in G-V if x in T and y in T and x!=y}
    check(len(left)==56)
    for i,row in enumerate(witnesses):
        for y,(a,b) in zip(T[i+1:],row.split(),strict=True):
            x=T[i]
            check(direction(S[a],S[b])==direction(S[a],(x,y)))
            left.remove((x,y))
            left.remove((y,x))
    check(not left)
    print("PASS. Distinct directions, rows and columns, diagonal and 28 reflected witnesses.")
    lines=set()
    for p,q in combinations(G,2):
        a,b=direction(p,q)
        lines.add((a,b,p[0]*b-p[1]*a))
    dist=Counter(sum(x*b-y*a==c for x,y in G) for a,b,c in lines)
    check(sum(v for k,v in dist.items() if k>=8)==48)
    print("Line counts by length",sorted(dist.items()))
if __name__=="__main__": verify()
