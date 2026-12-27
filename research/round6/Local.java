import java.util.*;
public class Local extends Grid {
    static final int[] seed={0,162,164,214,222,273,274,301,303,325,327,348,350,372,374,401,402,434,453,460,484,485};
    static void run(int index,int keep){
        int count=0,max=0;long nodes=0;
        long[] h=new long[W];
        for(int mask=index;mask<(1<<22);mask+=8){
            if(Integer.bitCount(mask)!=keep)continue;
            int tm=0;
            for(int j=0;j<22;j++)if((mask>>j&1)!=0){
                int t=Arrays.binarySearch(seed,(seed[j]%26)*26+seed[j]/26);
                if(t<0)throw new AssertionError();
                tm|=1<<t;
            }
            if(tm<mask)continue;
            int[] a=new int[keep];
            for(int j=0,k=0;j<22;j++)if((mask>>j&1)!=0)a[k++]=seed[j];
            holes(a,keep,h);max=Math.max(max,count(h));
            Pivot f=new Pivot();f.solve(a,22);
            count++;nodes+=f.nodes;
        }
        System.out.println("shard="+index+" keep="+keep+" count="+count+" nodes="+nodes+" max="+max);
    }
    public static void main(String[] args){java.util.stream.IntStream.range(0,8).parallel().forEach(i->run(i,17));}
}

