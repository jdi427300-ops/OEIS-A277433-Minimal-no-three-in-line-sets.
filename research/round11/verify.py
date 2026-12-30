"""Integer proof for a 12-point saturated set with one fixed point."""
import json
from math import gcd
from itertools import combinations
from pathlib import Path
def require(cond):
    if not cond: raise ValueError("invalid certificate")

def direction(i,j):
    a=i//26-j//26
    b=i%26-j%26
    g=gcd(a,b)
    if a<0 or a==0 and b<0:g=-g
    return a//g,b//g

def check(data,depth,b):
    H=26*depth+b
    require(data['H']==H)
    w=data['w']
    t=data['t']
    extra={(i,a,d):v for i,a,d,v in data['extra']}
    rays={(a,d):v for a,d,v in data['rays']}
    require(len(t)==len(w)==676)
    require(all(type(i)==int and i>=0 for i in w+list(rays.values())))
    require(all(type(i)==int for i in t+list(extra.values())))
    # At depth 0 or 1 we assume the anchor is the unique exterior point.
    U=[i for i in range(676) if i!=H and min(i//26,25-i//26,i%26,25-i%26)>=max(2,depth)]
    dirs={p:direction(p,H) for p in U}
    sums={}
    for i in range(676):
        if i==H:continue
        a=direction(i,H)
        sums[a]=sums.get(a,w[H])+w[i]
    stars={p:{} for p in U}
    gap=0
    for p,q in combinations(U,2):
        if dirs[p]==dirs[q]:continue
        a,d=direction(p,q)
        x,y=divmod(p,26)
        while 0<=x-a<26 and 0<=y-d<26:
            x-=a;y-=d
        weight=0
        while 0<=x<26 and 0<=y<26:
            weight+=w[26*x+y]
            x+=a;y+=d
        for h in (p,q):
            stars[h][a,d]=t[h]+extra.get((h,a,d),0)
        gap=max(gap,weight-stars[p][a,d]-stars[q][a,d])
    require(all(len(v)>=10 for v in stars.values()))
    B=max(sums[dirs[p]]-10*w[p]+sum(sorted(stars[p].values(),reverse=True)[:10])-rays.get(dirs[p],0) for p in U)
    cost=11*B+sum(rays.values())+55*gap-10*w[H]
    require(cost<sum(w))
    return cost,sum(w),gap

def run():
    import csv
    base=Path(__file__).resolve().parent
    certs=json.loads((base/'certificates.json').read_text(encoding='utf8'))
    with (base/'checks.csv').open(encoding='ascii',newline='') as stream:
        expected=list(csv.reader(stream))[1:]
    cases=[(d,b) for d in range(11) for b in range(d,13)]
    require(len(cases)==len(expected)==len(certs)==88)
    for (d,b),row in zip(cases,expected):
        cost,target,gap=check(certs[f'{d},{b}'],d,b)
        require(list(map(int,row))==[d,b,cost,target,gap,target-cost])
    # A set with minimum depth at least 11 uses at most four rows.
    require(2*(26-2*11)<12)
    print('PASS: 88 anchor cases. Any saturated 12-point set has at least two points outside [2,23]^2.')

if __name__=='__main__':run()

