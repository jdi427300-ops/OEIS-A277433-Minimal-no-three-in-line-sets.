"""Independent determinant checks, orbit classification, and log consistency."""
from pathlib import Path
from itertools import combinations,product
from collections import Counter
from math import gcd
import re,sys,json
def core(P):
    return { (x,y) for x,y in P if {(y,x),(25-x,25-y),(25-y,25-x)} <= P }
def canonical(P):
    return min(tuple(sorted((25-x if a else x,25-y if b else y)
                            for x,y in ((v,u) if c else (u,v) for u,v in P)))
               for a,b,c in product(range(2),repeat=3))
def holes(P):
    assert 2<=len(P)<=23 and all(0<=x<26 and 0<=y<26 for x,y in P)
    lines=set()
    for (x,y),(u,v) in combinations(sorted(P),2):
        a,b=v-y,x-u
        d=gcd(a,b)
        lines.add((a//d,b//d,(a*x+b*y)//d))
    assert len(lines)==len(P)*(len(P)-1)//2
    return {(x,y) for x,y in product(range(26),repeat=2) if all(a*x+b*y!=c for a,b,c in lines)}
def sym(P):
    return [j for j,T in enumerate(transforms(P)) if T==P]
def transforms(P):
    return [{(25-x if a else x,25-y if b else y) for x,y in ((v,u) if c else (u,v) for u,v in P)} for a,b,c in product(range(2),repeat=3)]

