import json,math,itertools
from pathlib import Path
root=Path(__file__).resolve().parent
data=json.loads((root/'bound.json').read_text())
n,k=data['n'],data['k']
if (n,k)!=(23,10):raise ValueError('certificate parameters')
pts=list(itertools.product(range(n),repeat=2))
wu={(a,b):(w,u) for a,b,w,u in data['points']}
prices={(a,b):v for a,b,v in data['prices']}
assert all(type(z)==int and z>=0 for z in prices.values())
W={};U={}
for x,y in pts:
 w,u=wu[tuple(sorted((min(x,n-1-x),min(y,n-1-y))))]
 assert type(w)==type(u)==int and w>=0
 W[x,y]=w;U[x,y]=u
scores={j:[] for j in range(2,k+1)}
dirs=set()
for p in pts:
 lines={}
 for q in pts:
  if p==q:continue
  a,b=q[0]-p[0],q[1]-p[1]
  g=math.gcd(a,b)*(1 if (a,b)>(0,0) else -1)
  lines.setdefault((a//g,b//g),[]).append(q)
 vals=[]
 for d,Q in lines.items():
  dirs.add(d)
  vals.append(W[p]+sum(W[q] for q in Q)-prices.get(tuple(sorted(map(abs,d))),0)+U[p]-min(U[q] for q in Q))
 vals.sort(reverse=True)
 for j in scores:scores[j].append(sum(vals[:j-1])-2*(j-2)*W[p])
cost=sum(prices.get(tuple(sorted(map(abs,d))),0) for d in dirs)
for j,L in scores.items():
 upper=sum(sorted(L,reverse=True)[:j])+2*(j//2)*cost
 print(n,j,upper,2*sum(W.values()),'margin',2*sum(W.values())-upper)
 if upper>=2*sum(W.values()):raise ValueError(j)
print('verified lower bound',k+1)
C=json.loads((root/'candidate.json').read_text())
P=list(map(tuple,C['points']))
def line(p,q,t):return (p[0]-t[0])*(q[1]-t[1])==(q[0]-t[0])*(p[1]-t[1])
def legal(P):return all(not line(*tr) for tr in itertools.combinations(P,3))
def holes(P):return [p for p in pts if p not in P and all(not line(p,a,b) for a,b in itertools.combinations(P,2))]
assert C['n']==n and len(set(P))==len(P) and set(P)<=set(pts) and legal(P)
H=holes(P)
assert H==list(map(tuple,C['holes']))
print('uncovered',H,'single completions',[p for p in H if not holes(P+[p])])
S=json.loads((root/'solutions.json').read_text())
if len(S)!=8 or any(len(row)!=20 for row in S):raise ValueError('solution sizes')
for sol in S:
 Q=list(map(tuple,sol))
 assert len(set(Q))==len(Q) and set(Q)<=set(pts) and legal(Q) and not holes(Q)
print('verified',len(S),'solutions of size',len(S[0]))
