"""Optional. Search in a scratch directory with NumPy and SciPy installed.
Run python search.py > candidates.txt, then java CheckPairs.java candidates.txt.
Solver versions can change the weights. Verification needs no solver.
"""
import os,sys,time
os.environ['OPENBLAS_NUM_THREADS']='1'
from itertools import combinations
def depth(i):return min(i//26,i%26,25-i//26,25-i%26)
def images(i):
 x,y=divmod(i,26)
 return tuple(26*a+b for x1,y1 in [(x,y),(y,x)] for a in (x1,25-x1) for b in (y1,25-y1))
def canon(i,j):
 return min((min(a,b),max(a,b)) for a,b in zip(images(i),images(j)))
edge=[i for i in range(676) if depth(i)<2]
cases=sorted(set(canon(i,j) for i,j in combinations(edge,2)))

import numpy as np
from math import gcd
from scipy.optimize import minimize
from scipy.sparse import csr_matrix
from collections import defaultdict
def line(i,j):
    x,y=divmod(min(i,j),26)
    u,v=divmod(max(i,j),26)
    d=gcd(u-x,v-y)
    a,b=(u-x)//d,(v-y)//d
    return a,b,b*x-a*y
def setup():
    global A,B,M,ell,ring
    D=defaultdict(set)
    M=np.zeros((676,676),dtype=np.int32)
    for i,j in combinations(range(676),2): D[line(i,j)].update((i,j))
    ii=[];jj=[];star=[[] for i in range(676)]
    ell=[]
    for k,pts in enumerate(sorted(D.values(),key=len,reverse=True)):
        ell.append(len(pts))
        for i in pts:
            ii.append(k);jj.append(i);star[i].append(k)
        for i,j in combinations(pts,2): M[i,j]=M[j,i]=k
    A=csr_matrix((np.ones(len(ii)),(ii,jj)),shape=(len(ell),676))
    M[np.arange(676),np.arange(676)]=len(ell)
    ell=np.array(ell+[0])
    ring=np.array([depth(i) for i in range(676)])
    B={}
    for l in (2,4,6,7,8):
        n=(ell>=l).sum()
        m=max(sum(j<n for j in t) for t in star)
        B[l]=np.array([(t+[len(ell)-1]*m)[:m] for t in star],dtype=np.int32)
        B[l][B[l]>=n]=len(ell)-1
def material(F,U,L):
    C=M[F][:,U]
    ids=B[L][U].copy()
    for a in F:
        ids[ids==M[a,U,None]]=A.shape[0]
    return C,ids
def solve(F,dep=1,mode=6,show=False,iterations=160,avoid=()):
    H,K=F
    F=list(F)
    st=time.perf_counter()
    fixed=M[H,K]
    U=np.flatnonzero((ring>=dep)&(M[H]!=fixed)&(M[K]!=fixed))
    if len(avoid): U=np.setdiff1d(U,avoid)
    c,ids=material(F,U,mode)
    n=(ell>=mode).sum()
    ids[ids>=n]=n
    mix=A[c[0]]+A[c[1]]-csr_matrix((np.full(len(U),10.),(np.arange(len(U)),U)),shape=(len(U),676))
    Z=A[:n]
    base=A[fixed].toarray().ravel()-1
    base[F]-=10
    trace=[]
    def fun(w):
        av=np.r_[Z@w,-1.]
        js=np.take_along_axis(ids,np.argpartition(av[ids],-9,axis=1)[:,-9:],axis=1)
        score=(mix@w+av[js].sum(axis=1)*.5)*10+base@w
        excess=np.maximum(score+22,0)
        val=excess@excess
        trace.append((val,score.max(),w.sum()))
        if val<1.e-10:return val,np.zeros(676)
        dv=np.bincount(js.ravel(),weights=np.repeat(excess,9),minlength=n)[:n]
        grad=20*(mix.T@excess+.5*(Z.T@dv))+2*base*excess.sum()
        return val,grad
    opt=minimize(fun,np.ones(676),jac=True,method='L-BFGS-B',bounds=[(0,None)]*676,options={'maxiter':iterations,'ftol':1.e-15,'maxcor':10})
    w=opt.x
    def upper(L):
        a=np.r_[A@w,-1.]
        m=material(F,U,L)[1]
        vals=mix@w+np.partition(a[m],-9,axis=1)[:,-9:].sum(axis=1)*.5
        return 1+(base@w+np.sort(vals)[-10:].sum())/w.sum()
    val=upper(2)
    if show: print(F,mode,round(time.perf_counter()-st,3),len(trace),trace[-1],round(val,6),flush=True)
    return val,w

def seal(F,avoid,dep=0,its=65):
    for L in (4,2):
        v,w=solve(F,dep,L,False,its,avoid)
        if v<.999999:
            a=np.rint(w*1.e6/w.mean()).astype('int64').tolist()
            return a
        if v>1.01:break
def order(F):
    return (sum(sum(1 for u in images(p) if u<3) for p in F),-min(max(min(i//26,25-i//26),min(i%26,25-i%26)) for i in F),F)

if __name__=='__main__':
    setup()
    todo=sorted([f for f in cases if all(depth(i)==0 for i in f)],key=order)
    ban=[set() for _ in range(676)]
    # Prove outermost pairs first. Schedule difficult ones for a later pass.
    while todo:
        fail=[]
        for F in todo:
            avoid=ban[F[0]]|ban[F[1]]
            a=seal(F,list(avoid))
            if a:
                print(*F,*a)
                for i,k in zip(*map(images,F)):
                    ban[i].add(k)
                    ban[k].add(i)
            else:
                fail.append(F)
        if len(todo)==len(fail):
            raise RuntimeError(f'{len(fail)} pairs still need weights')
        todo=fail
    # Only now can we exclude the remaining first-ring sites.
    for count in (1,2):
        more=[f for f in cases if sum(depth(i) for i in f)==count]
        for F in sorted(more,key=order):
            a=seal(F,[],1)
            if not a: raise RuntimeError(f'no weights for {F}')
            print(*F,*a)
