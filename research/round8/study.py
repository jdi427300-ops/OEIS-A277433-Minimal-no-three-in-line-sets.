from geometry import *
def parse(f):
    return {frozenset(divmod(i,26) for i in json.loads(row[row.index('['):])) for row in open(f+'.log') if row.startswith('n=')}
def load(f):
    return [frozenset(divmod(i,26) for i in map(int,s.split()[1:])) for s in open(f+'.txt')]
def col(a,b,r):return (b[0]-a[0])*(r[1]-a[1])==(r[0]-a[0])*(b[1]-a[1])
def ends(P):
    H=holes(P)
    def legal(t):
        return not any(col(a,b,c) for a,b in combinations(t,2) for c in P) and not any(col(*t0) for t0 in combinations(t,3))
    return [len(P)+k for k in range(len(H)+1) for t in combinations(H,k) if legal(t) and not any(legal(t+(p,)) for p in H-set(t))]
D=load('combined')
R=parse('extra')|parse('extras')
Y=parse('five')
def reps(boards):return sorted(set(map(canonical,boards)))

