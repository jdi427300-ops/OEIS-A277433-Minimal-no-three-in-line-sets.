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
    assert 19<=len(P)<=22 and all(0<=x<26 and 0<=y<26 for x,y in P)
    lines=set()
    for (x,y),(u,v) in combinations(sorted(P),2):
        a,b=v-y,x-u
        d=gcd(a,b)
        lines.add((a//d,b//d,(a*x+b*y)//d))
    assert len(lines)==len(P)*(len(P)-1)//2
    return {(x,y) for x,y in product(range(26),repeat=2) if all(a*x+b*y!=c for a,b,c in lines)}
def check(path):
    log=Path(path).read_text(encoding='utf-8-sig')
    rows=re.findall(r'index=(\d+) diag=true groups=182 small=26 counts=\[(.*?)\] minVacancies=(\d+) passed=(\d+) pairs=(\d+) tests=(\d+)',log)
    assert sorted(int(r[0]) for r in rows)==list(range(0,26,2))
    n=sum(int(r[1].split(',')[18]) for r in rows)
    assert n==69321941
    print('cores',n,'min holes',min(int(r[2]) for r in rows),'passed/pairs/tests',*[sum(int(r[j]) for r in rows) for j in range(3,6)])
    found=re.findall(r'^n=(\d+) holes=(\d+) \[(.*?)\]',log,re.M)
    assert found and len(found)+26==len(log.splitlines())
    results={}
    for k,h,s in found:
        assert 19<=int(k)<=21 and 0<=int(h)<=8
        pts={divmod(int(x),26) for x in s.split(',')}
        P=canonical(pts)
        assert len(P)==int(k)
        if P in results:
            assert len(results[P]['holes'])==int(h)
            continue
        C=core(set(P))
        assert len(C)==18 or (len(C)==20 and any(x==y or x+y==25 for x,y in C))
        H=holes(P)
        assert len(H)==int(h)
        results[P]=dict(points=P,symmetric_subset_size=len(C),holes=sorted(H))
    print('hits',len(found),'classes',len(results),'by symmetric subset',sorted(Counter((len(k),r['symmetric_subset_size'],len(r['holes'])) for k,r in results.items()).items()))
    Path('classes.json').write_text(json.dumps([results[k] for k in sorted(results)],separators=(',',':'))+'\n')
def check_duo():
    data={}
    transforms=[lambda x,y:(25-x,y),lambda x,y:(y,x),lambda x,y:(y,25-x)]
    for mode,(name,n) in enumerate(zip(('axes','diagonals','rotation'),(77146449,617757975,258295075))):
        log=Path(name+'.log').read_text(encoding='utf-8-sig')
        rows=re.findall(r'index=(\d+) mode=(\d) groups=\d+ small=\d+ counts=\[(.*?)\] minVacancies=(\d+) passed=(\d+)',log)
        assert sorted(int(r[0]) for r in rows)==list(range(12)) and all(int(r[1])==mode for r in rows)
        assert sum(int(r[2].split(',')[20]) for r in rows)==n
        found=re.findall(r'^n=(\d+) holes=(\d+) \[(.*?)\]',log,re.M)
        assert len(found)+12==len(log.splitlines())
        print(name,n,'min holes',min(int(r[3]) for r in rows),'pairs filter',sum(int(r[4]) for r in rows),'hits',len(found))
        for k,h,s in found:
            P={divmod(int(x),26) for x in s.split(',')}
            assert len(P)==int(k) and (len(P),int(h)) in [(21,i) for i in range(1,6)]+[(22,0)]
            assert len(holes(P))==int(h)
            f=transforms[mode]
            assert any(all(f(*p) in C and (25-p[0],25-p[1]) in C for p in C)
                       for C in map(set,combinations(P,20)))
            key=canonical(P)
            data.setdefault(key,set()).add(name)
    out=[]
    for k in sorted(data):
        out.append(dict(points=k,holes=sorted(holes(k)),modes=sorted(data[k])))
        print('class',len(k),len(holes(k)),sorted(data[k]))
    Path('duo.json').write_text(json.dumps(out,indent=1)+'\n')
    old=canonical(set(map(tuple,json.load(open('published.json'))['points'])))
    assert old in data
    print('Includes the published configuration.')
if __name__=='__main__':
    check('audit.log')
    check_duo()
