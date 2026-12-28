import java.util.*;
public class Wheel extends Grid{
 int[] a=new int[32];long[][] h=new long[33][W];
 int core,target,limit,lowest=999;long tested=0;
 record Candidate(int[] p,int score){}
 PriorityQueue<Candidate> best=new PriorityQueue<>(Comparator.comparingInt(Candidate::score).reversed());
 void dfs(int d,int start){
    if(d==core){
       int score=count(h[d]);tested++;
       if(score<lowest){lowest=score;show(a,d,score);}
       if(best.size()==limit && score>=best.peek().score())return;
       if(best.size()==limit)best.poll();
       best.add(new Candidate(Arrays.copyOf(a,d),score));return;
    }
    for(int p=start;p<M/2;p++){
        if(!has(h[d],p))continue;
        int r=p,i=0;
        for(;i<4;i++){
           if(r<p||!has(h[d+i],r))break;
           a[d+i]=r;place(h[d+i+1],h[d+i],a,d+i,r);
           h[d+i+1][r>>6]&=~(1L<<r);r=rot(r);
        }
        if(i==4)dfs(d+4,p+1);
    }
 }
 void go(int c,int k,int b,long cap){
    core=c;target=k;limit=b;reset(h[0]);dfs(0,0);
    System.out.println("Cores "+tested+" best "+lowest);
    ArrayList<Candidate> pool=new ArrayList<>(best);pool.sort(Comparator.comparingInt(Candidate::score));
    Pivot f=new Pivot();int done=0;
    for(var s:pool){
       if(f.nodes>=cap||s.score>256)break;
       f.solve(s.p,target);done++;
    }
    System.out.println("DONE "+done+" calls "+f.nodes+" nodes");
 }
 public static void main(String[] args){new Wheel().go(Integer.parseInt(args[0]),Integer.parseInt(args[1]),Integer.parseInt(args[2]),Integer.parseInt(args[3]));}
}
