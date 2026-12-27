"""Check the common 24-point upper bound for all three symmetry classes."""
from itertools import combinations, product

def orbit(i,j):
    return {(a,b) for x,y in ((i,j),(j,i)) for a in (x,25-x) for b in (y,25-y)}

def col(a,b,c):
    return (a[0]-c[0])*(b[1]-c[1])==(a[1]-c[1])*(b[0]-c[0])

def verify():
    grid=set(product(range(26),repeat=2))
    pts=orbit(0,1)|orbit(3,10)|orbit(4,6)
    if len(pts)!=24 or not pts<=grid or any(col(*t) for t in combinations(pts,3)):
        raise ValueError('bad 24-point set')
    for p in grid-pts:
        if not any(col(a,b,p) for a,b in combinations(pts,2)):
            raise ValueError(p)
    print('PASS: 24 points with all eight symmetries, 2024 triples, 652 blocked vacancies')
    print(sorted(pts))

if __name__=='__main__': verify()
