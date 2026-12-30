"""Check that the restricted problem is nonempty."""
from prior.verify22 import POINTS,verify
if __name__=='__main__':
    verify()
    d=min(min(x,y,25-x,25-y) for x,y in POINTS)
    if d!=4: raise ValueError('unexpected minimum depth')
    print('All 22 points lie in [4,21]^2. None lies in the outer two layers.')

    from prior.verify22 import check
    from pathlib import Path
    import json
    counts=[]
    for row in json.loads((Path(__file__).parent/'prior/catalog.json').read_text(encoding='utf-8-sig')):
        points=[tuple(p) for p in row['points']]
        if row['id']!=1+len(counts) or len(points)!=22 or not all(check(points).values()):
            raise ArithmeticError('Invalid 22-point witness')
        counts.append(sum(min(x,y,25-x,25-y)<2 for x,y in points))
    if counts!=[0,1,3,0,0,0,0,6,6,6,6,6]:raise ArithmeticError('Unexpected counts')
    print('Outer two layers for the 12 catalog entries:',counts)

