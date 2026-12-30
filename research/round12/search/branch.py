from pair import *
from scipy.sparse import hstack
from scipy.optimize._highspy._core import _Highs
from collections import defaultdict
def setup():
 D=defaultdict(list)
 for i,j in combinations(range(676),2):
    L=line(i,j)
    if L in D:continue
    D[L]=grid(L)
 return D
def test(D,F,group,tag):
 depth=0
 st=time.time()
 fixed=D[line(*F)]
 U=np.array([i for i in range(676) if i not in fixed and min(i//26,i%26,25-i//26,25-i%26)>=depth])
 M=np.zeros(676,bool);M[U]=True
 assert sum(F)==675
 U=U[U<338]
 fold=csr_matrix((np.ones(677),(np.arange(677),np.r_[np.minimum(np.arange(676),675-np.arange(676)),338])),shape=(677,339))
 anchor=[[D[line(p,a)] for a in F] for p in U]
 cand=[];L=[];col=[]
 for key,g in D.items():
    if any(i in g for i in F):continue
    pts=[i for i in g if M[i]]
    if len(pts)<2:continue
    col.extend(g);L.extend([len(cand)]*len(g));cand.append(pts)
 A=csr_matrix((np.ones(len(L)),(L,col)),shape=(len(cand),676))
 t=defaultdict(list)
 for j,R in enumerate(cand):
    for i in R:t[i].append(j)
 B=np.full((len(U),max(map(len,t.values()))),len(cand))
 for j,i in enumerate(U):B[j,:len(t[i])]=t[i]
 X=np.zeros((len(U),677));X[:,-1]=-1
 for j,p in enumerate(U):
    X[j,p]-=10
    for linep in anchor[j]:X[j,linep]+=1
 maskG=np.array([p in group or 675-p in group for p in U])
 X=csr_matrix(np.c_[X,maskG.astype(float)])
 lp=_Highs();lp.setOptionValue('output_flag',False);lp.setOptionValue('threads',1)
 cost=np.zeros(677);cost[-1]=10;cost[fixed]=1
 cost=np.r_[cost,-1]
 from scipy.sparse import block_diag
 fold=block_diag([fold,csr_matrix([[1.]])],format="csr")
 lp.addCols(340,fold.T@cost,np.zeros(340),np.full(340,np.inf),0,np.zeros(341,dtype='int32'),np.array([],dtype='int32'),np.zeros(0))
 lp.addRow(1,1,338,np.arange(338,dtype='int32'),np.full(338,2.))
 z=np.r_[np.ones(676)/676,0.,0.]
 for k in range(24):
    values=np.r_[A@z[:676],-1][B]
    js=np.take_along_axis(B, np.argpartition(values,-9,axis=1)[:,-9:],axis=1)
    gap=X@z+(A@z[:676])[js].sum(axis=1)/2
    if cost@z+10*max(0,max(gap))<.999999:
        w=np.rint(z[:676]*10**10).astype('int64').tolist()
        with open(f'branch{F[0]}_{tag}.json','w') as f:json.dump(dict(F=F,w=w,depth=depth,group=group),f)
        return True
    mask=np.where(gap>1e-9)[0]
    if not len(mask):break
    Z=csr_matrix((np.ones(9*len(mask))*.5,(np.repeat(np.arange(len(mask)),9),js[mask].ravel())),shape=(len(mask),len(cand)))
    m=X[mask]+hstack((Z@A,csr_matrix((len(mask),2))),format='csr')
    m=(m@fold).tocsr()
    nr=m.shape[0];lp.addRows(nr,np.full(nr,-np.inf),np.zeros(nr),m.nnz,m.indptr,m.indices,m.data)
    lp.run();z=fold@np.array(lp.getSolution().col_value)
    print(F,k,cost@z,round(time.time()-st,1),nr,flush=True,file=open('group.log','a'))
    if cost@z>1:break
if __name__=='__main__':
 D=setup()
 def solve(i,g):
    if not g:return
    tag=f"{g[0]}-{g[-1]}"
    if os.path.isfile(f'branch{i}_{tag}.json'):return
    ok=test(D,(i,675-i),g,tag)
    print(i,g,ok,flush=True)
    if not ok and len(g)>1:
        h=len(g)//2
        solve(i,g[:h])
        solve(i,g[h:])
 for i,g,k in [(0,list(range(1,26)),3),(1,[0]+list(range(2,26)),6),(1,[26*x for x in range(1,25)],6)]:
    for j in range(0,len(g),k):solve(i,g[j:j+k])

