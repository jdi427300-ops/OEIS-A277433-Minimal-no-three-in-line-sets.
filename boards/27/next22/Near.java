import java.util.*;
public class Near extends Grid{
    final int[] start={225,231,251,256,284,286,311,339,345,360,388,389,413,417,442,450,477,478,502,503,530,579};
    final Pivot solver=new Pivot();long tested;
    void visit(int[] a,int d,int j){
        if(d==a.length){
            solver.solve(a,22);tested++;return;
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
