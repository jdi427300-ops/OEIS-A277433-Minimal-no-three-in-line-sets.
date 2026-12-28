from pathlib import Path
from itertools import combinations, product
from math import comb
import json, re
n=28
k=23
def col(a,b,c):
    return (a[0]-c[0])*(b[1]-c[1])==(a[1]-c[1])*(b[0]-c[0])
p=json.loads(Path(f'candidate{k}.json').read_text(encoding='utf-8-sig'))
G=set(product(range(n),repeat=2))
S=set(map(tuple,p))
assert len(S)==len(p)==k and S<=G and not any(col(*triple) for triple in combinations(S,3))
H=sorted(q for q in G-S if not any(col(a,b,q) for a,b in combinations(S,2)))
assert len(H)==7
java=Path('Near.java').read_text(encoding='utf-8-sig')
assert 'start={'+','.join(str(x*n+y) for x,y in p)+'}' in java
for j in [4,5]:
    log=Path(f'near{j}.log').read_text(encoding='utf-8-sig').strip()
    assert re.fullmatch(f'DONE keep={k-j} tested={comb(k,j)} nodes=[0-9]+',log)
print('PASS',n,k,'remaining',H)

