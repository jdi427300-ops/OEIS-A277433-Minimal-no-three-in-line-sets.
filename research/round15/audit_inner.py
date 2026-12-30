"""Cross-check the anchored 13-point contradictions using NumPy integer arrays."""
from pathlib import Path
from itertools import combinations
from math import gcd
import sys
import numpy as np

def check(ok, detail):
    if not ok:
        raise ValueError(detail)

def index_lines():
    # Generate an integer equation for the line of every unordered pair.
    L = np.full((676,676), -1, dtype=np.int32)
    groups = {}
    lines = []
    for i,j in combinations(range(676),2):
        x,y = divmod(i,26)
        u,v = divmod(j,26)
        g = gcd(y-v,x-u)
        a,b = (v-y)//g,(x-u)//g
        name = (a,b,a*x+b*y)
        if name not in groups:
            groups[name] = len(lines)
            lines.append(set())
        r = groups[name]
        lines[r].update((i,j))
        L[i,j] = L[j,i] = r
    check(len(lines)==104374, 'line count')
    index = np.array([p for pts in lines for p in pts],dtype=np.int32)
    starts = np.cumsum([0]+[len(r) for r in lines[:-1]])
    return L,index,starts

def images(i):
    x,y=divmod(i,26)
    return [26*a+b for u,v in ((x,y),(y,x)) for a in (u,25-u) for b in (v,25-v)]
def main(path):
    L,index,starts=index_lines()
    universe=set(range(676))
    four={p for p in universe if not(4<=p//26<=21 and 4<=p%26<=21)}
    five={p for p in universe if not(5<=p//26<=20 and 5<=p%26<=20)}
    R={p for p in four if 3<=p//26<=22 and 3<=p%26<=22}
    def rank(i):
        return max(min(i//26,25-i//26),min(i%26,25-i%26))
    missing=set(combinations(sorted(R),2))
    check(len(missing)==2850 and len(four)==352,'ring sizes')
    active=None
    blocks=0
    smallest=10**15
    with path.open(encoding='ascii') as source:
        for n,row in enumerate(source,1):
            h,k,t,*raw=map(int,row.split())
            if active is None:
                check((h,k) in missing,'redundant pair')
                active=(h,k)
                V=(universe-four)|{p for p in R if rank(p)>=max(rank(h),rank(k))}
                V={p for p in V if p!=h and L[h,p]!=L[h,k]}
            if t==-2:
                check((h,k)==active and not raw and not (V&R),'not exhausted')
                orbit={tuple(sorted(z)) for z in zip(images(h),images(k))}
                check(orbit<=missing,'orbit')
                missing-=orbit
                active=None
                blocks+=1
                print(n,h,k,t,0,0,0,0,sep=',')
                continue
            check(active==(h,k) and (t==-1 or t in V),n)
            F=[h,k] if t==-1 else [h,k,t]
            U=np.array(sorted(p for p in V if p!=t and (t==-1 or
                (L[t,p]!=L[t,h] and L[t,p]!=L[t,k]))))
            m=13-len(F)
            check(len(U)>=m and len(raw)==676 and 0<=min(raw) and max(raw)<=10**9,n)
            weights=np.array(raw,dtype=np.int64)
            mass=np.r_[np.add.reduceat(weights[index],starts),np.int64(0)]
            ids=L[U[:,None],U]
            scores=-22*weights[U]
            for anchor in F:
                mixed=L[anchor,U]
                scores+=2*mass[mixed]
                ids[ids==mixed[:,None]]=-1
            ids.sort(axis=1)
            ids[:,:-1][ids[:,:-1]==ids[:,1:]]=-1
            scores+=np.partition(mass[ids],1-m,axis=1)[:,1-m:].sum(axis=1)
            upper=int(np.sort(scores)[-m:].sum())-22*sum(raw[p] for p in F)
            upper+=2*sum(int(mass[L[i,j]]) for i,j in combinations(F,2))
            target=2*sum(raw)
            check(upper<target,(n,upper,target))
            smallest=min(smallest,target-upper)
            print(n,h,k,t,len(U),upper,target,target-upper,sep=',')
            if t==-1:
                orbit={tuple(sorted(z)) for z in zip(images(h),images(k))}
                check(orbit<=missing,'orbit')
                missing-=orbit
                active=None
                blocks+=1
            else: V.remove(t)
    check(active is None and not missing,'incomplete')
    print('PASS',n,blocks,smallest,file=sys.stderr)
if __name__=='__main__':
    main(Path(__file__).with_name('inner.txt'))
