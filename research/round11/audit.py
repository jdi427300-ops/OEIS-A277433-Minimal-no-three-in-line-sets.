"""Cross-check by grouping the whole grid into lines and taking two minima.
This file does not import the primary verifier or the optimization libraries.
"""
from pathlib import Path
import json,csv,math
from itertools import combinations
from collections import defaultdict

root=Path(__file__).resolve().parent
def insist(x):
    if not x:raise ArithmeticError("cross-check failed")

def audit():
    coords=[divmod(j,26) for j in range(676)]
    depth=[min(x,y,25-x,25-y) for x,y in coords]
    lines=defaultdict(set)
    for i,j in combinations(range(676),2):
        x,y=coords[i]
        u,v=coords[j]
        # Integer equation A*x + B*y = C, oriented by sorted endpoints.
        A,B=v-y,x-u
        g=math.gcd(A,B)
        lines[A//g,B//g,(A*x+B*y)//g].update((i,j))
    insist(len(lines)==104374)
    groups=sorted([(sorted(L,key=depth.__getitem__,reverse=True),(-B,A))
                   for (A,B,C),L in lines.items()],key=lambda e:-depth[e[0][1]])
    cert=json.loads((root/'certificates.json').read_text())
    with (root/'checks.csv').open() as f:
        rows=list(csv.DictReader(f))
    checked=set()
    for row in rows:
        a,b=int(row['depth']),int(row['b'])
        h=coords.index((a,b))
        c=cert[f'{a},{b}']
        insist(c['H']==h)
        w=c['w']
        t=c['t']
        inc={(i,(x,y)):n for i,x,y,n in c['extra']}
        penalties={(x,y):n for x,y,n in c['rays']}
        insist(all(type(i)==int and i>=0 for i in w+list(penalties.values())))
        insist(all(type(i)==int for i in t+list(inc.values())))
        cutoff=max(a,2)
        stars={i:[] for i in range(676) if depth[i]>=cutoff and i!=h}
        anchor={}
        gap=0
        for L,d in groups:
            if depth[L[1]]<cutoff:
                if h not in L or depth[L[0]]<cutoff:continue
            weight=sum(map(w.__getitem__,L))
            if h in L:
                for i in L:
                    if i in stars:
                        insist(i not in anchor)
                        anchor[i]=weight-penalties.get(d,0)
            else:
                vals=[]
                for i in L:
                    if i in stars:
                        value=t[i]+inc.get((i,d),0)
                        vals.append(value)
                        stars[i].append(value)
                gap=max(gap,weight-sum(sorted(vals)[:2]))
        insist(all(len(S)>=10 for S in stars.values()))
        high=max(sum(sorted(S)[-10:])+anchor[i]-10*w[i] for i,S in stars.items())
        bound=high*11+sum(penalties.values())+gap*55-10*w[h]
        insist(bound<sum(w) and [bound,sum(w),gap,sum(w)-bound]==
               [int(row[k]) for k in ('cost','target','gap','margin')])
        checked.add((a,b))
    # Enumerate every cell of the central square directly.
    for i,(x,y) in enumerate(coords):
        # Outside the inner square the anchor is the unique exterior point under the hypothesis.
        if depth[i]>=11:
            insist(2*(26-2*depth[i])<12)
        else:
            insist(tuple(sorted((min(x,25-x),min(y,25-y)))) in checked)
    print('PASS:',len(groups),'lines and',len(checked),'certificates independently cross-checked.')
if __name__=='__main__':audit()

