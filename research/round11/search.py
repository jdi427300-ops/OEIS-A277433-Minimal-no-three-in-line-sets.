"""Optional search for one new certificate. Uses SciPy 1.18.1 and NumPy 2.5.5.
Example: python search.py 2 12
Only the integer checks in verify.py determine whether a candidate is accepted.
"""
import sys,os,time,json
os.environ['OPENBLAS_NUM_THREADS']='1'

import numpy as np
from scipy.sparse import coo_matrix,csr_matrix

from itertools import combinations
from math import gcd

def line(p,q):
 x,y=divmod(p,26);a,b=divmod(q,26);a-=x;b-=y
 d=gcd(a,b)*(1 if a>0 or (a==0 and b>0) else -1)
 a//=d;b//=d
 return a,b,b*x-a*y
def grid(L):
 a,b,k=L
 if not a:return list(range(k*26,k*26+26))
 return [26*x+(b*x-k)//a for x in range(26) if (b*x-k)%a==0 and 0<=b*x-k<26*a]
def make(l,cut):
 P=[26*x+y for x in range(l,26-l) for y in range(l,26-l)]
 V={};K={};pairs=[];R=[];C=[];W=[]
 def put(i,j,v):R.append(i);C.append(j);W.append(v)
 for p,q in combinations(P,2):
    L=line(p,q)
    if L not in V:V[L]=grid(L)
    B=V[L]
    i=len(pairs)
    pairs.append((p,q,len(B)))
    for h in B:put(i,h,1)
    for h in (p,q):
        put(i,676+h,-1)
        if max(map(abs,L[:2]))<=cut:
            col=K.setdefault((h,*L[:2]),1352+len(K))
            put(i,col,-1)
 A=coo_matrix((W,(R,C)),shape=(len(pairs),1352+len(K)+1)).tocsr()
 return P,V,K,A,np.array(pairs).T
def solve(data,H,tag):
 P,V,K,A,(u,v,lens)=data
 now=time.time()
 R=[];C=[];W=[];anch={};rays={}
 def put(i,j,v):R.append(i);C.append(j);W.append(v)
 U=[p for p in P if p!=H]
 for i,p in enumerate(U):
    L=anch[p]=line(p,H)
    if L not in V:V[L]=grid(L)
    rays.setdefault(L,len(rays))
    put(i,p,-10);put(i,676+p,10);put(i,A.shape[1]-1,-1)
    for h in V[L]:put(i,h,1)
    put(i,A.shape[1]+rays[L],-1)
 ids={p:i for i,p in enumerate(U)}
 for (p,a,b),j in K.items():
    if p!=H and (a,b)!=anch[p][:2]:put(ids[p],j,1)
 from scipy.sparse import vstack,hstack
 B=coo_matrix((W,(R,C)),shape=(len(U),A.shape[1]+len(rays))).tocsr()
 mat=vstack([hstack([A,csr_matrix((len(u),len(rays)))]),B],format='csr')
 active=np.r_[np.array([p!=H and q!=H and anch[p]!=anch[q] for p,q in zip(u,v)]),np.ones(len(U),bool)]
 keep=active & np.r_[lens>=13,np.ones(len(U),bool)]
 cost=np.zeros(mat.shape[1]);cost[A.shape[1]-1]=11;cost[A.shape[1]:]=1;cost[H]=10
 norm=np.zeros_like(cost);norm[:676]=1
 from scipy.optimize._highspy._core import _Highs
 lp=_Highs()
 lp.setOptionValue('output_flag',False)
 lp.setOptionValue('threads',1)
 lp.setOptionValue('solver','simplex')
 lp.setOptionValue('simplex_strategy',1)
 n=len(cost)
 lp.addCols(n,cost,np.zeros(n),np.full(n,np.inf),0,np.zeros(n+1,dtype='int32'),np.array([],dtype='int32'),np.zeros(0))
 lp.addRow(1,1,676,np.arange(676,dtype='int32'),np.ones(676))
 sel=keep
 for k in range(30):
    m=mat[sel]
    nr=m.shape[0]
    lp.addRows(nr,np.full(nr,-np.inf),np.zeros(nr),m.nnz,m.indptr,m.indices,m.data.astype(float))
    lp.run()
    z=np.array(lp.getSolution().col_value)
    value=cost@z
    val=mat@z;bad=np.where((val>1e-9)&active&~keep)[0]
    print(tag,k,value,len(bad),round(time.time()-now,1),flush=True)
    if not len(bad) or value>=1.00001:break
    ids=bad[val[bad].argsort()[-1600:]]
    sel=ids;keep[ids]=True
 if value<.999999 and not len(bad):
    Z=np.rint(z*10**11).astype('int64').tolist()
    d=dict(H=H,w=Z[:676],t=Z[676:1352],extra=[[*key,Z[j]] for key,j in K.items() if Z[j]],rays=[[*key[:2],Z[A.shape[1]+j]] for key,j in rays.items() if Z[A.shape[1]+j]])
    from verify import check
    check(d,*divmod(H,26))
    with open(tag+'.json','w') as f:json.dump(d,f)
    return True
 return False

if __name__=='__main__':
 a,b=map(int,sys.argv[1:])
 if not 0<=a<=10 or not a<=b<=12:raise ValueError('need 0 <= a <= 10, a <= b <= 12')
 tag=f'candidate_{a}_{b}'
 if not solve(make(max(a,2),1 if a>=4 else 2),26*a+b,tag):
    raise SystemExit('No certificate found with these settings')
 print('Verified',tag+'.json')

