from engine import N,K, setup,solve,depth,np
from itertools import combinations
import time
def images(p):
    x,y=divmod(p,N)
    return [a*N+b for u,v in [(x,y),(y,x)] for a in [u,N-1-u] for b in [v,N-1-v]]
def orbit(h,k):
    return {tuple(sorted((a,b))) for a,b in zip(images(h),images(k))}
def weights(F,dep):
    for mode,its in ((4,60),(3,180),(2,140)):
        v,w=solve(F,dep,mode,False,its)
        if v<0.99999:
            # Ignore weights on anchors, whose contribution cancels exactly
            w[F]=0
            return np.rint(1e6*w/w.mean()).astype('int64').tolist()
        if v>1.04 and its>=200:break
    return None
def cases():
    edge=[i for i in range(N*N) if depth(i)==0]
    yield from sorted({min(orbit(h,k)) for h,k in combinations(edge,2)})
    for a in range((N-(K+1)//2)//2+1):
        for b in range(a,(N-1)//2+1):yield N*a+b,-1
if __name__=='__main__':
    setup()
    start=time.time()
    jobs=list(cases())
    print('jobs',len(jobs),flush=True)
    with open(f'rows-{N}-{K}.txt','w') as out:
        for i,(h,k) in enumerate(jobs):
            w=weights([h,k] if k>=0 else [h],0 if k>=0 else max(depth(h),1))
            if w is not None: print(h,k,*w,file=out,flush=True)
            else:print('FAILED',i,h,k,flush=True)
            if i%100==0:print(i,time.time()-start,flush=True)
    print('done',time.time()-start)
