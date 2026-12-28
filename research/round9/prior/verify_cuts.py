import json
from itertools import product
from math import gcd
from pathlib import Path
from collections import defaultdict
grid=list(product(range(26),repeat=2))
def idx(p):
    x,y=p
    a,b=sorted([min(x,25-x),min(y,25-y)])
    return b*(b+1)//2+a
def verify():
    slopes=[(0,1),(1,1),(1,2),(1,3),(2,3)]
    data=json.loads(Path(__file__).with_name('cuts.json').read_text())
    limits=[]
    for m,d,weights in data:
        if len(weights)!=96 or not all(type(i)==int and i>=0 for i in weights):
            raise ValueError('Weights must be nonnegative integers')
        cost=dict(zip(slopes,weights[91:]))
        w={p:weights[idx(p)] for p in grid}
        peak=0
        for x,y in grid:
            rays=defaultdict(int)
            for u,v in grid:
                a,b=u-x,v-y
                if not (a or b):continue
                g=gcd(a,b)*(1 if a>0 or a==0 and b>0 else -1)
                rays[a//g,b//g]+=w[u,v]
            scores=[t+w[x,y]-cost.get(tuple(sorted((abs(a),abs(b)))),0) for (a,b),t in rays.items()]
            peak=max(peak,sum(sorted(scores,reverse=True)[:11])-20*w[x,y])
        bound=6*peak+sum(i*j for i,j in zip([m,d,24,24,24],weights[91:]))
        target=sum(w.values())
        if bound>=target:raise ValueError((bound,target))
        print(m,d,bound,target)
        limits.append((m,d))
    print('Required minimum diagonal counts by axial count 0 through 12:')
    print([max([d+1 for m,d in limits if m>=a],default=0) for a in range(13)])
if __name__=='__main__':verify()
