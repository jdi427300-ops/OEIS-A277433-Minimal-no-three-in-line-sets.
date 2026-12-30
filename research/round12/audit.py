"""Independent enumeration by primitive step vectors; no solver or verifier imports."""
import json, math
from pathlib import Path
from itertools import product
from heapq import nlargest,nsmallest

root=Path(__file__).resolve().parent
grid=set(product(range(26), repeat=2))
def idx(x,y): return 26*x+y
def check(b):
    if not b: raise ArithmeticError("audit failed")
def enumerate_lines():
    for a,b in product(range(26),range(-25,26)):
        if (a==0 and b!=1) or math.gcd(a,b)!=1:continue
        for x,y in grid:
            if (x-a,y-b) in grid or (x+a,y+b) not in grid:continue
            pts=[]
            while (x,y) in grid:
                pts.append(idx(x,y))
                x,y=x+a,y+b
            yield a,b,pts

L=list(enumerate_lines())
check(len(L)==104374 and sum(len(p)*(len(p)-1)//2 for _,_,p in L)==676*675//2)
border={idx(x,y) for x,y in grid if {x,y}&{0,25}}
def audit(d):
    u,v=d['F']
    w=d['w']
    banned=set(border) if d.get('depth') else set()
    if d.get('corner'):banned=border-{25,650}
    base,=[p for _,_,p in L if u in p and v in p]
    S={p:[] for p in set(range(676))-set(base)-banned}
    tax={p:-20*w[p] for p in S}
    fee={tuple(z[:3]):z[3] for z in d.get('extra',[])}
    slack=0
    for a,b,pts in L:
        if u in pts or v in pts:
            m=2*sum(map(w.__getitem__,pts))
            for p in pts:
                if p in S:tax[p]+=m
            continue
        J=S.keys() & set(pts)
        if len(J)<2:continue
        m=sum(map(w.__getitem__,pts))
        if 't' in d:
            costs=[2*(d['t'][p]+fee.get((p,a,b),0)) for p in J]
            slack=max(slack,2*m-sum(nsmallest(2,costs)))
            for p in J:S[p].append(2*(d['t'][p]+fee.get((p,a,b),0)))
        else:
            for p in J:S[p].append(m)
    value={p:tax[p]+sum(nlargest(9,S[p])) for p in S}
    target=2*sum(w)
    fixed=2*sum(w[p] for p in base)-20*(w[u]+w[v])
    if 'group' in d:
        A=set(d['group'])|{675-p for p in d['group']}
        top=max(sum(nlargest(9,(value[j] for j in S if j!=i)))+value[i] for i in A)
    else:top=sum(nlargest(10,value.values()))
    upper=fixed+45*slack+top
    check(upper<target)
    return [upper,target,target-upper,slack]
rows=[l.split() for l in (root/'checks.txt').read_text().splitlines() if '.json' in l]
check(len(rows)==59)
for row in rows:
    result=audit(json.loads((root/row[0]).read_text()))
    check(result==list(map(int,row[4:])))
print("PASS: primitive-vector reconstruction of all 104374 lines and 59 exact bounds.")

