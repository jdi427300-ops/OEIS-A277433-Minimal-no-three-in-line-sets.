from geometry import *
data={}
for row in open('rect.txt'):
    s,m,h,*ids=map(int,row.split())
    P=canonical({divmod(i,26) for i in ids})
    data[P]=h
for row in open('seeds.txt'):
    h,*p=map(int,row.split())
    data.pop(tuple(divmod(i,26) for i in p),None)
with open('more.txt','w') as out:
    for P,h in sorted(data.items(),key=lambda z:(z[1],z[0])):
        print(h,*(26*x+y for x,y in P),file=out)
print(len(data))
