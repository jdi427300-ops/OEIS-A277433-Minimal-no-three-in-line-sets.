"""Round 7. Re-read all complete search outputs. Run without -O."""
from geometry import *
import csv
if not __debug__: raise RuntimeError('assertions required')
def lines(f):return Path(f).read_text(encoding='utf-8-sig').splitlines()
def decode(t):return frozenset(divmod(i,26) for i in t)
def raw(f):
    ret=set()
    for s in lines(f+'.log'):
        if not s.startswith('n='):continue
        P=decode(json.loads(s[s.index('['):]))
        assert s.startswith(f'n={len(P)} holes={len(holes(P))} ')
        ret.add(P)
    return ret
def classes(seq):return {canonical(P) for P in seq}
def csvrows(f):return [list(map(int,s.split())) for s in lines(f)]
def check_input(n,cut):
    rows=csvrows(f'c{n}.txt')
    counts=Counter((m,h) for m,h,*_ in rows)
    assert counts=={(m,h):v for m,k,h,v in csvrows(f'h{n}.txt') if k==n and h<=cut}
    D={canonical(decode(p)):h for m,h,*p in rows}
    seeds=[]
    for h,*p in csvrows(f'in{n}.txt'):
        P=decode(p)
        assert len(P)==n and len(sym(P))>=4 and h==D.pop(tuple(sorted(P)))
        seeds.append(P)
    assert not D
    print(n,len(rows),len(seeds))
    return seeds
def batch(f,cores):
    records=[list(map(int,re.findall(r'\d+',s))) for s in lines(f+'.log') if s.startswith('row=')]
    assert sorted(k for k,_ in records)==list(range(len(cores)))
    print(f,'nodes',sum(t for _,t in records))
    return raw(f)
def col(a,b,r):return (a[0]-r[0])*(b[1]-r[1])==(a[1]-r[1])*(b[0]-r[0])
old=json.loads(Path('solutions.json').read_text())
prior=classes([set(map(tuple,P['points'])) for P in old['saturated']])
C16=check_input(16,100)
C14=check_input(14,116)
assert len(C16)==14633 and len(C14)==60
C=C16[3]
assert len(holes(C))==48
P=C|{(3,17),(7,22),(17,3),(22,7)}
H=holes(P)
assert H=={(2,19),(4,17),(17,4),(19,2)}
assert all(x+y==21 for x,y in H) and not any(x+y==21 for x,y in P)
lean=Path('FourSlots.lean').read_text(encoding='utf-8')
coords=lambda s:frozenset((int(x),int(y)) for x,y in re.findall(r'\((\d+),(\d+)\)',s))
assert coords(lean.split('def slots')[0])==P and coords(lean.split('def slots')[1])==H
assert all(f'FourSlots.{n}' in row and row.endswith('[propext, Classical.choice, Quot.sound]') for n,row in zip(['allSix','afterOne'],lines('lean.log'),strict=True))
pairs=[P|set(t) for t in combinations(sorted(H),2)]
assert all(not holes(R) for R in pairs)
assert len(classes(pairs))==4
assert all(holes(P|{p})==H-{p} for p in H)
assert not batch('two14',C14)
assert classes(batch('b14',C14))==prior
A20=batch('four100',C16)
A21=batch('three100',C16)
A22=batch('all100',C16)
assert len(A20)==2 and P in A20 and classes(A20)=={canonical(P)}
assert A21=={Q|{p} for Q in A20 for p in holes(Q)}
assert all(len(holes(Q))==3 for Q in A21)
assert len(classes(A21))==2
assert all(len(Q)==22 and not holes(Q) for Q in A22)
assert not batch('near100',C16)
assert len(A22)==16 and len(classes(A22))==6
assert [i for i,S in enumerate(C16) if any(S<=Q for Q in A22)]==[3,28]
assert len(holes(C16[28]))==56
A={Q for Q in A22 if C<=Q}
assert len(A)==14 and len(classes(A))==5 and not classes(A)&prior and len(prior|classes(A))==12
assert raw('census')==A20|A21|A
assert Counter(tuple(sym(set(T))) for T in classes(A))=={(0,):2,(0,1):2,(0,6):1}
for T in [A20,A21,A22,A]:
    for R in T:
        g=next(S for S in [C,C16[28]] if S<=R)
        for i in sym(g):
            assert frozenset(transforms(R)[i]) in T
records=[list(map(int,re.findall(r'\d+',s))) for s in lines('local.log')]
assert len(records)==8 and sorted(q[0] for q in records)==list(range(8))
assert sum(q[2] for q in records)==2445 and max(q[-1] for q in records)==230
assert not raw('local')
print('local nodes',sum(q[3] for q in records))
D=[list(map(int,re.findall(r'\d+',s))) for s in lines('drop14.log')]
assert not raw('drop14') and len(D)==36
assert {v[0] for v in D}=={min(sum(1<<sorted(C).index(q) for q in transforms(t)[i]) for i in sym(C)) for t in combinations(C,14)}
print('drop nodes',sum(v[-1] for v in D))
other=next(Q for Q in sorted(A,key=sorted) if sym(Q)==[0,6])
cases=[P]+pairs+[other]
def entry(S):
    return dict(points=sorted(S),holes=sorted(holes(S)),sym=sym(S))
Path('examples.json').write_text(json.dumps(list(map(entry,cases)))+'\n')
Path('family.json').write_text(json.dumps(dict(core=sorted(C),layouts=[entry(q) for q in sorted(A20|A21|A,key=lambda S:(len(S),sorted(S)))]))+'\n')
with open('witnesses.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['layout','x','y','x1','y1','x2','y2','pairs'])
    for i,Q in enumerate(cases):
        assert not any(col(*t) for t in combinations(Q,3))
        free=set()
        for r in product(range(26),repeat=2):
            if r in Q:continue
            L=[(a,b) for a,b in combinations(sorted(Q),2) if col(a,b,r)]
            if L:w.writerow([i,*r,*L[0][0],*L[0][1],len(L)])
            else:free.add(r)
        assert free==holes(Q)
print('Verified all records and 7 + 5 distinct classes.')
