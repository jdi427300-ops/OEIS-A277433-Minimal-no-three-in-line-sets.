import java.util.*;
public class Center extends Grid {
  public static void main(String[] args) {
    int[] C={222,273,274,301,303,325,327,348,350,372,374,401,402,453};
    int[] D={0,10,87,140,150,237,260,265,675,665,588,535,525,438,415,410};
    TreeMap<Integer,List<int[]>> order=new TreeMap<>();
    for(int[] seed:new int[][]{D,C})for(int i=-8;i<=10;i++)for(int j=-8;j<=i;j++){
      if(seed==D && (i<0||i>2||j<0||j>2))continue;
      if(i+j<2)continue;
      int[] a=new int[seed.length];
      for(int t=0;t<a.length;t++)a[t]=(seed[t]/26+i)*28+seed[t]%26+j;
      long[] H=new long[W];holes(a,a.length,H);
      order.computeIfAbsent(count(H),k->new ArrayList<>()).add(a);
    }
    for(var e:order.entrySet())for(int[] a:e.getValue()){
       if(e.getKey()>Integer.parseInt(args[0]))return;
       Pivot f=new Pivot();f.solve(a,Integer.parseInt(args[1]));
       System.out.println("h="+f.m+" nodes="+f.nodes+" seed="+Arrays.toString(a));
    }
  }
}




