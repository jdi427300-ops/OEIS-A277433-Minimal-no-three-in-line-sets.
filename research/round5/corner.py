"""Independent determinant checks, orbit classification, and log consistency."""
from pathlib import Path
from itertools import combinations,product
from collections import Counter
from math import gcd
import re,sys,json
def core(P):
    return { (x,y) for x,y in P if {(y,x),(25-x,25-y),(25-y,25-x)} <= P }
def canonical(P):
    return min(tuple(sorted((25-x if a else x,25-y if b else y)
                            for x,y in ((v,u) if c else (u,v) for u,v in P)))
               for a,b,c in product(range(2),repeat=3))
def holes(P):
    assert 2<=len(P)<=22 and all(0<=x<26 and 0<=y<26 for x,y in P)
    lines=set()
    for (x,y),(u,v) in combinations(sorted(P),2):
        a,b=v-y,x-u
        d=gcd(a,b)
        lines.add((a//d,b//d,(a*x+b*y)//d))
    assert len(lines)==len(P)*(len(P)-1)//2
    return {(x,y) for x,y in product(range(26),repeat=2) if all(a*x+b*y!=c for a,b,c in lines)}
def sym(P):
    return [j for j,T in enumerate(transforms(P)) if T==P]
def transforms(P):
    return [{(25-x if a else x,25-y if b else y) for x,y in ((v,u) if c else (u,v) for u,v in P)} for a,b,c in product(range(2),repeat=3)]
if __name__=='__main__':
    old=set(map(tuple,json.loads(Path("published.json").read_text())["points"]))
    P={divmod(i,26) for i in [0,162,164,214,222,273,274,301,303,325,327,348,350,372,374,401,402,434,453,460,484,485]}
    assert len(P)==22 and not holes(P)
    assert sym(P)==[0,1] and sym(old)==[0,6]
    assert canonical(P)!=canonical(old)
    print('corner',sorted(P),'symmetry',sym(P),'old',sym(old),'overlap',max(len(P&T) for T in transforms(old)))
    print('vacancies without corner', sorted(holes(P-{(0,0)})))
    print('leave one out', sorted((len(holes(P-{p})),p) for p in P))
    print('max invariant subsets', [len(P&T) for T in transforms(P)])
    pts=Path("Corner26.lean").read_text(encoding='utf8').split('def points :')[1].split('set_option')[0]
    assert sorted(P)==[(int(x),int(y)) for x,y in re.findall(r'\((\d+),(\d+)\)',pts)]
    import csv
    rows=[]
    for x,y in sorted(set(product(range(26),repeat=2))-P):
        w=[(a,b,c,d) for (a,b),(c,d) in combinations(sorted(P),2) if (c-a)*(y-b)==(d-b)*(x-a)]
        rows.append((x,y,*w[0],len(w)))
    with open('witnesses.csv','w',newline='') as f:
        cw=csv.writer(f);cw.writerow(['x','y','px','py','qx','qy','multiplicity']);cw.writerows(rows)
    print('multiplicity',sorted(Counter(row[-1] for row in rows).items()))
    Path('corner.json').write_text(json.dumps(dict(points=sorted(P),holes=[]))+'\n')

