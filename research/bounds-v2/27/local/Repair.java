import java.util.*;
public class Repair extends Grid{
 static Pivot f=new Pivot();
 static int[] s,b;
 static int target,jobs;
 static void choose(int i,int d){
   if(d==b.length){f.solve(b,target);jobs++;return;}
   for(int j=i;j<=s.length-(b.length-d);j++){b[d]=s[j];choose(j+1,d+1);}
 }
 public static void main(String[] args){
   target=Integer.parseInt(args[0]);s=Arrays.stream(args).skip(2).mapToInt(Integer::parseInt).toArray();
   b=new int[s.length-Integer.parseInt(args[1])];choose(0,0);
   System.out.println("jobs="+jobs+" nodes="+f.nodes);
 }
}
