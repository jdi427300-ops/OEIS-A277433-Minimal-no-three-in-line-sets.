"""Independent integer audit of root orbits and replay logs."""
import math, re, json
from pathlib import Path
from itertools import combinations
ROOT=Path(__file__).resolve().parent

def require(ok,context):
    if not ok:
        raise ValueError(context)

def jobs(n,k,axis_first=False):
    def images(p):
        x,y=divmod(p,n)
        return tuple(n*a+b for i,j in [(x,y),(y,x)]
                     for a in (i,n-1-i) for b in (j,n-1-j))
    orbit=[images(p) for p in range(n*n)]
    tasks=[]
    for p,q in combinations(range(n*n),2):
        if (p,q)!=min(tuple(sorted(t)) for t in zip(orbit[p],orbit[q])):
            continue
        x,y=divmod(p,n)
        u,v=divmod(q,n)
        # Count all grid sites satisfying the line equation.
        size=sum((s-x)*(v-y)==(t-y)*(u-x) for s in range(n) for t in range(n))
        if k+math.comb(k,2)*(size-2)>=n*n:
            tasks.append((-(size+int(axis_first and (u==x or v==y))),p*n*n+q))
    return sorted(tasks)

def readlog(n,k,path,start=0,end=None):
    tasks=jobs(n,k,path.stem in ("oneaxis","noaxis","twoaxes"))
    end=len(tasks) if end is None else end
    lines=path.read_text('ascii').splitlines()
    require(lines[0]==f'k={k} total={len(tasks)} range={start}..{end}',path)
    require(lines[-1]==f'DONE range {start} {end}',path)
    records={}
    for row in lines[1:-1]:
        f=re.fullmatch(r'(\d+) pair=(\d+) length=(\d+) visits=\[([\d, ]+)\] ms=\d+',row)
        require(f,row)
        j,pair,size=map(int,f.groups()[:3])
        counts=list(map(int,f[4].split(',')))
        require(j not in records and (max(-n,tasks[j][0]),tasks[j][1])==(-size,pair),row)
        require(len(counts)==14 and counts[:3]==[0,0,1] and not any(counts[k:]),row)
        records[j]=counts
    require(set(records)==set(range(start,end)),path)
    print(path.name,'tasks',len(records),'visits',sum(map(sum,records.values())))
    return records

