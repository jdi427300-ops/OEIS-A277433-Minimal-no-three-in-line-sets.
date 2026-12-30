"""Integer-only certificate that A277433(26) >= 12. No optimizer needed."""
import json
from collections import defaultdict
from itertools import combinations, product
from math import gcd
from pathlib import Path

DATA = json.loads(Path(__file__).with_name('weights.json').read_text())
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
    lines = all_lines()
    print('Points, lines:',len(POINTS),len(lines))
    additions = {(x,y,a,b):r for x,y,a,b,r in DATA['extra']}
    for case in ('small','few_axes','full_axes'):
        values = DATA[case]
        w = {p:values[index(p)] for p in POINTS}
        axis,diag = (0,0) if case=='small' else values[91:93]
        if any(type(n)!=int or n<0 for n in [*w.values(),axis,diag]):
            raise ValueError('Weights and discounts must be nonnegative integers')
        costs = {p:[] for p in POINTS}
        for (a,b,_),L in lines.items():
            unit = not a or not b
            discount = axis if unit else diag if abs(a)==abs(b) else 0
            loss = 0
            if case=='full_axes' and unit:
                loss = sum(sorted(w[p] for p in L)[:3])
            required = 2*sum(w[p] for p in L)-2*discount-loss
            if case=='full_axes':
                prices = {p:DATA['threshold'][index(p)]+additions.get(key(p,(a,b)),0)
                          for p in L}
                # Uniformly absorb any rounding deficit. Test the worst pair.
                delta = max(0,(required-sum(sorted(prices.values())[:2])+1)//2)
                prices = {p:r+delta for p,r in prices.items()}
            else:
                prices = {p:required//2 for p in L}
            if any(type(v)!=int for v in prices.values()) or sum(sorted(prices.values())[:2])<required:
                raise ValueError('Invalid incidence prices')
            for p,v in prices.items():
                costs[p].append(v)
        for arr in costs.values():
            arr.sort(reverse=True)
        for k in (range(2,11) if case=='small' else [11]):
            peak = max(sum(costs[p][:k-1])-2*(k-2)*w[p] for p in POINTS)
            budget = k*peak+2*((9 if case=='few_axes' else 10)*axis+10*diag)
            target = 2*sum(w.values())
            print(case,k,peak,budget,'<',target)
            if budget>=target:
                raise ValueError('Insufficient separation')
    print('PASS: no saturated set in general position of size 0 through 11')

if __name__=='__main__':
    verify()
