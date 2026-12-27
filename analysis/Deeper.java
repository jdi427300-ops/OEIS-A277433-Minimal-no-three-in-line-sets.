import java.util.*;
/** Test every 16-point subset of the verified 22-point set up to a half turn. */
public class Deeper extends Grid {
    static final int[][] seeds={
        {113,135,215,222,238,273,274,301,303,325,327,348,350,372,374,401,402,437,453,460,540,562}
    };
    public static void main(String[] args){
        int keep=16;
        for(int[] seed:seeds){
            int count=0;long nodes=0;
            for(int mask=0;mask<1<<22;mask++){
                if(Integer.bitCount(mask)!=keep)continue;
                int tm=0;
                for(int j=0;j<22;j++)if((mask>>j&1)!=0){
                    int t=Arrays.binarySearch(seed,675-seed[j]);
                    if(t<0){tm=mask;break;}
                    tm|=1<<t;
                }
                if(tm<mask)continue;
                int[] a=new int[keep];
                for(int j=0,k=0;j<22;j++)if((mask>>j&1)!=0)a[k++]=seed[j];
                Pivot f=new Pivot();f.solve(a,21);
                count++;nodes+=f.nodes;
            }
            System.out.println(seed[0]+" count="+count+" nodes="+nodes);
        }
    }
}
