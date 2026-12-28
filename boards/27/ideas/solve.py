import sys,math,json,collections
from pathlib import Path
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
for n in map(int,sys.argv[1:]):
 if n != 27: raise ValueError('Use 27')
 path=Path(__file__).resolve().parent
 def orbit(x,y):return tuple(sorted([min(x,n-1-x),min(y,n-1-y)]))
 pts=[(x,y) for x in range(n) for y in range(n)]
 O=collections.Counter(orbit(*p) for p in pts)
 r=len(O); idx={p:i for i,p in enumerate(O)}
 L=[];D={}
 for p,(x,y) in enumerate(O):
  d=collections.defaultdict(list)
  for a,b in pts:
   if (a,b)==(x,y):continue
   u,v=a-x,b-y;g=math.gcd(u,v)*(1 if u>0 or u==0 and v>0 else -1)
   d[u//g,v//g].append(idx[orbit(a,b)])
  for (u,v),Q in d.items():
   s=tuple(sorted((abs(u),abs(v))))
   L.append((p,Q,D.setdefault(s,len(D))))
 for k in range({14:9,17:10,23:12,27:13}[n],3,-1):
  B=3*r+len(D); N=B+1+len(L)
  I=[];J=[];V=[];row=r
  def add(i,j,v):I.append(i);J.append(j);V.append(v)
  for p in range(r):
   add(p,p,-2*(k-2));add(p,2*r+p,k-1);add(p,B,-1)
  for t,(p,Q,d) in enumerate(L):
   add(p,B+1+t,1)
   for q in set(Q):
    for h in [p]+Q:add(row,h,1)
    add(row,r+p,1);add(row,r+q,-1);add(row,2*r+p,-1)
    add(row,3*r+d,-1);add(row,B+1+t,-1);row+=1
  c=[0]*N;c[B]=k
  for (a,b),d in D.items():c[3*r+d]=2*(k//2)*(2 if a==0 or a==b else 4)
  res=linprog(c,A_ub=coo_matrix((V,(I,J)),shape=(row,N)),b_ub=[0]*row,A_eq=[list(O.values())+[0]*(N-r)],b_eq=[n*n],bounds=[(0,None)]*r+[(-100,100)]*(2*r)+[(0,None)]*(len(D))+[(None,None)]+[(0,None)]*len(L),method='highs-ipm')
  print(n,k,res.message if not res.success else res.fun/(2*n*n),flush=True)
  if res.success and res.fun<2*n*n-1e-5:
   X=[round(float(z)*1000000) for z in res.x[:B]]
   (path/'bound-new.json').write_text(json.dumps(dict(n=n,k=k,points=[[x,y,X[i],X[r+i]] for i,(x,y) in enumerate(O)],prices=[[a,b,X[3*r+i]] for (a,b),i in D.items() if X[3*r+i]])))
   break
