import java.util.*;
import java.nio.file.*;
public class Move extends Grid {
  Pivot f=new Pivot();
  long tested,skipped;
  long[] tmp=new long[W];
  int[] s=new int[22];
  void dfs(int[] p,int i,int j,int k,int cap){
    if(j==k){
      holes(s,k,tmp);if(count(tmp)>cap){skipped++;return;}
      f.solve(Arrays.copyOf(s,k),23);tested++;return;
    }
    for(int t=i;t<=p.length-(k-j);t++){s[j]=p[t];dfs(p,t+1,j+1,k,cap);}
  }
  public static void main(String[] args)throws Exception {
    int k=Integer.parseInt(args[0]),cap=Integer.parseInt(args[1]);
    int limit=Integer.parseInt(args[2]);
    Move u=new Move();int i=0;
    for(String row:Files.readAllLines(Path.of("shifts.txt"))){
      int[] p=Arrays.stream(row.split(" ")).mapToInt(Integer::parseInt).toArray();
      u.dfs(p,0,0,k,cap);
      System.out.printf("keep=%d cap=%d seeds=%d tested=%d skipped=%d nodes=%d%n",k,cap,++i,u.tested,u.skipped,u.f.nodes);
      if(i>=limit)break;
    }
  }
}
