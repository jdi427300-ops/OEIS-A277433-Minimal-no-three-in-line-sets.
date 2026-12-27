from corner import *
def read(name):return Path(name+'.log').read_text(encoding='utf-8-sig')
def parse(log):
    return [[int(v) for v in s.split(',')] for s in re.findall(r'n=\d+ holes=\d+ \[([0-9, ]+)\]',log)]
def boards(log):
    for k,h,s in re.findall(r'n=(\d+) holes=(\d+) \[([0-9, ]+)\]',log):
        P={divmod(int(v),26) for v in s.split(',')}
        assert len(P)==int(k) and {(y,x) for x,y in P}==P
        H=holes(P)
        assert len(H)==int(h)
        yield P,H
for name,mode in [('half',0),('mid',1)]:
    log=read(name)
    rows=re.findall(r'mode=(\d) start=(\d+) cap=48 nodes=\[.*?\] checks=(\d+)',log)
    expected=[(x*26+y if mode==0 else x*13+y) for x in range(13) for y in range(x if mode==0 else 0,13)]
    assert sorted(int(i) for m,i,c in rows if int(m)==mode)==expected and len(rows)==len(log.splitlines())
    print(name,len(rows),'starts, final checks',sum(int(c) for m,i,c in rows))
s=read('both5')
rows=re.findall(r'shard=(\d+) size=12 cap=46 nodes=\[.*?\] checks=(\d+)',s)
assert sorted(int(i) for i,c in rows)==list(range(8)) and len(s.splitlines())==8
print('Both',sum(int(c) for i,c in rows))
s=read('axis6')
assert re.search(r'hit=\[.*16032, 1380, 52, 4, 0, 0, 0\]',s)
for (P,H),v in zip(boards(s),[20,21,22,23],strict=True):assert v==26-sum(x==y for x,y in H)
samples=[]
for n,parts,want in [(7,1,(86,2)),(8,32,(232464,6002))]:
    s=read('diag'+str(n))
    rows=re.findall(r'shard=(\d+) candidates=(\d+) minimum=(\d+) size=(\d+) target=25 nodes=\[.*?\] hit=\[(.*?)\]',s)
    assert sorted(int(u[0]) for u in rows)==list(range(parts))
    assert tuple(sum(int(u[4].split(',')[j]) for u in rows) for j in [25,26])==want
    assert all(int(u[3])==n for u in rows) and sum(int(u[1]) for u in rows)==sum(want)
    m=min(int(u[2]) for u in rows)
    rec=list(boards(s))
    assert len(rec)+parts==len(s.splitlines()) and min(len(H) for P,H in rec)==m
    assert all(not any(x==y for x,y in H) for P,H in rec)
    print(n,'pairs',want,'min among 25 & 26',m)
    P,H=next((P,H) for P,H in rec if len(H)==m)
    assert len(P)==2*n+1
    samples.append(dict(points=sorted(P),holes=sorted(H)))
s=read('local')
r=re.findall(r'shard=(\d+) keep=16 count=(\d+) nodes=(\d+) max=(\d+)',s)
assert sorted(int(x[0]) for x in r)==list(range(8)) and len(s.splitlines())==8
from math import comb
assert sum(int(x[1]) for x in r)==(comb(22,16)+comb(10,8)+comb(10,7))//2
print('local',sum(int(x[1]) for x in r),sum(int(x[2]) for x in r),max(int(x[3]) for x in r))
s=read('walk')
assert len(re.findall(r'^min ',s,re.M))==4
best=min(boards(s),key=lambda t:len(t[1]))
assert len(best[1])==7
P=set(map(tuple,json.load(open('corner.json'))['points']))
assert any(P-{(0,0)}==q for q in transforms(best[0]))
assert not holes(P)
assert holes(P-{(17,18)})=={(17,18),(1,2),(5,0),(25,18)}
assert sorted(int(x)*26+int(y) for x,y in P)==[int(x) for x in re.search(r'seed=\{(.*?)\}',Path('Local.java').read_text()).group(1).split(',')]
def row(P):return dict(points=sorted(P),holes=sorted(holes(P)))
samples=[row(Q) for Q in [P,P-{(17,18)},P-{(0,0)},set(map(tuple,json.load(open('published.json'))['points']))]]+samples
Path('examples.json').write_text(json.dumps(samples)+'\n')
print('All saved examples verified.')
