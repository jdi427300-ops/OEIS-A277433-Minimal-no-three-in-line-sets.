"""Check the fixed-pair exclusions from first principles, with integers only."""
from collections import defaultdict, Counter
from itertools import combinations
from math import gcd
from pathlib import Path
import json
from classes import cases, depth, canon, edge

ROOT = Path(__file__).resolve().parent
G = range(676)

def require(cond, info):
    if not cond:
        raise ValueError(info)

def line(i,j):
    x,y = divmod(min(i,j),26)
    u,v = divmod(max(i,j),26)
    d = gcd(u-x,v-y)
    a,b = (u-x)//d,(v-y)//d
    return (a,b,b*x-a*y)

def lines():
    D = defaultdict(set)
    for i,j in combinations(G,2):
        D[line(i,j)].update((i,j))
    return {L:tuple(g) for L,g in D.items()}

def ints(arr):
    return len(arr)==676 and all(type(n) is int and n>=0 for n in arr)

def check(D, data):
    H,K = data['F']
    dep = data.get('depth',0)
    require(type(dep) is int and dep in (0,1) and ((H,K) in cases or (54<=H<=64 and H+K==675)),'invalid branch')
    w = data['w']
    require(ints(w),'invalid weights')
    fixed = D[line(H,K)]
    corner = data.get("corner",False)
    require(not corner or (H,K)==(0,675),'corner branch')
    eligible = [p not in fixed and depth(p)>=dep and
                (not corner or depth(p)>0 or p in (25,650)) for p in G]
    U = [p for p in G if eligible[p]]
    special = 't' in data
    if special:
        t = data['t']
        require(ints(t) and data['rays']==[],'invalid prices')
        extra = {(p,a,b):v for p,a,b,v in data['extra']}
        require(all(type(v) is int and v>=0 for v in extra.values()),'invalid extras')
    # All quantities below are doubled, including the per-pair deficit.
    deficit = 0
    prices = [[] for _ in G]
    for (a,b,k),points in D.items():
        if H in points or K in points:
            continue
        valid = [p for p in points if eligible[p]]
        if len(valid)<2:
            continue
        mass = sum(w[p] for p in points)
        if special:
            vals = []
            for p in valid:
                val = 2*(t[p]+extra.get((p,a,b),0))
                vals.append(val)
                prices[p].append(val)
            deficit = max(deficit,2*mass-sum(sorted(vals)[:2]))
        else:
            for p in valid:
                prices[p].append(mass)
    scores = []
    for p in U:
        mixed = sum(w[q] for h in (H,K) for q in D[line(p,h)])
        scores.append(2*(mixed-10*w[p])+sum(sorted(prices[p],reverse=True)[:9]))
    fixed_cost = 2*(sum(w[q] for q in fixed)-10*(w[H]+w[K]))
    pool = sorted(scores,reverse=True)
    bound = sum(pool[:10])
    if 'group' in data:
        group = set(data['group'])
        require(all(p in G and depth(p)==0 and eligible[p] for p in group),'bad group')
        best = max(v for p,v in zip(U,scores) if p in group or 675-p in group)
        bound = min(bound,sum(pool[:9])+best)
    upper = fixed_cost + bound + 45*deficit
    total = 2*sum(w)
    require(upper<total, (H,K,dep,upper,total))
    return upper,total,deficit

if __name__=='__main__':
    D = lines()
    print('lines',len(D),'edge pairs',len(edge)*(len(edge)-1)//2,'classes',len(cases))
    require(len(edge)==192 and len(cases)==2353,'class count')
    # A triangular fundamental region for antipodal pairs under D4.
    expected = {(26*x+y,675-26*x-y) for x in (0,1,2) for y in range(x,13)}
    require(expected=={canon(i,675-i) for i in G if depth(i)<3},'symmetry mismatch')
    seen = set()
    cover = {0:set(),1:set()}
    corners = set()
    paths = sorted(ROOT.glob('anti*.json'))+sorted(ROOT.glob('branch*.json'))+[
        ROOT/'corner0_c.json',ROOT/'p1,233_2.json']
    print('certificate H K depth upper total gap deficit')
    for path in paths:
        data = json.loads(path.read_text(encoding='utf-8-sig'))
        H,K = data['F']
        dep = data.get('depth',0)
        upper,total,g = check(D,data)
        print(path.name,H,K,dep,upper,total,total-upper,g,flush=True)
        if 'group' not in data:
            require(not data.get('corner') and (H,K) not in seen,'unexpected')
            require(dep==int(H in (0,1) and H+K==675),'depth')
            seen.add((H,K))
        else:
            require(H in cover and K==675-H and dep==0,'wrong anchors')
            s = corners if data.get('corner') else cover[H]
            for p in data['group']:
                s.update([p,675-p])
                if H==0: # transpose fixes both corners
                    t = p%26*26+p//26
                    s.update([t,675-t])
    require(seen==expected|{(1,233)},'missing primary cases')
    for h in (0,1):
        rest = {p for p in G if depth(p)==0 and p not in D[line(h,675-h)]}
        missed = rest-cover[h]
        if h==0:
            require(missed<={25,650} and missed<=corners,'corner coverage')
        else:
            require(not missed,'edge coverage')
        print('H',h,'extra outer sites',len(rest),'special corner sites',len(missed))
    pairs = [f for f in combinations(edge,2) if canon(*f) in seen]
    require(len(pairs)==104 and sum(i+j==675 for i,j in pairs)==96,'orbit sizes')
    anti = [(p,675-p) for p in range(338) if depth(p)<3]
    require(len(anti)==138 and all(canon(*pair) in seen for pair in anti),'antipodes')
    print('PASS',len(paths),'certificates,',len(seen),'classes,',len(anti)+8,'pairs')
    print('Within the first two rings:',len(pairs),'excluded pairs,',len(set(cases)-seen),'remaining classes')
