"""Verify the 27x27 certificate by primitive lattice steps. No search or dependencies."""
from pathlib import Path
import csv, json, re
from itertools import combinations, product
from collections import Counter
from math import gcd
root=Path(__file__).resolve().parent
def read(f):
    return (root/f).read_text(encoding='utf-8-sig')
def check(condition,detail):
    if not condition: raise ValueError(detail)
P=list(map(tuple,json.loads(read('points.json'))))
G=set(product(range(27),repeat=2))
S=set(P)
check(len(S)==len(P)==23 and S<=G and all(type(c)==int for p in P for c in p),'coordinates')
lean=read('Grid27.lean').split('def points : List Point :=')[1].split('set_option')[0]
check(P==[tuple(map(int,m)) for m in re.findall(r'\((\d+),(\d+)\)',lean)],'Lean')
check([list(p) for p in P]==json.loads(read('board.html').split('P=')[1].split(', get=')[0]),'board')
check(json.loads(read('ideas/solutions.json'))==[json.loads(read('points.json'))],'solution copy')
hits={p:set() for p in G-S}
for a,b in combinations(P,2):
    dx,dy=b[0]-a[0],b[1]-a[1]
    g=gcd(dx,dy)
    dx//=g
    dy//=g
    for i in range(-26,27):
        q=a[0]+i*dx,a[1]+i*dy
        if q not in G or q in (a,b):continue
        check(q not in S,('collinear triple',a,b,q))
        hits[q].add(frozenset((a,b)))
seen=set()
for row in list(csv.reader(read("witnesses.csv").splitlines()))[1:]:
    x,y,a,b,c,d=map(int,row)
    q=x,y
    check(q not in seen and q in hits and frozenset(((a,b),(c,d))) in hits[q],row)
    seen.add(q)
check(seen==G-S and len(seen)==706,'missing vacancy')
print('PASS. 23 points, 253 pair lines, no third selected point, 706 verified witnesses.')
print('Vacancies by number of covering lines',sorted(Counter(map(len,hits.values())).items()))
print('Total incidences',sum(map(len,hits.values())))
