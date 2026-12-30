import sys,os,time,json,warnings
os.environ['OPENBLAS_NUM_THREADS']='1'
sys.path.insert(0,'../tmp/scientific')
import numpy as np
from scipy.sparse import coo_matrix,csr_matrix
from scipy.optimize import linprog
from itertools import combinations
from math import gcd
warnings.filterwarnings('ignore')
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
def solve(data,F,tag,depth=0,omit=()):
 P,V,K,A,(u,v,lens)=data
 now=time.time()
 R=[];C=[];W=[];anch={};rays={}
 def put(i,j,v):R.append(i);C.append(j);W.append(v)
 fixed=[h for p,q in combinations(F,2) for h in V[line(p,q)]]
 dead=set(fixed)|set(omit)|set(F)
 U=[p for p in P if p not in dead and min(p//26,p%26,25-p//26,25-p%26)>=depth]
 nfree=12-len(F)
 for i,p in enumerate(U):
    anch[p]={line(p,H) for H in F}
    put(i,p,-10);put(i,676+p,nfree-1);put(i,A.shape[1]-1,-1)
    for L in anch[p]:
        rays.setdefault(L,len(rays))
        for h in V[L]:put(i,h,1)
        put(i,A.shape[1]+rays[L],-1)
 ids={p:i for i,p in enumerate(U)}
 for (p,a,b),j in K.items():
    if p in ids and all(L[:2]!=(a,b) for L in anch[p]):put(ids[p],j,1)
 from scipy.sparse import vstack,hstack
 B=coo_matrix((W,(R,C)),shape=(len(U),A.shape[1]+len(rays))).tocsr()
 mat=vstack([hstack([A,csr_matrix((len(u),len(rays)))]),B],format='csr')
 active=np.r_[np.array([p in ids and q in ids and not anch[p]&anch[q] for p,q in zip(u,v)]),np.ones(len(U),bool)]
 keep=active & np.r_[lens>=13,np.ones(len(U),bool)]
 cost=np.zeros(mat.shape[1]);cost[A.shape[1]-1]=nfree;cost[A.shape[1]:]=1
 np.add.at(cost,fixed,1)
 cost[F]-=10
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
    print(tag,k,value,len(bad),round(time.time()-now,1),file=open('pair.log','a'))
    if not len(bad) or value>=1.00001:break
    ids=bad[val[bad].argsort()[-3300:]]
    sel=ids;keep[ids]=True
 if value<.999999 and not len(bad):
    Z=np.rint(z*10**11).astype('int64').tolist()
    d=dict(F=F,w=Z[:676],t=Z[676:1352],extra=[[*key,Z[j]] for key,j in K.items() if Z[j]],rays=[[*key,Z[A.shape[1]+j]] for key,j in rays.items() if Z[A.shape[1]+j]])
    json.dump(d,open(tag+'.json','w'))
    return True
 return False
if __name__=='__main__':
 data=make(0,int(sys.argv[1]))
 for ex in sys.argv[2:]:
    F=list(map(int,ex.split(',')))
    solve(data,F,'p'+ex+'_'+sys.argv[1])

