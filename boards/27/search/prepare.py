from itertools import product,combinations
import json
def holes(S):
    U=set(product(range(27),repeat=2))-S
    for (x,y),(u,v) in combinations(S,2):
        U={ (a,b) for a,b in U if (a-x)*(v-y)!=(b-y)*(u-x)}
    return U
d={}
for row in json.load(open('seeds26.json')):
    P=row['points']
    X,Y=zip(*P)
    for i,j in product(range(-min(X),27-max(X)), range(-min(Y),27-max(Y))):
        S={(x+i,y+j) for x,y in P}
        d[tuple(sorted(27*x+y for x,y in S))]=len(holes(S))
open('shifts.txt','w').writelines(' '.join(map(str,k))+'\n' for k in sorted(d,key=d.get))
print(len(d),min(d.values()))
