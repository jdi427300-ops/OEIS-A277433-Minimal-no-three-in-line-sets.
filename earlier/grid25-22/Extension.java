import java.util.*;
/** Exhaustive extension with up to 128 initially legal cells, two 64-bit words. */
public class Extension extends Grid {
    static final int[] CORE={12,81,93,153,171,234,240,300,324,384,390,453,471,531,543,612};
    final int[] a=new int[32],free=new int[M],path=new int[32];
    final long[] low=new long[128],high=new long[128];
    final long[][] pairL=new long[128][128],pairH=new long[128][128];
    long leaves,solutions;
    int base,m,target,best=999;
    void visit(int d,long l,long h,long cl,long ch){
        if((l|h)==0||d+base==target){
            leaves++;
            int score=Long.bitCount(l)+Long.bitCount(h);
            if(score<best){best=score;show(a,base+d,score);}
            if(score==0){
                solutions++;
                System.out.println("add "+Arrays.toString(Arrays.copyOfRange(a,base,base+d)));
            }
            return;
        }
        while((cl|ch)!=0){
            int i;
            if(cl!=0){i=Long.numberOfTrailingZeros(cl);cl&=cl-1;}
            else{i=64+Long.numberOfTrailingZeros(ch);ch&=ch-1;}
            long x=l&low[i],y=h&high[i];
            long[] il=pairL[i],ih=pairH[i];
            for(int j=0;j<d;j++){x&=il[path[j]];y&=ih[path[j]];}
            a[base+d]=free[i];path[d]=i;
            visit(d+1,x,y,cl&x,ch&y);
        }
    }
    static long bits(int n){return n<=0?0:n>=64?-1L:(1L<<n)-1;}
    void solve(int[] b,int k){
        target=k;base=b.length;
        System.arraycopy(b,0,a,0,base);
        long[] h=new long[W],t=new long[W];
        holes(a,base,h);
        m=list(h,free);
        if(m>128)throw new IllegalArgumentException("too many free points");
        for(int i=0;i<m;i++){
            place(t,h,a,base,free[i]);
            low[i]=high[i]=0;
            for(int j=0;j<m;j++){
                if(has(t,free[j])){
                    if(j<64)low[i]|=1L<<j;else high[i]|=1L<<j;
                }
                if(j>=i)continue;
                long x=0,y=0;
                int pos=(free[i]*M+free[j])*W;
                for(int r=0;r<m;r++){
                    int p=free[r];
                    if((line[pos+(p>>6)]&(1L<<p))==0){
                        if(r<64)x|=1L<<r;else y|=1L<<r;
                    }
                }
                pairL[i][j]=x;pairH[i][j]=y;
            }
        }
        visit(0,bits(m),bits(m-64),bits(m),bits(m-64));
    }
    public static void main(String[] args){
        if(N!=25)throw new IllegalArgumentException();
        for(int omit:new int[]{-1,12,81,234}){
            Extension f=new Extension();
            f.solve(Arrays.stream(CORE).filter(p->p!=omit).toArray(),omit<0?22:21);
            System.out.println("omit="+omit+" free="+f.m+" leaves="+f.leaves+" best="+f.best+" saturated="+f.solutions);
        }
    }
}
