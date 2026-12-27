import java.util.*;
public class Local extends Grid {
    static final int[] seed={0,10,87,95,140,150,204,237,260,265,410,415,438,445,525,535,579,588,665,675};
    static void run(int index,int keep){
        int count=0,max=0;long nodes=0;
        long[] h=new long[W];
        for(int mask=index;mask<(1<<20);mask+=8){
            if(Integer.bitCount(mask)!=keep)continue;
            int tm=0;
            for(int j=0;j<20;j++)if((mask>>j&1)!=0){
                int t=Arrays.binarySearch(seed,(seed[j]%26)*26+seed[j]/26);
                if(t<0)throw new AssertionError();
                tm|=1<<t;
            }
            if(tm<mask)continue;
            int[] a=new int[keep];
            for(int j=0,k=0;j<20;j++)if((mask>>j&1)!=0)a[k++]=seed[j];
            holes(a,keep,h);max=Math.max(max,count(h));
            Almost f=new Almost();f.slack=slack;f.solve(a,21);
            count++;nodes+=f.nodes;
        }
        System.out.println("shard="+index+" keep="+keep+" count="+count+" nodes="+nodes+" max="+max);
    }
    static int slack;
    public static void main(String[] args){slack=Integer.parseInt(args[1]);java.util.stream.IntStream.range(0,8).parallel().forEach(i->run(i,Integer.parseInt(args[0])));}
}



