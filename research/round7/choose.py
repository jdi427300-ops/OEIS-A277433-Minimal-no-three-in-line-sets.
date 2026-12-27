from geometry import *
def select(n):
    cores={}
    for row in Path(f'c{n}.txt').read_text().splitlines():
        m,h,*p=map(int,row.split())
        q=canonical([divmod(i,26) for i in p])
        cores[q]=h
    with open(f'in{n}.txt','w') as f:
        for p,h in sorted(cores.items(),key=lambda t:(t[1],t[0])):
            print(h,*(26*x+y for x,y in p),file=f)
    print(n,len(cores))
for n in [14,16]:select(n)
