from itertools import combinations,product
from collections import Counter
from pathlib import Path
import json,csv,re
def col(a,b,p):
    return (p[0]-a[0])*(b[1]-a[1])==(p[1]-a[1])*(b[0]-a[0])
def verify(n,P):
    G=set(product(range(n),repeat=2))
    if not set(P)<=G or len(set(P))!=len(P):raise ValueError('invalid points')
    t=0
    for a,b,c in combinations(P,3):
        if col(a,b,c):raise ValueError((a,b,c))
        t+=1
    H=[];W=[];hist=Counter()
    for p in sorted(G-set(P)):
        pairs=[(a,b) for a,b in combinations(P,2) if col(a,b,p)]
        hist[len(pairs)]+=1
        if not pairs:H.append(p)
        else:
            a,b=pairs[0]
            W.append([*p,*a,*b])
    print(n,len(P),t,'noncollinear triples;',len(W),'blocked;',len(H),'holes',H,sorted(hist.items()))
    return H,W
if __name__=='__main__':
    n=13
    P=[tuple(p) for p in json.loads(Path('points.json').read_text(encoding='utf-8-sig'))]
    H,W=verify(n,P)
    if H or len(P)!=12:raise ValueError()
    with open('witnesses.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['x','y','ax','ay','bx','by']);w.writerows(W)

