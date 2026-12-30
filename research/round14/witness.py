"""Check the second 22-point configuration of the earlier catalog."""
from itertools import combinations,product
from pathlib import Path
import json
S = [tuple(p) for p in json.loads(Path(__file__).with_name('example.json').read_text())]
G = set(product(range(26),repeat=2))
def aligned(p,q,r):
    x,y=p
    a,b=q
    u,v=r
    return (a-x)*(v-y)==(b-y)*(u-x)
if len(S)!=22 or len(set(S))!=22 or not set(S)<=G:
    raise ValueError('invalid coordinates')
if any(aligned(*z) for z in combinations(S,3)):
    raise ValueError('three collinear')
for site in G-set(S):
    if not any(aligned(p,q,site) for p,q in combinations(S,2)):
        raise ValueError(site)
outside = [(x,y) for x,y in S if not(5<=x<=20 and 5<=y<=20)]
if len(outside)!=1: raise ValueError('unexpected count')
print('PASS: 22 points, 654 vacancies covered, one site outside the central 16 by 16:',outside)
