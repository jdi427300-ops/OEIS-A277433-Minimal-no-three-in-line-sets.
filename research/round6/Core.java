import java.util.*;
public class Core {
    static final int[] common={222,273,274,301,303,325,327,348,350,372,374,401,402,453};
    public static void main(String[] args){
        int drop=args.length>1?Integer.parseInt(args[1]):-1;
        int[] a=Arrays.stream(common).filter(x->x!=drop).toArray();
        Full f=new Full();
        f.solve(a,Integer.parseInt(args[0]));
        System.out.println("drop="+drop+" m="+f.m+" nodes="+f.nodes);
    }
}
