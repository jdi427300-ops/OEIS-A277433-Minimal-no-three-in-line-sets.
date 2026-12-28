"""Cross-check translation coverage, seed validity and the discovery log.
This audits the search inputs, not the Java search tree."""
from pathlib import Path
from itertools import combinations, product
import json
import re
from verify import col

def lines(name):
    b=Path('search',name).read_bytes()
    return b.decode('utf-16' if b.startswith(b'\xff\xfe') else 'utf-8-sig').splitlines()

board=set(product(range(27),repeat=2))
expected=set()
for ids in ([222,273,274,301,303,325,327,348,350,372,374,401,402,453],
            [0,10,87,140,150,237,260,265,675,665,588,535,525,438,415,410]):
    core={divmod(i,26) for i in ids}
    assert len(core)==len(ids) and not any(col(*t) for t in combinations(core,3))
    assert {(y,x) for x,y in core}=={(25-x,25-y) for x,y in core}==core
    for dx,dy in product(range(-26,27),repeat=2):
        s=frozenset((x+dx,y+dy) for x,y in core)
        if s<=board: expected.add(s)
seen=set()
rows=lines("all22.log")+lines("corner.log")[-1:]
for line in rows:
    s=frozenset(divmod(i,27) for i in json.loads(line.split('seed=')[1]))
    assert s in expected
    left=board-set(s)
    for a,b in combinations(s,2):
        left={p for p in left if not col(a,b,p)}
    assert len(left)==(260 if line.startswith("DONE") else int(re.match(r'h=(\d+)',line)[1]))
    for t in (s,frozenset((y,x) for x,y in s)):
        seen.add(t)
        seen.add(frozenset((26-x,26-y) for x,y in t))
assert seen==expected
p={tuple(i) for i in json.loads(Path('points.json').read_text(encoding='utf-8-sig'))}
assert p=={divmod(i,27) for i in json.loads(lines('center.log')[-1].split('holes=0 ')[1])}
assert any(s<=p and len(s)==14 for s in seen)
print('PASS',len(rows),'representatives,',len(seen),'translates. Discovery log matches points.json.')

