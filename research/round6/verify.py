"""Run after generating logs with the commands in README.md. Requires normal Python (no -O)."""
from geometry import *
import csv
if not __debug__: raise RuntimeError('assertions required')
C={divmod(i,26) for i in [222,273,274,301,303,325,327,348,350,372,374,401,402,453]}
assert sym(C)==[0,1,6,7] and len(holes(C))==106
def log(file):
    data=set()
    for row in Path(file+'.log').read_text(encoding='utf-8-sig').splitlines():
        if not row.startswith('n='): continue
        P=frozenset(divmod(i,26) for i in json.loads(row[row.index('['):]))
        assert row.startswith(f'n={len(P)} holes={len(holes(P))} ')
        data.add(P)
    return data
def read(file):
    return frozenset(map(tuple,json.loads(Path(file+'.json').read_text())['points']))
published=read('published')
corner=read('corner')
third=frozenset((int(x),int(y)) for x,y in re.findall(r'\((\d+),(\d+)\)',Path('Third26.lean').read_text(encoding='utf8')))
assert len(third)==22 and len(corner & third)==18
assert log('local22')=={third}
all22=log('core22')
near=log('a4')
assert len(all22)==14 and len(near)==28 and not log('a3')
assert all(C<=P and len(P)==22 and not holes(P) for P in all22)
assert all(C<=P and len(P)==21 and len(holes(P))==4 for P in near)
assert {published,corner,third}<=all22
assert set.intersection(*(set(P) for P in all22))==C
assert len(set.union(*(set(P) for P in all22))-C)==40
assert Counter(tuple(sym(P)) for P in all22)=={(0,1):12,(0,6):2}
assert all(sym(P)==[0] for P in near)
assert Counter(tuple(sorted(len(holes(P|{p})) for p in holes(P))) for P in near)=={(2,2,3,3):16,(3,3,3,3):8,(0,1,1,2):4}
def reps(seq,first):
    out=[];seen=set()
    for P in [*first,*sorted(seq,key=sorted)]:
        k=canonical(P)
        if k not in seen: seen.add(k);out.append(P)
    assert len(out)==7
    return out
r22=reps(all22,[published,corner,third])
r21=reps(near,[corner-{(17,18)}])
def serial(P):
    return dict(points=sorted(P),holes=sorted(holes(P)))
def dump(file,data):
    Path(file+'.json').write_text(json.dumps(data)+'\n',encoding='utf8')
dump('solutions',dict(core=sorted(C),saturated=list(map(serial,sorted(all22,key=sorted))),near=list(map(serial,sorted(near,key=sorted)))))
dump('examples',list(map(serial,r22+r21)))
# Independent determinant test for every triple and vacancy of each displayed representative.
def line(a,b,r):
    return (b[0]-a[0])*(r[1]-a[1])==(b[1]-a[1])*(r[0]-a[0])
with open('witnesses.csv','w',newline='') as f:
    wr=csv.writer(f);wr.writerow(['case','x','y','x1','y1','x2','y2','pairs'])
    for i,P in enumerate(r22+r21,1):
        assert not any(line(*q) for q in combinations(P,3))
        H=set()
        for r in product(range(26),repeat=2):
            if r in P: continue
            pairs=[(a,b) for a,b in combinations(sorted(P),2) if line(a,b,r)]
            if not pairs: H.add(r);continue
            a,b=pairs[0];wr.writerow([i,*r,*a,*b,len(pairs)])
        assert H==holes(P)
print('checked 7 + 7 classes and witnesses')
for fname,k in [('d13',13),('d12',12)]:
    rows=Path(fname+'.log').read_text(encoding='utf-8-sig')
    records=re.findall(r'mask=(\d+) m=(\d+) nodes=(\d+)',rows)
    masks=set()
    for sub in combinations(sorted(C),k):
        masks.add(min(sum(1<<sorted(C).index(p) for p in transforms(sub)[g]) for g in sym(C)))
    assert len(records)==len(masks) and masks=={int(r[0]) for r in records},fname
    assert log(fname)==(all22 if k==13 else set())
    print(fname,len(masks),max(int(r[1]) for r in records),sum(int(r[2]) for r in records))
assert log('census')==all22|near
stats=re.findall(r'size=(\d+) count=(\d+) min=(\d+)',Path('census.log').read_text(encoding='utf-8-sig'))
assert [int(n) for n,_,_ in stats]==list(range(14,23))
assert [int(m) for _,_,m in stats[-2:]]==[4,0]
print('independent DFS agrees',stats)
# Check the incidence identity between adjacent levels. Also find all prefixes of winning lines.
hist=[json.loads(s.split('hist=')[1]) for s in Path('spectrum.log').read_text().splitlines() if s.startswith('size=')]
assert len(hist)==8
for d,row in enumerate(hist):
    assert sum(row)==int(stats[d][1]) and next(i for i,n in enumerate(row) if n)==int(stats[d][2])
    assert sum(i*n for i,n in enumerate(row))==(d+1)*int(stats[d+1][1])
assert hist[6][6]==2 and hist[7][4]==28
def ends(P):
    H=holes(P)
    assert not any(line(*q) for q in combinations(H,3))
    edges={(a,b) for a,b in combinations(sorted(H),2) if any(line(a,b,r) for r in P)}
    def ok(Q):return not any(a in Q and b in Q for a,b in edges)
    return [len(P)+k for k in range(len(H)+1) for t in combinations(H,k) if ok(set(t)) and all(not ok(set(t)|{r}) for r in H-set(t))]
assert Counter(min(ends(P)) for P in near)=={22:4,24:16,25:8}
traps=log('spectrum')
assert len(traps)==2 and all(ends(P)==[24]*4 for P in traps)
trap=next(P for P in traps if (7,0) in holes(P))
assert holes(trap)=={(0,0),(0,5),(7,0),(18,25),(25,20),(25,25)}
# Precompute masks of lines on the 106 free points.
vac=sorted(holes(C))
from functools import lru_cache
@lru_cache(None)
def mask(a,b):
    return sum(1<<i for i,r in enumerate(vac) if line(a,b,r))
def residual(t):
    bits=(1<<len(vac))-1
    for a in t:
        for b in C:bits &= ~mask(a,b)
    for a,b in combinations(t,2):bits &= ~mask(a,b)
    return bits.bit_count()
best=[]
with open('prefixes.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['size','legal','min_holes','can_finish_at_22','min_if_can_finish','max_if_can_finish','attain_min'])
    for k in range(9):
        F={t for P in all22 for t in combinations(sorted(P-C),k)}
        h=[residual(t) for t in F]
        best.append(min(h))
        w.writerow([*stats[k],len(h),min(h),max(h),h.count(min(h))])
assert best==[106,75,52,36,22,16,10,4,0]
win=corner-{(17,18),(18,17)}
assert len(holes(win))==10
dump('examples',list(map(serial,r22+r21+[trap,win])))
print('incidence, extensions and two example paths checked')

