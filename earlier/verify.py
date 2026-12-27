from itertools import combinations,product
def expand(n,seeds):
    points=[]
    for x,y in seeds:
        for _ in range(4):
            points.append((x,y))
            x,y=y,n-1-x
    return points

def check(n,points):
    grid=set(product(range(n),repeat=2))
    assert len(set(points))==len(points) and set(points)<=grid
    def aligned(a,b,c):
        return (b[0]-a[0])*(c[1]-a[1])==(c[0]-a[0])*(b[1]-a[1])
    triples=[t for t in combinations(points,3) if aligned(*t)]
    pairs=list(combinations(points,2))
    holes={p for p in grid-set(points) if not any(aligned(a,b,p) for a,b in pairs)}
    return triples,holes
if __name__=='__main__':
    seeds=[(10,13),(7,16),(8,13),(9,9),(10,12)]
    holes={(22,18),(2,6),(6,22),(18,2)}
    points=expand(25,seeds)
    if check(25,points)!=([],holes):
        raise ValueError("Unexpected 20-point result")
    full=points+sorted(holes)
    if check(25,full)!=([],set()) or {(y,24-x) for x,y in full}!=set(full):
        raise ValueError("Invalid 24-point certificate")
    print("20 points: 4 free sites",sorted(holes))
    print("24 points: 0 collinear triples, all 601 vacant sites blocked")
