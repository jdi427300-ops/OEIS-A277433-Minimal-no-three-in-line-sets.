"""Test the real recursive search with known solutions hidden among distractors.
Production .java files are only read. Test classes are compiled in a temporary directory."""
import itertools,json,subprocess,tempfile
from pathlib import Path

def transforms(p):
    x,y=divmod(p,13)
    return (x*13+y,x*13+12-y,(12-x)*13+y,(12-x)*13+12-y,
            y*13+x,y*13+12-x,(12-y)*13+x,(12-y)*13+12-x)
def col(a,b,c):
    x,y=divmod(a,13)
    u,v=divmod(b,13)
    i,j=divmod(c,13)
    return (x-u)*(y-j)==(y-v)*(x-i)
def order(a,b):
    return -sum(col(a,b,r) for r in range(169)),min(a,b),max(a,b)

samples=[]
catalog=Path('classes.jsonl')
for row in catalog.read_text().splitlines():
    points=json.loads(row)
    assert not any(col(*t) for t in itertools.combinations(points,3))
    assert all(any(col(a,b,p) for a,b in itertools.combinations(points,2)) for p in range(169))
    images=list(zip(*map(transforms,points)))
    _,S=min((min(order(a,b) for a,b in itertools.combinations(q,2)),q) for q in images)
    _,a,b=min(order(a,b) for a,b in itertools.combinations(S,2))
    samples.append([169*a+b,*sorted(S)])
assert len(samples)==125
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
      for(int repeat=0;repeat<3;repeat++){
        ENGINE eng=new ENGINE(12);
        eng.keep=new boolean[169];
        for(int i=1;i<=12;i++)eng.keep[test[i]]=true;
        Random rnd=new Random(27611L*e+repeat);
        for(int i=0;i<repeat*6;i++)eng.keep[rnd.nextInt(169)]=true;
        try{eng.run(e);throw new Error("missed "+row);}
        catch(Success s){ok++;}
      }
    }
    System.out.println("PASS ENGINE "+ok+" positive cases");
  }
}
"""
for engine in ['Ten','Cap','Quick']:
    source=Path(engine+'.java').read_text(encoding='utf-8-sig')
    assert source.count('System.exit(2);')==2 and source.count('pool[2][n++]=i;')==1
    source=source.replace('final int limit;','boolean[] keep; final int limit;')
    source=source.replace('pool[2][n++]=i;','if(keep[i])pool[2][n++]=i;')
    source=source.replace('System.exit(2);','throw new Planted.Success();')
    with tempfile.TemporaryDirectory(dir='.') as td:
        root=Path(td)
        (root/'Grid.java').write_text(Path('Grid.java').read_text(encoding='utf-8-sig'),encoding='utf-8')
        (root/(engine+'.java')).write_text(source,encoding='utf-8')
        (root/'Planted.java').write_text(test.replace('ENGINE',engine),encoding='utf-8')
        (root/'data.txt').write_text('\n'.join(' '.join(map(str,s)) for s in samples))
        subprocess.run(['javac','Planted.java',engine+'.java','Grid.java'],cwd=td,check=True)
        r=subprocess.run(['java','-Xmx128m','Planted'],cwd=td,text=True,capture_output=True)
        if r.returncode:raise RuntimeError(r.stderr)
        assert r.stdout.count('n=12 holes=0')==375
        print(r.stdout.strip().splitlines()[-1])




# Run the second implementation against exactly the same restricted instances.
# Restrict only the initial list, leaving all 169 points in the coverage test.
wrapper="""
import java.util.*;
import java.nio.file.*;
public class Positive {
    static class Hit extends RuntimeException {}
    public static void main(String[] args) throws Exception {
        for (String mode:List.of("Ten","Cap","Quick")){
            int ok=0;
            for (String row:Files.readAllLines(Path.of("data.txt"))){
                int[] z=Arrays.stream(row.split(" ")).mapToInt(Integer::parseInt).toArray();
                int e=z[0],index=ENGINE.tasks.indexOf(ENGINE.group[e/169][e%169]);
                if(index<0 || Math.floorMod(ENGINE.tasks.get(index),169*169)!=e)throw new AssertionError();
                for(int j=0;j<3;j++){
                    ENGINE r=new ENGINE(mode,12,index);
                    for(int i=1;i<=12;i++)r.keep[z[i]]=true;
                    Random rnd=new Random(27611L*e+j);
                    for(int i=0;i<6*j;i++)r.keep[rnd.nextInt(169)]=true;
                    try{r.run(index);throw new AssertionError(row);}
                    catch(Hit hit){ok++;}
                }
            }
            System.out.println("PASS ENGINE "+mode+" "+ok+" positive cases");
        }
    }
}
"""
for engine in ["Replay","ReplayFast"]:
    src=Path(engine+".java").read_text(encoding="utf-8-sig")
    src=src.replace("pool[2][n++]=r;", "if(keep[r])pool[2][n++]=r;")
    src=src.replace("void solved(int n){","boolean[] keep=new boolean[169]; void solved(int n){")
    src=src.replace('throw new IllegalStateException("candidate needs verification");',"throw new Positive.Hit();")
    with tempfile.TemporaryDirectory(dir=".") as td:
        root=Path(td)
        (root/(engine+".java")).write_text(src,encoding="utf-8")
        (root/"Positive.java").write_text(wrapper.replace("ENGINE",engine),encoding="utf-8")
        (root/"data.txt").write_text("\n".join(" ".join(map(str,s)) for s in samples))
        subprocess.run(["javac","-encoding","UTF-8","Positive.java",engine+".java"],cwd=td,check=True)
        r=subprocess.run(["java","-Xmx128m","Positive"],cwd=td,text=True,capture_output=True,check=True)
        hits=[json.loads(line[6:]) for line in r.stdout.splitlines() if line.startswith("FOUND ")]
        assert len(hits)==1125
        for P in hits:
            assert len(P)==len(set(P))==12 and set(P)<=set(range(169))
            assert not any(col(*t) for t in itertools.combinations(P,3))
            assert all(any(col(a,b,p) for a,b in itertools.combinations(P,2)) for p in range(169))
        print(*[line for line in r.stdout.splitlines() if line.startswith("PASS")],sep="\n")

