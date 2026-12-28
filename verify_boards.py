"""Run from any directory with Python 3.10+ and assertions enabled."""
from pathlib import Path
from itertools import combinations,product
import json,sys,subprocess
ROOT=Path(__file__).resolve().parent
def load(name):
    return json.loads((ROOT/name).read_text(encoding="utf-8-sig"))
def verify(n,P,k):
    pts=set(map(tuple,P))
    if len(pts)!=len(P) or len(pts)!=k or any(type(z)!=int or not 0<=z<n for p in pts for z in p):
        raise ValueError((n,'coordinates'))
    def hit(a,b,p):
        return (a[0]-p[0])*(b[1]-p[1])==(a[1]-p[1])*(b[0]-p[0])
    if any(hit(*t) for t in combinations(pts,3)):raise ValueError((n,'triple'))
    for p in set(product(range(n),repeat=2))-pts:
        if not any(hit(a,b,p) for a,b in combinations(pts,2)):raise ValueError((n,p))
def run(name):
    f=ROOT/name
    p=subprocess.run([sys.executable,'-B',f.name],cwd=f.parent,check=True,text=True,stdout=subprocess.PIPE)
    print(name,p.stdout.splitlines()[-1],flush=True)
if __name__=="__main__":
    if not __debug__:raise RuntimeError('Do not disable assertions')
    d=load('earlier/grid25-22/solutions.json')
    sets={13:[load('boards/13/points.json')],25:[d['core']+a for a in d['additions']],
          26:[p['points'] for p in load('catalog.json')],27:[load('boards/27/points.json')]}
    for n in (14,17,23):sets[n]=load(f'boards/{n}/solutions.json')
    for n,k,num in [(13,12,1),(14,12,1),(17,15,1),(23,20,8),(25,22,32),(26,22,12),(27,23,1)]:
        if len(sets[n])!=num:raise ValueError(n)
        for P in sets[n]:verify(n,P,k)
        print(f'PASS n={n}, {num} verified placements of size {k}',flush=True)
    for f in ['boards/13/hand.py','boards/13/audit.py',*[f'boards/{n}/check.py' for n in (14,17,23)],
              'verify_catalog.py','lower/lower.py','boards/27/certificate.py','boards/27/ideas/check.py',
              'boards/27/audit.py','boards/27/next22/audit.py','boards/28/audit.py']:
        run(f)
    print('PASS. Construction, certificate and log checks only. Enumeration and Lean runs are separate.')

