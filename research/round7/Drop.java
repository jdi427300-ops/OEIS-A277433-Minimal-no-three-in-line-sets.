import java.util.*;
public class Drop extends Grid {
    static int tr(int i,int g){
        if((g&1)!=0)i=(i%26)*26+i/26;
        return (g&2)==0?i:675-i;
    }
    public static void main(String[] args){
        int keep=Integer.parseInt(args[0]),limit=Integer.parseInt(args[1]);
        int[] C=Census.fixed;
        java.util.stream.IntStream.range(0,1<<16).parallel().forEach(mask->{
            if(Integer.bitCount(mask)!=keep)return;
            for(int g=1;g<=3;g++){
                int b=0;
                for(int i=0;i<16;i++)if((mask&(1<<i))!=0)b|=1<<Arrays.binarySearch(C,tr(C[i],g));
                if(b<mask)return;
            }
            int[] a=java.util.stream.IntStream.range(0,16).filter(i->(mask&(1<<i))!=0).map(i->C[i]).toArray();
            Full f=new Full();f.solve(a,limit);
            System.out.println("mask="+mask+" m="+f.m+" nodes="+f.nodes);
        });
    }
}
