from verify import expand
from itertools import combinations
from math import gcd
def orbits():
    for x in range(12):
        for y in range(x,13):
            a=expand(25,[(x,y)])
            yield sorted(set(a+[(j,i) for i,j in a]))
def legal(a):
    for i,(x,y) in enumerate(a):
        slopes=set()
        for u,v in a[:i]:
            dx,dy=u-x,v-y
            g=gcd(dx,dy)
            if dx<0 or dx==0 and dy<0:g=-g
            if (dx//g,dy//g) in slopes:return False
            slopes.add((dx//g,dy//g))
    return True
def cases():
    rings=list(orbits())
    e=[p for p in rings if len(p)==8]
    s=[p for p in rings if len(p)==4]
    for a,b in combinations(e,2): yield a+b
    for a,b in combinations(s,2):
        if legal(a+b):
            for c in e:yield a+b+c
if __name__=='__main__':
    for a in cases():
        if legal(a):print(*sorted(25*x+y for x,y in a))
