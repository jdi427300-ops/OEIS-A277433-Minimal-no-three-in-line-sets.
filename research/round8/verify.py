from study import *
from math import comb
if not __debug__:raise RuntimeError("Please enable assertions")
def checklog(f,n):
    rows=Path(f+'.log').read_text().splitlines()
    pairs=[list(map(int,re.findall(r'\d+',row))) for row in rows if row.startswith('row=')]
    assert sorted(x for x,t in pairs)==list(range(n))
    print(f,n,sum(t for x,t in pairs))
    for row in rows:
        if row.startswith('row='):continue
        Q=decode(json.loads(row[row.index('['):]))
        assert row.startswith(f'n={len(Q)} holes={len(holes(Q))} ')
def decode(t):return frozenset(divmod(i,26) for i in t)
def checkcores():
    tables={}
    for fn,raw,expected in [('shift','shifted',{(s,m) for s in range(4,26) for m in range(3)}),('rect','rect',{(s,h) for s in range(8,26) for h in range(s+1,27)})]:
        counter=Counter()
        logs=[list(map(int,re.findall(r'\d+',s))) for s in open(fn+'.log')]
        assert len(logs)==len(expected) and {(s,m) for s,m,*_ in logs}==expected
        for row in open(raw+'.txt'):
            s,m,h,*a=map(int,row.split())
            counter[s,m]+=1
            k=canonical(decode(a))
            assert h<=86 and tables.setdefault(k,h)==h
        assert all(counter[s,m]==c for s,m,_,_,c in logs)
    assert D==load("seeds")+load("more") and len(tables)==len(D)==21638
    for C,row in zip(D,open('combined.txt')):
        assert len(C)==16 and tables.pop(tuple(sorted(C)))==int(row.split()[0])
        x0=min(x for x,y in C)+max(x for x,y in C)
        y0=min(y for x,y in C)+max(y for x,y in C)
        assert (x0,y0)!=(25,25) and all((x0-x,y0-y) in C for x,y in C)
        doubled={(2*x-x0,2*y-y0) for x,y in C}
        assert any({op(x,y) for x,y in doubled}==doubled for op in [lambda x,y:(x,-y),lambda x,y:(y,x),lambda x,y:(y,-x)])
checkcores()
checklog('extra',19077);checklog('extras',2561)
checklog('five',len(D));checklog('seven',len(D))
X=parse('seven')
assert all(len(P)==20 and len(holes(P))==6 for P in X)
assert all(len(P)==21 and len(holes(P))==5 for P in Y)
assert all(len(P)==23 and not holes(P) and sym(P)==[0] for P in R)
assert [len(reps(T)) for T in (X,Y,R)]==[3,13,13]
for P in X|Y|R:assert any(C<=P for C in D)
x1,x2,x3=map(set,reps(X))
assert {(x,y+1) for x,y in x1}==x2
for P in [x1,x2,x3]:
    H=holes(P)
    assert not any(col(p,q,r) for p,q in combinations(H,2) for r in P)
assert [ends(P) for P in [x1,x2,x3]]==[[24]*6,[24]*9,[26]]
assert Counter(tuple(sorted(ends(set(Q)))) for Q in reps(Y))=={(26,):6,(24,24,25):1,(24,)*6:4,(24,)*3:2}
# Every nested winning pair has some symmetry image whose starting core was examined.
paths={k:{} for k in range(16,24)}
for P in R:
    for C in D:
        if C<=P:
            for k in range(16,24):
                for t in combinations(P-C,k-16):
                    Q=C|set(t)
                    paths[k][canonical(Q)]=(Q,P)
def vacancy_count(Q):
    covered=set()
    for (x,y),(u,v) in combinations(Q,2):
        g=gcd(x-u,y-v);dx=(x-u)//g;dy=(y-v)//g
        for sign in [1,-1]:
            a,b=x,y
            while 0<=a<26 and 0<=b<26:
                covered.add((a,b));a+=sign*dx;b+=sign*dy
    return 676-len(covered)
stats=[]
for k,S in paths.items():
    counts=[vacancy_count(T) for T in S]
    stats.append([k,len(S),min(counts),max(counts),counts.count(min(counts))])
print(stats)
assert [r[2] for r in stats]==[64,41,33,21,10,6,2,0]
def entry(P):return dict(points=sorted(P),holes=sorted(holes(P)))
examples=[entry(p) for p in [x1,x2,x3]]
for k in [20,21,22]:
    Q,P=next((q,p) for q,p in paths[k].values() if vacancy_count(q)==stats[k-16][2])
    examples.append(dict(**entry(Q),finish=sorted(P-Q)))
lean=Path('SixFree.lean').read_text(encoding='utf8')
def coords(s):return {(int(x),int(y)) for x,y in re.findall(r'\((\d+),(\d+)\)',s)}
assert coords(lean.split('def slots')[0])==x3 and coords(lean.split('def slots')[1].split('def finalSet')[0])==holes(x3)
Path('examples.json').write_text(json.dumps(examples)+'\n')
Path('catalog.json').write_text(json.dumps({'winning_prefix_stats':stats,'classes':{str(k):[entry(set(P)) for P in reps(T)] for k,T in [(20,X),(21,Y),(23,R)]}},indent=1)+'\n')
print('verified')
