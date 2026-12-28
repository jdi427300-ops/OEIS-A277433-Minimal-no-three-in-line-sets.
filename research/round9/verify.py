"""Check necessary conditions for a 12-point saturated set. Standard library only."""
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



# (name, upper bound for axial count, upper bound for diagonal count,
#  width of outer frame, upper bound on its population, correction)
# net: exactly 11 axial lines. box: exactly 12 axial lines.
cases = [
    ('net11-1',11,1,0,0,'net'),
    ('box-0-12-1',12,1,0,0,'box'),
    ('boxedge-4-12-2',12,2,3,4,'box'),
    ('plain-0-5-7',5,7,0,0,'none'),
    ('plain-0-4-9',4,9,0,0,'none'),
]
for width,cap in [(5,1),(6,2),(8,3),(9,5),(10,6),(11,6),(12,7)]:
    cases.append((f'b{width}_13-{cap}-12-12',12,12,width,cap,'none'))

peel=[(4,4),(4,11),(5,5),(5,8),(5,10),(5,11),(5,12)]
for i,j in peel:cases.append((f'remove{i}_{j}',12,12,(i,j),1,'remove'))
cases.append(('stop',12,12,0,0,'stop'))

# With equal fees the combined cap m+d <= 12 is encoded as (12,0).
diag_peel=[(i,i) for i in [12,11,10,9,7,5,4,3,2]]+[(0,5),(0,10)]
for i,j in diag_peel:
    cases.append((f'count{i}_{j}',12,0,(i,j),1,'count'))

def require(ok):
    if not ok: raise ValueError("certificate failed")

def run():
    data=json.loads(Path(__file__).with_name('prices.json').read_text())
    pts=POINTS
    types=[index(p) for p in pts]
    directions=[(0,1),(1,1),(1,2),(1,3),(2,3)]
    table=[]
    for (a,b,_),L in all_lines().items():
        slope=tuple(sorted((abs(a),abs(b))))
        j=directions.index(slope) if slope in directions else 5
        ids=[26*x+y for x,y in L]
        lookups=[key(pts[i],(a,b)) for i in ids]
        table.append((j,ids,lookups))
    print('points',len(pts),'lines',len(table))
    require(len(table)==104374)
    forbidden=set()
    removed_count=set()
    for name,m,d,width,cap,kind in cases:
        cert=data[name]
        require(all(len(cert[k])==91 for k in ['w','z','threshold']))
        w,z,theta=([cert[k][t] for t in types] for k in ('w','z','threshold'))
        fees=cert['fees']+[0]
        extra={(x,y,a,b):r for x,y,a,b,r in cert['extra']}
        require(len(fees)==6 and all(type(i)==int and i>=0 for i in w+fees) and all(type(i)==int for i in z))
        require(all(type(i)==int for i in theta+list(extra.values())))
        active=[True]*676
        if kind in ('remove','stop'):
            active=[min(x,y,25-x,25-y)>=4 and t not in forbidden for (x,y),t in zip(pts,types)]
        if kind=='remove':
            flag=[int(t==index(width)) for t in types]
            require(all(v<=0 for v in z))
            forbidden.add(index(width))
        elif kind=='count':
            active=[t not in removed_count for t in types]
            flag=[int(t==index(width)) for t in types]
            require(all(v<=0 for v in z) and fees[0]==fees[1])
            removed_count.add(index(width))
        else:
            require(all(v>=0 for v in z))
            flag=[int(min(x,y,25-x,25-y)<width) for x,y in pts]
        stars=[[] for p in pts]
        gap=0
        for j,L,keys in table:
            c=[theta[i]+extra.get(k,0) for i,k in zip(L,keys)]
            if sum(active[i] for i in L)<2:continue
            for i,r in zip(L,c):
                if active[i]:stars[i].append(r)
            target=4*(sum(w[i] for i in L)-fees[j])
            for b,i in enumerate(L):
                if not active[i]:continue
                for a in range(b):
                    h=L[a]
                    if not active[h]:continue
                    rhs=target
                    if kind=='net' and j==0:
                        rhs-=2*sum(sorted(w[v] for v in L if v!=i and v!=h)[:3])
                    if kind=='box':
                        rhs-=w[i//26*26+h%26]+w[h//26*26+i%26]
                    cost=2*(c[a]+c[b]+z[i]*flag[h]+z[h]*flag[i])
                    gap=max(gap,rhs-cost)
        require(all(len(stars[i])>=11 for i in range(676) if active[i]))
        coeff=37 if kind=='box' else 40
        peak=max(2*(sum(sorted(stars[i],reverse=True)[:11])+z[i]*(cap-flag[i]))-coeff*w[i] for i in range(676) if active[i])
        budget=12*peak+4*sum(r*s for r,s in zip(fees,[m,d,24,24,24]))+66*gap
        total=4*sum(w)
        print(name,'gap',gap,'budget',budget,'target',total,'margin',total-budget,flush=True)
        require(budget<total)
    count=sum(t in removed_count for t in types)
    require(count==52)
    print('Forbidden positions for m+d=12:',count)
    print('All integer inequalities verified.')
if __name__=='__main__':run()

