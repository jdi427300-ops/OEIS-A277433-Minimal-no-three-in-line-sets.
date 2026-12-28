"""Integer-only certificate that directional constraints on a 12-point solution. No optimizer needed."""
import json
from collections import defaultdict
from itertools import combinations, product
from math import gcd
from pathlib import Path


POINTS = list(product(range(26), repeat=2))

def index(p):
    x,y = p
    i,j = sorted((min(x,25-x), min(y,25-y)))
    return j*(j+1)//2+i

def key(p, direction):
    # This is only a compression rule. Every actual incidence is tested below.
    x,y = p
    a,b = direction
    if x > 12:
        x,a = 25-x,-a
    if y > 12:
        y,b = 25-y,-b
    if x > y:
        x,y,a,b = y,x,b,a
    if a < 0 or (a == 0 and b < 0):
        a,b = -a,-b
    if x == y and abs(a)>abs(b):
        a,b = abs(b),a if b>=0 else -a
    return x,y,a,b

def all_lines():
    lines = defaultdict(set)
    for (x,y),(u,v) in combinations(POINTS,2):
        d = gcd(u-x,v-y)
        a,b = (u-x)//d,(v-y)//d
        line = lines[a,b,b*x-a*y]
        line.add((x,y))
        line.add((u,v))
    return lines


def verify():
    lines=all_lines()
    for m in [11]:
        filename=Path(__file__).with_name('sum.json')
        if not filename.exists():
            raise FileNotFoundError(filename)
        data=json.loads(filename.read_text())
        weights=data['weights']
        if not all(type(i)==int and i>=0 for i in weights):
            raise ValueError()
        w={p:weights[index(p)] for p in POINTS}
        fees=dict(zip([(0,1),(1,1),(1,2),(1,3),(2,3)],weights[91:]))
        if weights[91]!=weights[92] or weights[93:]!=[0,0,0]:
            raise ValueError('Need equal discounts for the four principal directions')
        extra={(x,y,a,b):r for x,y,a,b,r in data['extra']}
        tolls={p:[] for p in POINTS}
        for (a,b,_),L in lines.items():
            fee=fees.get(tuple(sorted((abs(a),abs(b)))),0)
            required=2*(sum(w[p] for p in L)-fee)
            costs={p:data['threshold'][index(p)]+extra.get(key(p,(a,b)),0) for p in L}
            bump=max(0,(required-sum(sorted(costs.values())[:2])+1)//2)
            costs={p:r+bump for p,r in costs.items()}
            if not all(type(i)==int for i in costs.values()) or sum(sorted(costs.values())[:2])<required:
                raise ValueError()
            for p,r in costs.items():tolls[p].append(r)
        peak=max(sum(sorted(tolls[p],reverse=True)[:11])-20*w[p] for p in POINTS)
        rhs=6*peak+sum(i*j for i,j in zip([m,11-m,24,24,24],weights[91:]))
        print("11 combined lines, peak, discount, bound, target:", peak,weights[91],rhs,sum(w.values()))
        if rhs>=sum(w.values()):
            raise ValueError('no proof')
if __name__=='__main__':verify()
