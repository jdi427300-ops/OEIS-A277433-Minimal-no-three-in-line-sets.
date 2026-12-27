import java.util.*;
/** Independent exhaustive check for the fixed 14 points. No pivot or symmetry pruning. */
public class Spectrum {
    static final int[] fixed={222,273,274,301,303,325,327,348,350,372,374,401,402,453};
    static boolean col(int a,int b,int r){
        return (b/26-a/26)*(r%26-a%26)==(r/26-a/26)*(b%26-a%26);
    }
    static final int[] p=java.util.stream.IntStream.range(0,676).filter(r->{
        for(int a:fixed)for(int b:fixed)if(a<b&&col(a,b,r))return false;
        return true;
    }).toArray();
    static final int n=p.length;
    static long[] lo=new long[n*n],hi=new long[n*n];
    static {
        if(n!=106)throw new AssertionError();
        for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int r=0;r<n;r++){
            boolean hit=false;
            if(i==j){for(int a:fixed)if(col(a,p[i],p[r])){hit=true;break;}}
            else hit=col(p[i],p[j],p[r]);
            if(hit){if(r<64)lo[n*i+j]|=1L<<r;else hi[n*i+j]|=1L<<r;}
        }
    }
    int[] path=new int[8]; long[] cnt=new long[9];int[] min=new int[9];
    long[][] hist=new long[9][107];
    int depth;
    Spectrum(int depth){this.depth=depth;Arrays.fill(min,1000);}
    void visit(int d,int next,long l,long h){
        cnt[d]++;
        int holes=Long.bitCount(l)+Long.bitCount(h);
        hist[d][holes]++;
        if(holes<min[d])min[d]=holes;
        if((d==6 && holes<=6)){
            int[] z=Arrays.copyOf(fixed,d+14);
            for(int t=0;t<d;t++)z[14+t]=p[path[t]];
            Arrays.sort(z);System.out.println("n="+z.length+" holes="+holes+" "+Arrays.toString(z));
        }
        if(d==depth)return;
        long x=next<64?l&(-1L<<next):0, y=next<=64?h:h&(-1L<<(next-64));
        while((x|y)!=0){
            int i;
            if(x!=0){i=Long.numberOfTrailingZeros(x);x&=x-1;}
            else{i=64+Long.numberOfTrailingZeros(y);y&=y-1;}
            int row=n*i;
            long a=l&~lo[row+i],b=h&~hi[row+i];
            for(int t=0;t<d;t++){int q=row+path[t];a&=~lo[q];b&=~hi[q];}
            path[d]=i;
            visit(d+1,i+1,a,b);
        }
    }
    public static void main(String[] args){
        Spectrum c=new Spectrum(Integer.parseInt(args[0]));
        c.visit(0,0,-1L,(1L<<(n-64))-1);
        for(int i=0;i<=c.depth;i++)System.out.println("size="+(14+i)+" hist="+Arrays.toString(c.hist[i]));
    }
}
