"""Independent integer-determinant check for the fixed 16-point core (Python 3)."""
import json
from itertools import combinations, product
from pathlib import Path
from verify import check

def orbit(points):
    for s in (points, [(y,x) for x,y in points]):
        for _ in range(4):
            yield tuple(sorted(s))
            s=[(y,24-x) for x,y in s]

core=sorted({p for seed in ((0,12),(3,6),(9,9)) for (p,) in orbit([seed])})
assert len(core)==16
def col(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])==(c[0]-a[0])*(b[1]-a[1])

def enumerate_additions():
    triples,holes=check(25,core)
    if triples or len(holes)!=56:
        raise ValueError('Core check failed')
    pts=sorted(holes)
    def mask(pred):
        return sum(1<<i for i,p in enumerate(pts) if pred(p))
    single=[mask(lambda p:any(col(a,q,p) for a in core)) for q in pts]
    pair=[[mask(lambda p:col(q,r,p)) for r in pts] for q in pts]
    counts=[0]*7
    solutions=[]
    def visit(chosen,left,options):
        counts[len(chosen)]+=1
        if not left:
            solutions.append(tuple(pts[i] for i in chosen))
            return
        if len(chosen)==6:
            return
        while options:
            bit=options & -options
            options-=bit
            i=bit.bit_length()-1
            blocked=single[i]
            for j in chosen:
                blocked |= pair[i][j]
            visit(chosen+(i,),left & ~blocked,options & ~blocked)
    all_free=(1<<len(pts))-1
    visit((),all_free,all_free)
    print('Legal sets by number of additions:',counts)
    return solutions

if __name__=='__main__':
    solutions=enumerate_additions()
    for a in solutions:
        if len(a)!=6 or check(25,core+list(a))!=([],set()):
            raise ValueError(a)
    reps=sorted({min(orbit(a)) for a in solutions})
    sizes=[len(set(orbit(a))) for a in reps]
    if len(solutions)!=32 or sizes!=[4,8,8,4,8]:
        raise ValueError(sizes)
    java=[tuple(divmod(i,25) for i in json.loads(s[4:]))
          for s in Path('result.txt').read_text(encoding='utf-8-sig').splitlines() if s.startswith('add ')]
    if sorted(java)!=sorted(solutions):
        raise ValueError('Java and Python disagree')
    print('Verified 32 saturated sets, orbit sizes',sizes)
    Path('solutions.json').write_text(json.dumps(dict(core=core,representatives=reps,
        orbit_sizes=sizes,additions=solutions))+'\n')
    from math import comb
    print(comb(22,3),'triples and',625-22,'vacancies checked per solution')
