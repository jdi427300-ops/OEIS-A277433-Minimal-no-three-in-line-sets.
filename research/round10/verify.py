"""Check necessary conditions for a 12-point saturated set. Standard library only."""
import json
from collections import defaultdict
from itertools import combinations, product
from math import gcd
from pathlib import Path


POINTS = list(product(range(26), repeat=2))

def index(p):
    x,y = p
    i,j = sorted((min(x,25-x), min(y,25-y)))
    return j*(j+1)//2+i

def key(p, direction):
    # This is only a compression rule. Every actual incidence is tested below.
    x,y = p
    a,b = direction
    if x > 12:
        x,a = 25-x,-a
    if y > 12:
        y,b = 25-y,-b
    if x > y:
        x,y,a,b = y,x,b,a
    if a < 0 or (a == 0 and b < 0):
        a,b = -a,-b
    if x == y and abs(a)>abs(b):
        a,b = abs(b),a if b>=0 else -a
    return x,y,a,b

def all_lines():
    lines = defaultdict(set)
    for (x,y),(u,v) in combinations(POINTS,2):
        d = gcd(u-x,v-y)
        a,b = (u-x)//d,(v-y)//d
        line = lines[a,b,b*x-a*y]
        line.add((x,y))
        line.add((u,v))
    return lines

TYPES = [index(p) for p in POINTS]
DEPTH = [min(x,y,25-x,25-y) for x,y in POINTS]
RADIUS = [(25-2*x)**2+(25-2*y)**2 for x,y in POINTS]
TAXI = [(abs(25-2*x)+abs(25-2*y))//2 for x,y in POINTS]
ZERO = [0]*676
CHAIN21 = ["J21_7_7","J21_8_8","J21_9_9","J21_6_6","Y21_12","Y21_11","Y21_10","Y21_3","U7","V9","V8","V7","W9_10","W8_10","W7_10","W11_12","W10_12","W6_12","W9_12","W7_12","Z10_11","Z9_11","Z8_12","Z8_11","Z7_11","Z7_9","Z6_11","Z5_11","Z5_10","Z5_9","Z5_5","Z4_12","Z4_11","Z4_10","done21"]
SCALE = 10**7
FAMILIES = [(0,1),(1,1),(1,2),(1,3),(2,3)]

def require(ok, message='Bad certificate'):
    if not ok:
        raise ValueError(message)

def make_table():
    rows=[]
    for (a,b,_),line in all_lines().items():
        slope=tuple(sorted((abs(a),abs(b))))
        j=FAMILIES.index(slope) if slope in FAMILIES else 5
        ids=[x*26+y for x,y in line]
        rows.append((j,ids,[key(POINTS[i],(a,b)) for i in ids]))
    require(len(rows)==104374)
    require(sum(len(ids)*(len(ids)-1)//2 for _,ids,_ in rows)==676*675//2)
    return rows

def expand(a):
    require(len(a)==91 and all(type(v) is int for v in a))
    return [a[t] for t in TYPES]

def check(table,data,name,score=ZERO,pair=None,rules=(),central=False,combined=None,excluded=None,singles=()):
    a=data[name]
    w,theta=map(expand,(a['w'],a['theta']))
    fees=a['fees']+[0]
    require(len(fees)==6 and all(type(v) is int and v>=0 for v in fees+w))
    extra={(x,y,u,v):c for x,y,u,v,c in a['extra']}
    require(all(type(c) is int for c in extra.values()))
    active=[not central or d>=3 for d in DEPTH]
    if excluded:
        active=[ok and i not in excluded for i,ok in enumerate(active)]
    z=[expand(vec) for vec in a['z']]
    require(len(z)==len(rules))
    for coeff,(_,_,sense) in zip(z,rules):
        require(all(sense*c>=0 for c in coeff))
    stars=[[] for _ in POINTS]
    gap=0
    for j,ids,keys in table:
        line=[(i,theta[i]+extra.get(k,0)) for i,k in zip(ids,keys) if active[i]]
        if len(line)<2:continue
        for i,c in line:stars[i].append(c)
        # Always include the entire board, even in the central case.
        target=2*(sum(w[i] for i in ids)-fees[j])
        for (i,c),(h,d) in combinations(line,2):
            if any(vec[i] and vec[h] for vec in singles):continue
            rhs=c+d
            if rules:
                for vec,(f,t,sgn) in zip(z,rules):
                    rhs+=vec[i]*f[h]+vec[h]*f[i]
            if pair:
                x,y=POINTS[i]
                u,v=POINTS[h]
                rhs+=SCALE*pair(x-u,y-v)
            gap=max(gap,target-rhs)
    bounds=[]
    for i in range(676):
        if active[i]:
            require(len(stars[i])>=11)
            price=sum(sorted(stars[i],reverse=True)[:11])
            price+=sum(vec[i]*(t-f[i]) for vec,(f,t,sgn) in zip(z,rules))
            bounds.append(price-20*w[i]-SCALE*score[i])
    if combined is not None:
        require(fees[0]==fees[1])
        counts=(combined,0,24,24,24)
    else:
        counts=(12,12,24,24,24)
    budget=12*max(bounds)+2*sum(v*f for v,f in zip(counts,fees))+66*gap
    diff=2*sum(w)-budget
    lower=-((-diff)//SCALE)
    print(name,'gap',gap,'difference',diff,'minimum score',lower,flush=True)
    return lower

def run():
    table=make_table()
    data=json.loads(Path(__file__).with_name('certificates.json').read_text())
    print('Checking',len(table),'lines on',len(POINTS),'points.')
    def test(name,*args,**kwargs):
        return check(table,data,name,*args,**kwargs)
    require(all(x%8==2 for x in RADIUS) and (12*2)%8==0)
    def chain(limit,names,complete=True):
        # Each row refutes its first hypothesis using only already verified facts.
        facts={(tuple(DEPTH),43,-1),(tuple(RADIUS),5584,1)}
        excluded=set()
        singles=[]
        for k,name in enumerate(names):
            rules=[(expand(f),t,s) for f,t,s in data[name]['conditions']]
            final=complete and (k==len(names)-1)
            for vec,t,s in rules[int(not final):]:
                require((tuple(vec),t,s) in facts, 'Unknown premise: '+name)
            require(test(name,rules=rules,combined=limit,central=True,
                         excluded=excluded,singles=singles)>0,name)
            if not final:
                f,t,s=rules[0]
                require(s in [-1,1] and type(t)==int and set(f)<={0,1})
                facts.add((tuple(f),t+s,-s))
                # If f has sum >= 11 then its complement has sum <= 1.
                region=[1-x for x in f] if s==1 else f
                cap=12-(t+1) if s==1 else t-1
                if cap==0:excluded.update(i for i,v in enumerate(region) if v)
                if cap==1:singles.append(region)
        if not complete:
            require({(tuple(int(h<b) for h in DEPTH),bnd,-1) for b,bnd in [(7,8),(10,10)]} <= facts)
            require(excluded=={i for i,j in enumerate(TYPES) if j in (index((3,3)),index((11,11)))})
            print('Verified necessary conditions for 22 principal lines.')
            return
        print('Excluded central 20 x 20 with at most',limit,'principal lines.')
    def moments(prefix,central=False,combined=None):
        options=dict(central=central,combined=combined)
        scores=[('depth',[-v for v in DEPTH]),('depmin',DEPTH),('radius',RADIUS),('radmax',[-v for v in RADIUS]),('taxi',TAXI)]
        targets={'':[-99,5,2119,-10533,81],'inner':[-84,43,2663,-5587,105],'few':[-60,20,4850,-8701,139]}
        for (n,s),target in zip(scores,targets[prefix]):
            require(test(prefix+n,s,**options)>=target)
    moments('')
    require(test('spread',pair=lambda a,b:a*a+b*b)>=337)
    require(test('sprmax',pair=lambda a,b:-a*a-b*b)>=-38566)
    require(test('span',pair=lambda a,b:max(abs(a),abs(b)))>=126)
    require(test('X',rules=[(DEPTH,42,1)],central=True)>0)
    require(test('H',rules=[(RADIUS,6008,-1)],central=True)>0)
    common=[(DEPTH,43,-1),(RADIUS,6000,1)]
    require(test('hard19_0',rules=common,combined=19,central=True)>0)
    print('PASS: at least 20 principal lines in the central 20 x 20.')
    moments('inner',central=True)
    moments('few',combined=12)
    edges={(12,3,2),(12,4,3),(12,5,5),(12,6,6),(12,8,8),(12,9,9),
           (13,6,5),(14,6,4),(15,6,4),(16,6,3),(17,6,3)}
    require({f'edge{b}_{k}_{t}' for b,k,t in edges}=={name for name in data if name.startswith('edge')})
    for name in data:
        if name.startswith('edge'):
            b,k,t=map(int,name[4:].split('_'))
            require(test(name,rules=[([int(h<k) for h in DEPTH],t,1)],combined=b)>0)
    # Sum of squared doubled distances is a multiple of 8, so <= 5587 implies <= 5584.
    require(5587//8*8==5584)
    chain(20,['K5_5_1','K6_6_1','K8_8_1','K9_9_1','K10_10_1','L7_7','L11_11','L6_7','L8_9','N9_10','N7_8','N10_11','O7_9','forbid0','forbid1','forbid2','forbid3','endtypes'])
    chain(21,CHAIN21)
    chain(22,["E22_7_7","E22_10_9","D22_11_11","D22_3_3"],complete=False)
    print('All checks passed.')

if __name__=='__main__':run()
