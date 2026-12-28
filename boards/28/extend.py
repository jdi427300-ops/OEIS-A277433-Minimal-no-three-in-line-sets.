from itertools import product,combinations
import json
from pathlib import Path
N=28
def free(S):
    U=set(product(range(N),repeat=2))-S
    for (x,y),(u,v) in combinations(S,2):
        U={ (a,b) for a,b in U if (a-x)*(v-y)!=(b-y)*(u-x)}
    return U
def update(S,U,q):
    a,b=q
    return {(x,y) for x,y in U if all((x-a)*(v-b)!=(y-b)*(u-a) for u,v in S)}
best={22:999,23:999,24:999}
def go(S,U):
    k=len(S)
    if len(U)<best[k]:
        best[k]=len(U)
        print(k,len(U),sorted(S))
        Path('near%d.json'%k).write_text(json.dumps(sorted(S)))
    if k<24:
        for q in sorted(U):go(S|{q},update(S,U,q))
for row in json.loads(Path('seeds26.json').read_text(encoding='utf-8-sig')):
    X,Y=zip(*row['points'])
    for i,j in product(range(-min(X),N-max(X)),range(-min(Y),N-max(Y))):
        S={(x+i,y+j) for x,y in row['points']}
        U=free(S)
        if len(U)<=30:go(S,U)
print(best)
