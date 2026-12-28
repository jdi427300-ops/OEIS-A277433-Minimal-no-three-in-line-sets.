import java.util.*;
import java.nio.file.*;
public class FloatCore extends Grid{
 public static void main(String[] args)throws Exception{
   int k=Integer.parseInt(args[0]);Pivot f=new Pivot();long[] h=new long[W];
   int min=M,n=0;
   TreeMap<Integer,ArrayList<int[]>> queue=new TreeMap<>();
   for(String row:Files.readAllLines(Path.of("seeds.txt"))){
      int[] seed=Arrays.stream(row.trim().split(" ")).mapToInt(Integer::parseInt).toArray();
      for(int i=-N;i<N;i++)for(int j=-N;j<N;j++){
         int[] a=new int[seed.length];int d=0;
         for(int p:seed){
            int x=p/N+i,y=p%N+j;
            if(x>=0&&y>=0&&x<N&&y<N)a[d++]=x*N+y;
         }
         if(d<k-5||d>k||d<seed.length-1)continue;
         for(int t=-1;t<d;t++){
            int[] b=Arrays.copyOf(a,d-(t<0?0:1));if(t>=0&&t<d-1)b[t]=a[d-1];
            if(b.length<k-5)continue;
            holes(b,b.length,h);int s=count(h);
            if(s<min&&b.length==k){show(b,b.length,s);min=s;}
            if(s>105||b.length==k)continue;
            queue.computeIfAbsent(s+10*(k-b.length),z->new ArrayList<>()).add(b);
         }
      }
   }
   for(var values:queue.values())for(int[] a:values){
      if(f.nodes>5000000||n>15000){System.out.println("budget");return;}
      f.solve(a,k);n++;
   }
   System.out.println("calls "+n+" nodes "+f.nodes);
 }
}
