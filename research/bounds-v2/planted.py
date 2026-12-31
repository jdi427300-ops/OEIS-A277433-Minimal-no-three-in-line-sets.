"""Test the real recursive search with known solutions hidden among distractors.
Production .java files are only read. Test classes are compiled in a temporary directory."""
import itertools,json,subprocess,tempfile
from pathlib import Path

def transforms(p):
    x,y=divmod(p,14)
    return (x*14+y,x*14+13-y,(13-x)*14+y,(13-x)*14+13-y,
            y*14+x,y*14+13-x,(13-y)*14+x,(13-y)*14+13-x)
def col(a,b,c):
    x,y=divmod(a,14)
    u,v=divmod(b,14)
    i,j=divmod(c,14)
    return (x-u)*(y-j)==(y-v)*(x-i)
def order(a,b):
    return -sum(col(a,b,r) for r in range(196)),min(a,b),max(a,b)

import os
os.chdir(Path(__file__).resolve().parent)
samples=[]
catalog=Path('14/solutions.json')
for sol in json.loads(catalog.read_text()):
    points=[x*14+y for x,y in sol]
    assert not any(col(*t) for t in itertools.combinations(points,3))
    assert all(any(col(a,b,p) for a,b in itertools.combinations(points,2)) for p in range(196))
    images=list(zip(*map(transforms,points)))
    _,S=min((min(order(a,b) for a,b in itertools.combinations(q,2)),q) for q in images)
    _,a,b=min(order(a,b) for a,b in itertools.combinations(S,2))
    samples.append([196*a+b,*sorted(S)])
assert len(samples)==1
test="""
import java.util.*;
import java.nio.file.*;
public class Planted {
  static class Success extends RuntimeException{}
  public static void main(String[] args) throws Exception{
    int ok=0;
    for(String row:Files.readAllLines(Path.of("data.txt"))){
      int[] test=Arrays.stream(row.split(" ")).mapToInt(Integer::parseInt).toArray();
      int e=test[0];
      if(ENGINE.rank[e]!=ENGINE.raw[e])throw new Error("canonicalization");
      for(int repeat=0;repeat<16;repeat++){
        ENGINE eng=new ENGINE(12);
        eng.keep=new boolean[196];
        for(int i=1;i<=12;i++)eng.keep[test[i]]=true;
        Random rnd=new Random(27611L*e+repeat);
        for(int i=0;i<repeat;i++)eng.keep[rnd.nextInt(196)]=true;
        try{eng.run(e);throw new Error("missed "+row);}
        catch(Success s){ok++;}
      }
    }
    System.out.println("PASS ENGINE "+ok+" positive cases");
  }
}
"""
for engine in ['Exhaust','Fast14','Close14']:
    source=Path(engine+'.java').read_text(encoding='utf-8-sig')
    assert source.count('System.exit(2);')==2 and source.count('pool[2][n++]=i;')==1
    source=source.replace('final int limit;','boolean[] keep; final int limit;')
    source=source.replace('pool[2][n++]=i;','if(keep[i])pool[2][n++]=i;')
    source=source.replace('System.exit(2);','throw new Planted.Success();')
    with tempfile.TemporaryDirectory(dir='.') as td:
        root=Path(td)
        (root/'Grid14.java').write_text(Path('Grid14.java').read_text(encoding='utf-8-sig'),encoding='utf-8')
        (root/(engine+'.java')).write_text(source,encoding='utf-8')
        (root/'Planted.java').write_text(test.replace('ENGINE',engine),encoding='utf-8')
        (root/'data.txt').write_text('\n'.join(' '.join(map(str,s)) for s in samples))
        subprocess.run(['javac','Planted.java',engine+'.java','Grid14.java'],cwd=td,check=True)
        r=subprocess.run(['java','-Xmx128m','Planted'],cwd=td,text=True,capture_output=True)
        if r.returncode:raise RuntimeError(r.stderr)
        assert r.stdout.count('n=12 holes=0')==16
        print(r.stdout.strip().splitlines()[-1])
