"""Verify the 22-point witness qualifies for the restricted problem."""
from itertools import combinations
from prior.verify22 import POINTS,verify
verify()
def counts(points):
    return tuple(sum(f(x-u,y-v) for (x,y),(u,v) in combinations(points,2))
                 for f in (lambda x,y:y==0,lambda x,y:x==0,
                           lambda x,y:x==y,lambda x,y:x==-y))
def require(ok):
    if not ok:raise ValueError('unexpected counts')
require(all(3<=x<=22 and 3<=y<=22 for x,y in POINTS))
c=counts(POINTS)
require(c==(6,8,11,9) and sum(2*t==len(POINTS) for t in c)==1)
print('22-point witness, horizontal/vertical/+1/-1:',c)
from itertools import combinations_with_replacement
profiles=[a for a in combinations_with_replacement(range(7),4) if sum(a)>=22]
require(all(a.count(6)>=2 and 48-2*sum(a)<=4 for a in profiles))
print('12-point candidate profiles, ignoring order:',profiles)

