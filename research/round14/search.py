import os,sys,time,json
os.environ['OPENBLAS_NUM_THREADS']='1'
from itertools import combinations
def depth(i):return min(i//26,25-i//26,i%26,25-i%26)
def rank(i):return (depth(i),max(min(i//26,25-i//26),min(i%26,25-i%26)),i)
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
    for l in (2,4):
        n=(ell>=l).sum()
        m=max(sum(j<n for j in t) for t in star)
        B[l]=np.array([(t+[len(ell)-1]*m)[:m] for t in star],dtype=np.int32)
        B[l][B[l]>=n]=len(ell)-1
def material(F,U,L):
    C=M[F][:,U]
    ids=B[L][U].copy()
    for a in F:
        ids[ids==M[a,U,None]]=A.shape[0]
    incidence=np.zeros(676)
    incidence[U]=1
    active=np.r_[(A@incidence)>=2,False]
    ids[~active[ids]]=A.shape[0]
    return C,ids
def solve(F,dep=1,mode=6,show=False,iterations=160,avoid=()):
    H=F[0];k=13-len(F);d=k-1
    F=list(F)
    st=time.perf_counter()
    if len(F)==2:
        K=F[1];fixed=M[H,K]
        U=np.flatnonzero((ring>=dep)&(M[H]!=fixed)&(M[K]!=fixed))
    else:
        U=np.flatnonzero((ring>=dep)&(np.arange(676)!=H))
    if len(avoid): U=np.setdiff1d(U,avoid)
    c,ids=material(F,U,mode)
    n=(ell>=mode).sum()
    ids[ids>=n]=n
    mix=sum(A[y] for y in c)-csr_matrix((np.full(len(U),11.),(np.arange(len(U)),U)),shape=(len(U),676))
    Z=A[:n]
    base=A[fixed].toarray().ravel()-1 if len(F)==2 else -np.ones(676)
    base[F]=0
    trace=[]
    def fun(w):
        av=np.r_[Z@w,0.]
        js=np.take_along_axis(ids,np.argpartition(av[ids],-d,axis=1)[:,-d:],axis=1)
        score=(mix@w+av[js].sum(axis=1)*.5)*k+base@w
        excess=np.maximum(score+10,0)
        val=excess@excess
        trace.append((val,score.max(),w.sum()))
        if val<1.e-10:return val,np.zeros(676)
        dv=np.bincount(js.ravel(),weights=np.repeat(excess,d),minlength=n)[:n]
        grad=2*k*(mix.T@excess+.5*(Z.T@dv))+2*base*excess.sum()
        return val,grad
    opt=minimize(fun,np.ones(676),jac=True,method='L-BFGS-B',bounds=[(0,None)]*676,options={'maxiter':iterations,'ftol':1.e-15,'maxcor':10})
    w=opt.x
    def upper(L):
        a=np.r_[A@w,0.]
        m=material(F,U,L)[1]
        vals=mix@w+np.partition(a[m],-d,axis=1)[:,-d:].sum(axis=1)*.5
        return 1+(base@w+np.sort(vals)[-k:].sum())/w.sum()
    val=upper(2)
    if show: print(F,mode,round(time.perf_counter()-st,3),len(trace),trace[-1],round(val,6),flush=True)
    return val,w

def attempt(F,avoid,dep):
    for prec in (4,2):
        v,w=solve(F,dep,prec,False,55 if prec==4 else 95,avoid)
        if v<.999995:
            return np.rint(w*1.e5/w.mean()).astype('int64').tolist()
        if v>1.08 or len(F)==1: break
    return None
def certify(h):
    dep=max(5,depth(h))
    pos=sorted([i for i in range(676) if depth(i)>=dep and i!=h],key=rank)
    off=[]
    data=[]
    for j,k in enumerate(pos):
        if j%16==0 or len(pos)-j<18:
            w=attempt([h],off,dep)
            if w:
                data.append([h,-1,*w])
                return data,True
        if len(pos)-j<12:
            return data,True
        w=attempt([h,k],off,dep)
        if not w: return (h,k,j),False
        data.append([h,k,*w])
        off.append(k)
    return data,True
if __name__=='__main__':
    setup()
    st=time.perf_counter()
    with open('candidates.txt','x') as f:
        for a in [5,4,3,6,0,1,2,7,8,9]:
            for b in range(a,13):
                h=26*a+b
                data,good=certify(h)
                if not good:
                    print("FAILED",data,flush=True)
                else:
                    for row in data:print(*row,file=f)
                    f.flush()
                    print(h,len(data),round(time.perf_counter()-st,1),flush=True)

