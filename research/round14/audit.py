"""Cross-check the anchored 13-point contradictions using NumPy integer arrays."""
from pathlib import Path
from itertools import combinations
from math import gcd
import sys
import numpy as np

def check(ok, detail):
    if not ok:
        raise ValueError(detail)

def index_lines():
    # Generate an integer equation for the line of every unordered pair.
    L = np.full((676,676), -1, dtype=np.int32)
    groups = {}
    lines = []
    for i,j in combinations(range(676),2):
        x,y = divmod(i,26)
        u,v = divmod(j,26)
        g = gcd(y-v,x-u)
        a,b = (v-y)//g,(x-u)//g
        name = (a,b,a*x+b*y)
        if name not in groups:
            groups[name] = len(lines)
            lines.append(set())
        r = groups[name]
        lines[r].update((i,j))
        L[i,j] = L[j,i] = r
    check(len(lines)==104374, 'line count')
    index = np.array([p for pts in lines for p in pts],dtype=np.int32)
    starts = np.cumsum([0]+[len(r) for r in lines[:-1]])
    return L,index,starts

def main(path):
    L,index,starts = index_lines()
    depth = [min(i//26,i%26,25-i//26,25-i%26) for i in range(676)]
    expected = {a*26+b for a in range(10) for b in range(a,13)}
    active = None
    smallest = 10**15
    with path.open(encoding='ascii') as f:
        for rowno,row in enumerate(f,1):
            h,k,*nums = map(int,row.split())
            if active is None:
                check(h in expected, 'representative')
                expected.remove(h)
                active = h
                V = {p for p in range(676) if p!=h and depth[p]>=max(depth[h],5)}
            check(h==active and (k==-1 or k in V), 'illegal step')
            check(len(nums)==676 and 0<=min(nums) and max(nums)<=10**9, 'weights')
            w = np.array(nums,dtype=np.int64)
            # -1 indexes a final dummy entry of mass zero.
            sums = np.r_[np.add.reduceat(w[index],starts),np.int64(0)]
            if k==-1:
                anchors = [h]
                U = sorted(V)
            else:
                anchors = [h,k]
                U = sorted(p for p in V if L[h,p]!=L[h,k])
            m = 13-len(anchors)
            check(len(U)>=m, 'domain')
            # Build the list at p directly from other possible endpoints.
            U = np.asarray(U)
            ids = L[U[:,None],U]
            scores = -22*w[U]
            for anchor in anchors:
                mixed = L[anchor,U]
                ids[ids==mixed[:,None]] = -1
                scores += 2*sums[mixed]
            ids.sort(axis=1)
            # Keep the last occurrence of each line at each point.
            ids[:,:-1][ids[:,:-1]==ids[:,1:]] = -1
            scores += np.partition(sums[ids],1-m,axis=1)[:,1-m:].sum(axis=1)
            upper = int(np.sort(scores)[-m:].sum()) - 22*sum(nums[i] for i in anchors)
            if k!=-1:
                upper += 2*int(sums[L[h,k]])
                V.remove(k)
            else:
                active = None
            target = 2*sum(nums)
            check(upper<target, rowno)
            smallest = min(smallest,target-upper)
            print(rowno,h,k,len(U),upper,target,target-upper,sep=',')
    check(not expected and active is None, sorted(expected))
    print('PASS',rowno,'minimum margin',smallest,file=sys.stderr)

if __name__=='__main__':
    main(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('steps.txt'))

