"""Audit weight certificates, constructions and coverage of the search logs."""
from audit import ROOT, require, readlog
import subprocess, tempfile, math, json
from itertools import combinations, product
from pathlib import Path

def check_small(n,k,size):
    d=ROOT/str(n)
    data=json.loads((d/'bound.json').read_text())
    require((data['n'],data['k'])==(n,k-1),n)
    pts=list(product(range(n),repeat=2))
    wu={(a,b):(w,u) for a,b,w,u in data['points']}
    prices={(a,b):v for a,b,v in data['prices']}
    require(all(type(z)==int and z>=0 for z in prices.values()),'price')
    W={};U={}
    for x,y in pts:
        w,u=wu[tuple(sorted((min(x,n-1-x),min(y,n-1-y))))]
        require(type(w)==type(u)==int and w>=0,'weight')
        W[x,y]=w;U[x,y]=u
    scores={j:[] for j in range(2,k)}
    dirs=set()
    for p in pts:
        lines={}
        for q in pts:
            if p==q:continue
            a,b=q[0]-p[0],q[1]-p[1]
            g=math.gcd(a,b)*(1 if (a,b)>(0,0) else -1)
            lines.setdefault((a//g,b//g),[]).append(q)
        vals=[]
        for v,Q in lines.items():
            dirs.add(v)
            vals.append(W[p]+sum(W[q] for q in Q)-prices.get(tuple(sorted(map(abs,v))),0)+U[p]-min(U[q] for q in Q))
        vals.sort(reverse=True)
        for j in scores:scores[j].append(sum(vals[:j-1])-2*(j-2)*W[p])
    cost=sum(prices.get(tuple(sorted(map(abs,v))),0) for v in dirs)
    for j,L in scores.items():
        upper=sum(sorted(L,reverse=True)[:j])+2*(j//2)*cost
        require(upper<2*sum(W.values()),(n,j))
    def line(p,q,t):return (p[0]-t[0])*(q[1]-t[1])==(q[0]-t[0])*(p[1]-t[1])
    def inspect(sol,s):
        P=list(map(tuple,sol))
        require(len(P)==len(set(P))==s and set(P)<=set(pts),(n,s))
        require(all(not line(*tri) for tri in combinations(P,3)),'triple')
        return [p for p in pts if p not in P and all(not line(p,a,b) for a,b in combinations(P,2))]
    S=json.loads((d/'solutions.json').read_text())
    require(S and all(not inspect(sol,size) for sol in S),'uncovered')
    print('n',n,'excluded 2..',k-1,'verified',len(S),'constructions of size',size)
    if n==27:
        obj=json.loads((d/'local/candidate.json').read_text())
        require(inspect(obj['points'],22)==[(3,26),(26,3)],'candidate')
        require(all(x+y!=29 for x,y in obj['points']),'diagonal')

def main():
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(['javac','-d',tmp,*map(str,ROOT.glob('*.java'))],check=True)
        for n,k,u in [(14,8,12),(17,9,15),(23,11,20),(27,12,23)]:
            check_small(n,k,u)
            d=ROOT/str(n)
            out=subprocess.run(['java','-cp',tmp,f'-Dn={n}',f'-Dk={k}','Certify',str(d/'rows.txt')],
                               capture_output=True,check=True,text=True)
            require(out.stdout.splitlines()==(d/'checks.csv').read_text().splitlines(),n)
            print(out.stderr.strip())
    import witnesses
    witnesses.check()
    covered=set()
    calls=0
    for n,k,cls,name,lo,hi in runs:
        records=readlog(n,k,ROOT/(name+'.log'),lo,hi)
        if (n,k)==(14,11) and cls in ('Fast14','Close14'):
            require(not covered.intersection(records),'overlap')
            covered.update(records)
            calls+=sum(map(sum,records.values()))
    require(covered==set(range(780)) and calls==84199387016,'14x14 search coverage')
    print('PASS 14x14 all 780 roots and',calls,'visits')
    print('PASS for certificates, constructions and log coverage. Use replay.py for fresh DFS.')

runs=[(14,9,'Exhaust','nine',0,561),(14,9,'Fast14','fast9',0,561),
      (14,10,'Fast14','fast10',0,741),(17,10,'Fast17','fast17',0,1206),
      (14,11,'NoAxis','noaxis',343,780),(14,11,'OneAxis','oneaxis',0,343),
      (14,11,'TwoAxes','twoaxes',0,343),(14,11,'Fast14','pilot11',0,2),
      (14,11,'Close14','late',300,392)]
# Extra batches
runs.extend([(14, 11, 'Close14', 'part-2-60', 2, 60), (14, 11, 'Close14', 'part-60-120', 60, 120), (14, 11, 'Close14', 'part-120-180', 120, 180), (14, 11, 'Close14', 'part-180-240', 180, 240), (14, 11, 'Close14', 'part-240-300', 240, 300), (14, 11, 'Close14', 'part-392-780', 392, 780)])
if __name__=="__main__":
    main()
