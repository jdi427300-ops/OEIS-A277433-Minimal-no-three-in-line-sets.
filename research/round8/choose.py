from geometry import *
data={}
for row in open('shifted.txt'):
    s,m,h,*ids=map(int,row.split())
    P=canonical({divmod(i,26) for i in ids})
    data[P]=h
with open('seeds.txt','w') as out:
    for P,h in sorted(data.items(),key=lambda z:(z[1],z[0])):
        print(h,*(26*x+y for x,y in P),file=out)
print(len(data))
