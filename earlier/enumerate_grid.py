"""Quarter-turn symmetric search. Run python exact.py 25 5."""
import sys
from math import gcd
from itertools import combinations

def search(n,k):

    def rot(p):
        x,y=divmod(p,n)
        return y*n+n-1-x
    orbits=[]
    for p in range(n*n):
        a=[p]
        for _ in range(3): a.append(rot(a[-1]))
        if p==min(a) and len(set(a))==4: orbits.append(a)
    bit=[0]*(n*n)
    for i,a in enumerate(orbits):
        for p in a: bit[p]=1<<i
    def line(p,q):
        x,y=divmod(p,n)
        u,v=divmod(q,n)
        g=gcd(u-x,v-y)
        dx,dy=(u-x)//g,(v-y)//g
        mask=0
        for s in [-1,1]:
            i,j=x+s*dx,y+s*dy
            while 0<=i<n and 0<=j<n:
                if i*n+j!=q: mask|=bit[i*n+j]
                i+=s*dx
                j+=s*dy
        return mask
    m=len(orbits)
    single=[line(a[0],a[1])|line(a[0],a[2])|(1<<i) for i,a in enumerate(orbits)]
    pair=[[0]*m for _ in range(m)]
    for i,j in combinations(range(m),2):
        mask=0
        for q in orbits[j]: mask|=line(orbits[i][0],q)
        pair[i][j]=pair[j][i]=mask


    # New triples either use two old points (cover) or two new ones (compatible).
    compatible=[sum(1<<j for j in range(i+1,m) if not (single[j]>>i&1))
                for i in range(m)]
    counts=[0]*(k+1)
    best=[m+1]*(k+1)
    def visit(a,cover,candidates):
        d=len(a)
        counts[d]+=1
        holes=m-cover.bit_count()
        if holes<best[d]:
            best[d]=holes
            if d==k and holes<=2:
                print(holes*4,[divmod(orbits[j][0],n) for j in a],flush=True)
        if d==k: return
        while candidates:
            bit=candidates&-candidates
            candidates-=bit
            i=bit.bit_length()-1
            mask=cover|single[i]
            row=pair[i]
            for j in a: mask|=row[j]
            visit(a+[i],mask,candidates&compatible[i]&~mask)
    visit([],0,(1<<m)-1)
    print(counts,best)
if __name__=='__main__': search(int(sys.argv[1]),int(sys.argv[2]))
