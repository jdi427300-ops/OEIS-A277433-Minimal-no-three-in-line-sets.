"""Check the archived proof data and complete second implementation's rerun.
Python 3.10+. Does not itself enumerate the search space. See README.md.
"""
from pathlib import Path
from collections import defaultdict,Counter
from itertools import combinations,product
import argparse, csv, json, re, hashlib
from check import require, upper, tasks, load, parse

def direct():
    # Verify all triples and all possible witnesses by the shoelace formula.
    data = json.loads(Path('points.json').read_text(encoding='utf-8-sig'))
    require(all(type(x)==int and 0<=x<13 for p in data for x in p),'non-integral or out-of-range point')
    P=set(map(tuple,data))
    require(len(data)==len(P)==12,'size')
    def det(p,q,r):
        x,y=p; u,v=q; a,b=r
        return x*v+u*b+a*y-y*u-v*a-b*x
    areas=Counter(abs(det(p,q,r)) for p,q,r in combinations(P,3))
    require(0 not in areas and sum(areas.values())==220,'triples')
    H=set(product(range(13),repeat=2))-P
    witnesses={r:sum(det(p,q,r)==0 for p,q in combinations(P,2)) for r in H}
    counts=Counter(witnesses.values())
    require(len(witnesses)==157 and 0 not in counts,'unblocked')
    print('Vacancies by number of blocking lines',dict(sorted(counts.items())))
    print('Incidences',sum(witnesses.values()),'minimum doubled area',min(areas))
    # Independent count of line masks, D4 classes and root thresholds.
    groups=Counter()
    def reflect(p,i):
        x,y=divmod(p,13)
        if i>=4:y=12-y
        for _ in range(i%4):x,y=12-y,x
        return x*13+y
    from math import gcd
    def length(i,j):
        x,y=divmod(i,13);a,b=divmod(j,13)
        dx,dy=a-x,b-y;g=gcd(abs(dx),abs(dy));dx//=g;dy//=g
        return sum(0<=x+s*dx<13 and 0<=y+s*dy<13 for s in range(-12,13))
    ranks={}
    for i,j in combinations(range(169),2):
        origin=min(tuple(sorted((reflect(i,d),reflect(j,d)))) for d in range(8))
        l=length(i,j)
        require(ranks.setdefault(origin,l)==l,'rank mismatch')
    for k in [10,11]:
        pairs=sorted(((169*i+j,l) for (i,j),l in ranks.items() if k+k*(k-1)*(l-2)//2>=169),key=lambda p:(-p[1],p[0]))
        require(pairs==tasks()[k],'independent root mismatch')
        print('canonical lengths k='+str(k),sorted(Counter(l for _,l in pairs).items()))

def verify(partial=False,save=False):
    upper()
    direct()
    data=load(tasks())
    seen=set()
    for r in csv.DictReader(open('tasks.csv',encoding='utf-8-sig')):
        k,i=int(r['k']),int(r['index'])
        mode,e,L,v,path=data[k,i]
        require((k,i) not in seen and mode==r['program'] and path==r['log'] and sum(v)==int(r['nodes']) and int(r['length'])==L,'bad row')
        require([*divmod(e//169,13),*divmod(e%169,13)]==[int(r[q]) for q in ('x1','y1','x2','y2')],'coordinates')
        seen.add((k,i))
    require(seen==set(data),'manifest mismatch')
    replay={}
    for log,k,first,end in [('replay10.log',10,0,634),('replay11b.log',11,216,732),('replay11a.log',11,0,216)]:
        if partial and not Path(log).is_file():continue
        rows=Path(log).read_text(encoding='utf-8-sig').splitlines()
        for j,line in enumerate(rows):
            if partial and j==len(rows)-1 and ' ms=' not in line:continue
            i,e,L,v=parse(line)
            key=k,i
            require(first<=i<end and key not in replay,(log,key))
            mode,old_e,old_L,old_v,_=data[key]
            require((old_e,old_L,old_v)==(e,L,v),(log,key,'disagreement',old_v,v))
            replay[key]=(log,j+1)
    for k in (10,11):
        counts=Counter()
        for key in replay:
            if key[0]==k:counts.update(dict(enumerate(data[key][3])))
        print('matched',k,sum(key[0]==k for key in replay),'roots and',sum(counts.values()),'nodes')
    if not partial:
        require(set(replay)==set(data),'missing task')
        print('PASS. All original and replayed roots agree at every depth.')
    if save and not partial:
        with open('comparison.csv','w',encoding='utf-8',newline='') as f:
            out=csv.writer(f)
            out.writerow(['k','index','mode','original','replay','replay_line','nodes']+[f'visits_d{i}' for i in range(2,11)])
            for key in sorted(replay):
                mode,_,_,v,path=data[key]
                out.writerow([*key,mode,path,*replay[key],sum(v),*v[2:11]])
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--partial',action='store_true')
    parser.add_argument('--csv',action='store_true')
    a=parser.parse_args()
    verify(a.partial,a.csv)
