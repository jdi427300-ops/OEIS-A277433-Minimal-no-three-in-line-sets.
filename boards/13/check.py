"""Audit and optionally recompute 13-by-13 exclusion searches. Python 3, JDK 21.
Run in this directory. No network, no external packages.
"""
import argparse
import csv
import json
import re
import subprocess
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from tempfile import TemporaryDirectory

def require(condition, detail):
    if not condition:
        raise ValueError(detail)

def col(a,b,r):
    return (a[0]-r[0])*(b[1]-r[1]) == (a[1]-r[1])*(b[0]-r[0])

def num(a):
    return 13*a[0]+a[1]

def orbit(a,b):
    for swap in (False,True):
        u,v=(a[::-1],b[::-1]) if swap else (a,b)
        for h,k in product((0,1), repeat=2):
            p,q=sorted(num((12-x if h else x,12-y if k else y)) for x,y in (u,v))
            yield 169*p+q

G=list(product(range(13),repeat=2))
def upper():
    S=list(map(tuple,json.loads(Path('points.json').read_text(encoding='utf-8-sig'))))
    require(len(S)==len(set(S))==12 and set(S)<=set(G),'points')
    require(not any(col(*t) for t in combinations(S,3)),'collinear triple')
    covered=set()
    with open('witnesses.csv',encoding='utf-8-sig') as f:
        data=csv.reader(f)
        next(data)
        for row in data:
            x,y,u,v,w,z=map(int,row)
            require((u,v)!=(w,z) and (u,v) in S and (w,z) in S and col((u,v),(w,z),(x,y)),row)
            require((x,y) not in covered,'duplicate')
            covered.add((x,y))
    require(covered==set(G)-set(S),'vacancy')
    lean=Path('Grid13.lean').read_text(encoding='utf-8-sig').split('def points : List Point :=')[1].split('set_option')[0]
    require(S==[tuple(map(int,p)) for p in re.findall(r'\((\d+),(\d+)\)',lean)],'Lean list')
    print('Upper construction verified: 12 points, 220 triples, 157 witnesses.')

def tasks():
    pairs={}
    for a,b in combinations(G,2):
        e=min(orbit(a,b))
        if e not in pairs:pairs[e]=sum(col(a,b,c) for c in G)
    order=sorted(pairs,key=lambda e:(-pairs[e],e))
    jobs={k:[(e,pairs[e]) for e in order if k+k*(k-1)//2*(pairs[e]-2)>=169] for k in [10,11]}
    require((len(jobs[10]),len(jobs[11]))==(634,732),'unexpected orbit counts')
    return jobs

def parse(row):
    m=re.fullmatch(r'(\d+) pair=(\d+) length=(\d+) visits=(\[.*\]) ms=\d+',row)
    require(m is not None,row)
    return (*map(int,m.groups()[:3]),json.loads(m[4]))

def load(jobs,partial=False):
    data={}
    def read(name,mode,k,lo,hi):
        f=Path('logs',name+'.log')
        lines=f.read_text(encoding='utf-8-sig').splitlines()
        require(len(lines)==hi-lo+2 and lines[0]==f'k={k} total={len(jobs[k])} range={lo}..{hi}',name)
        require(lines[-1]==f'DONE range {lo} {hi}',name)
        for row in lines[1:-1]:
            i,e,L,v=parse(row)
            require(lo<=i<hi and (k,i) not in data and jobs[k][i]==(e,L),row)
            require(len(v)==14 and v[0:3]==[0,0,1] and not any(v[k:]) and all(type(x)==int and x>=0 for x in v),row)
            data[k,i]=(mode,e,L,v,f.as_posix())
    for name,a,b in [('trial',0,16),('middle',16,120),('tail',120,634)]:
        read(name,'Ten',10,a,b)
    for name,mode,a,b in [
        ('pilot','Cap',0,1),('ring2','Cap',216,276),('ring3','Ten',276,296),
        ('cap296','Cap',296,300),('late11','Ten',300,334),('test11','Ten',334,336),
        ('short11','Ten',336,732)]:
        read(name,mode,11,a,b)
    for i in range(1,216):
        name=f'extra/pair-{i:03}'
        if partial and not Path('logs',name+'.log').exists():continue
        read(name,'Cap' if i>=180 else 'Quick',11,i,i+1)
    for k in jobs:
        rows=[r for (s,i),r in data.items() if s==k]
        counts=Counter(r[0] for r in rows)
        print(k,len(rows),'of',len(jobs[k]),dict(counts),'nodes',sum(sum(r[3]) for r in rows))
        if not partial:require(len(rows)==len(jobs[k]),'missing jobs')
    return data

def compare(k,rows,data,expected):
    seen=set()
    for row in rows:
        i,e,L,v=parse(row)
        require(i not in seen and (e,L,v)==data[k,i][1:4],(k,row))
        seen.add(i)
    require(seen==set(expected),'missing replay rows')

def run(data,which,threads,independent):
    with TemporaryDirectory(dir='.') as tmp:
        files=['Replay.java'] if independent else ['Grid.java','Ten.java','Quick.java','Cap.java']
        subprocess.run(['javac','-encoding','UTF-8','-d',tmp,*files],check=True)
        for k,lo,hi in which:
            while lo<hi:
                mode=data[k,lo][0]
                end=lo+1
                while end<hi and data[k,end][0]==mode and end<lo+32:end+=1
                command=['java','-Xmx256m','-cp',tmp]
                if independent:command+=['Replay',mode,str(k),str(lo),str(end),str(threads)]
                else:command+=[mode,str(k),str(threads),str(lo),str(end)]
                p=subprocess.run(command,capture_output=True,text=True)
                if p.returncode:raise RuntimeError(p.stdout+p.stderr)
                lines=p.stdout.splitlines()
                if not independent:
                    require(lines[-1]==f'DONE range {lo} {end}',p.stdout)
                    lines=lines[1:-1]
                compare(k,lines,data,range(lo,end))
                print('Replayed',k,lo,end,mode,flush=True)
                lo=end

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--partial',action='store_true')
    p.add_argument('--csv',action='store_true')
    p.add_argument('--threads',type=int,default=1)
    p.add_argument('--independent',action='store_true')
    group=p.add_mutually_exclusive_group()
    group.add_argument('--range',type=int,nargs=3,metavar=('K','FIRST','END'))
    group.add_argument('--sample',action='store_true')
    group.add_argument('--all',action='store_true')
    a=p.parse_args()
    upper()
    jobs=tasks()
    data=load(jobs,a.partial)
    sample=[]
    for name,k,lo,hi in [('crossten',10,333,634),('crosscap',11,296,298),('crossquick',11,143,144),('cross10first',10,0,1),('cross11ten',11,320,321),('cross211',11,211,212)]:
        lines=Path('logs',name+'.log').read_text(encoding='utf-8-sig').splitlines()
        compare(k,lines,data,range(lo,hi))
        sample.append((k,lo,hi))
    print('307 independent sample job logs match by depth.')
    if a.csv:
        with open('tasks.csv','w',newline='') as f:
            w=csv.writer(f)
            w.writerow(['k','index','x1','y1','x2','y2','length','program','nodes','log'])
            for (k,i),(mode,e,L,v,log) in sorted(data.items()):
                w.writerow([k,i,*divmod(e//169,13),*divmod(e%169,13),L,mode,sum(v),log])
    if a.range:
        k,lo,hi=a.range
        require(k in jobs and 0<=lo<hi<=len(jobs[k]),'invalid range')
        groups=[(k,lo,hi)]
    elif a.sample:groups=sample
    elif a.all:groups=[(10,0,634),(11,0,732)]
    else:return
    run(data,groups,a.threads,a.independent)
if __name__=='__main__':main()
