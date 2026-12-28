import java.util.*;
public class Near extends Grid{
    final int[] start={19,94,116,146,150,173,174,267,283,285,322,323,352,354,378,380,403,405,429,431,460,461,516};
    final Pivot solver=new Pivot();long tested;
    void visit(int[] a,int d,int j){
        if(d==a.length){
            solver.solve(a,23);tested++;return;
        }
        for(int i=j;i<=start.length-a.length+d;i++){
          a[d]=start[i];visit(a,d+1,i+1);
        }
    }
    public static void main(String[] args){
        int k=Integer.parseInt(args[0]);Near f=new Near();
        f.visit(new int[k],0,0);System.out.println("DONE keep="+k+" tested="+f.tested+" nodes="+f.solver.nodes);
    }
}
