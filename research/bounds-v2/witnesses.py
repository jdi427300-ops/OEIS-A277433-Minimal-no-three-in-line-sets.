from audit import require,ROOT
from itertools import product,combinations
import json,csv,sys

def check(make=False):
    folder=ROOT/'14'
    S=[tuple(p) for p in json.loads((folder/'solutions.json').read_text())[0]]
    def det(a,b,c):
        return (a[0]-c[0])*(b[1]-c[1])-(a[1]-c[1])*(b[0]-c[0])
    triples=[abs(det(*t)) for t in combinations(S,3)]
    require(len(triples)==220 and min(triples)>0,'general position')
    rows=[]
    for p in product(range(14),repeat=2):
        if p in S: continue
        pairs=[(a,b) for a,b in combinations(S,2) if det(a,b,p)==0]
        require(pairs,p)
        a,b=pairs[0]
        rows.append([*p,*a,*b,len(pairs)])
    path=folder/'witnesses.csv'
    if make:
        with path.open('w',newline='') as f:
            w=csv.writer(f)
            w.writerow('x y ax ay bx by multiplicity'.split())
            w.writerows(rows)
    with path.open() as f:
        data=list(csv.reader(f))[1:]
    require(len(rows)==184 and rows==[list(map(int,r)) for r in data],path)
    print('14x14 PASS 220 triples, 184 witnesses,',sum(r[-1]==1 for r in rows),'uniquely covered')
if __name__=='__main__':
    check('--make' in sys.argv)

