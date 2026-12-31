"""Second certificate checker using integer equations and NumPy."""
from pathlib import Path
import numpy as np
from itertools import combinations
from collections import defaultdict
from math import gcd
from audit import require,ROOT

def check(n,k):
    G=n*n
    d=ROOT/str(n)
    ids=range(G)
    def images(p):
        x,y=divmod(p,n)
        for _ in range(4):
            yield n*x+y
            yield n*y+x
            x,y=y,n-1-x
    def depths(p):
        x,y=divmod(p,n)
        return min(x,y,n-1-x,n-1-y)
    rings=np.array(list(map(depths,ids)))
    edge=np.flatnonzero(rings==0).tolist()
    singles={p for p in ids if k<=2*(n-2*rings[p])}
    pairs=set(combinations(edge,2))
    D=defaultdict(set)
    for a,b in combinations(ids,2):
        x,y=divmod(a,n)
        u,v=divmod(b,n)
        g=gcd(u-x,v-y)
        A,B=(v-y)//g,(x-u)//g
        D[A,B,A*x+B*y].update((a,b))
    through=np.full((G,G),len(D),dtype=int)
    stars=[[] for _ in ids]
    flat=[];offsets=[]
    for i,S in enumerate(D.values()):
        offsets.append(len(flat))
        flat.extend(S)
        for a in S:
            stars[a].append(i)
            for b in S:
                if a!=b:through[a,b]=i
    flat=np.array(flat)
    pad=max(map(len,stars))
    stars=np.array([r+[len(D)]*(pad-len(r)) for r in stars])
    expected=(d/'checks.csv').read_text().splitlines()
    rows=(d/'rows.txt').read_text().splitlines()
    require(len(expected)==len(rows),n)
    for i,row in enumerate(rows,1):
        a,b,*weights=map(int,row.split())
        require(len(weights)==G and min(weights)>=0 and max(weights)<=10**9,n)
        R=[a]
        if b<0:
            require(b==-1 and a in singles,a)
            singles.difference_update(images(a))
            U=(rings>=max(1,rings[a]))
        else:
            R.append(b)
            require((a,b) in pairs,(a,b))
            for u,v in zip(images(a),images(b)):pairs.discard(tuple(sorted((u,v))))
            U=(through[a]!=through[a,b])
        U[R]=False
        w=np.array(weights,dtype=np.int64)
        mass=np.r_[np.add.reduceat(w[flat],offsets),np.int64(0)]
        avail=np.r_[np.add.reduceat(U[flat].astype('int64'),offsets)>=2,False]
        avail[stars[R]]=False
        m=k-len(R)
        cap=np.where(avail,mass,0)[stars[U]]
        score=np.partition(cap,1-m,axis=1)[:,1-m:].sum(axis=1)
        score+=2*mass[through[R][:,U]].sum(axis=0)-2*(k-2)*w[U]
        bound=sum(sorted(score.tolist())[-m:])-2*(k-2)*sum(weights[x] for x in R)
        if len(R)==2:bound+=2*int(mass[through[a,b]])
        gap=2*sum(weights)-bound
        require(gap>0 and expected[i-1]==','.join(map(str,[i,a,b,U.sum(),bound,2*sum(weights),gap])),(n,i))
    require(not pairs and not singles,'missed orbit')
    print(n,len(D),len(rows),'PASS',flush=True)
if __name__=='__main__':
    for n,k in [(14,8),(17,9),(23,11),(27,12)]:check(n,k)

