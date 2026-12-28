"""Exercise the same code on the 12 x 12 board with known minimum 10.
Only change the board constants. Keep generated Java files in an isolated directory."""
from pathlib import Path
import subprocess, re, itertools
tmp=Path('quickcontrol12')
tmp.mkdir(exist_ok=True)
for name in ['Quick.java','Grid.java']:
    s=Path(name).read_text(encoding='utf-8-sig').replace('N=13','N=12').replace('(13-pop','(12-pop').replace('11-raw','10-raw').replace('1L<<41','1L<<16')
    (tmp/name).write_text(s,encoding='utf-8')
subprocess.run(['javac','Grid.java','Quick.java'],cwd=tmp,check=True)
def run(k):
    return subprocess.run(['java','-Xmx128m','Quick',str(k),'3','0','5000'],cwd=tmp,capture_output=True,text=True)
z=run(9)
assert z.returncode==0 and 'DONE range' in z.stdout and z.stdout.splitlines()[0].split('total=')[1].split()[0]==z.stdout.strip().split()[-1]
print('12x12 k=9',z.stdout.splitlines()[-1])
z=run(10)
assert z.returncode==2
r=re.search(r'n=10 holes=0 \[(.*?)\]',z.stdout)
pts=[divmod(int(i),12) for i in r[1].split(',')]
G=set(itertools.product(range(12),repeat=2))
assert len(set(pts))==10 and set(pts)<=G
def col(a,b,p):
    return (a[0]-p[0])*(b[1]-p[1])==(b[0]-p[0])*(a[1]-p[1])
assert not any(col(*t) for t in itertools.combinations(pts,3))
assert all(any(col(a,b,p) for a,b in itertools.combinations(pts,2)) for p in G-set(pts))
print('12x12 k=10 verified solution',pts)


