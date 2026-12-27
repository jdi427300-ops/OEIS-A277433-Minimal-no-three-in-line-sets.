import java.util.*;
/** Enumerate three order-four subgroups. Modes: 0 midlines, 1 diagonals, 2 quarter turns. */
public class Symmetry extends Grid {
    final ArrayList<int[]> groups=new ArrayList<>();
    int m, small, best=999;
    int[] path=new int[8];
    long[] totals=new long[23];
    long[][] A,B,C;
    long[] lo,mi,hi;
    static long mask(int n){return n>63?-1L:n<=0?0:(1L<<n)-1;}
    static boolean hit(long a,long b,long c,int j){return ((j<64?a:j<128?b:c)&(1L<<j))!=0;}
    void run(int mode){
        for(int p=0;p<M;p++){
            int q=mode==2?rot(p):mode==1?p%N*N+p/N:p/N*N+25-p%N;
            if(p<=Math.min(q,Math.min(M-1-p,M-1-q)))
                groups.add(p==q||p==M-1-q?new int[]{p,M-1-p}:new int[]{p,q,M-1-p,M-1-q});
        }
        groups.sort(Comparator.comparingInt(g->g.length));
        m=groups.size();if(m>192)throw new Error();
        while(small<m&&groups.get(small).length==2)small++;
        A=new long[m][m];B=new long[m][m];C=new long[m][m];
        lo=new long[m];mi=new long[m];hi=new long[m];
        long[] z=new long[W];
        for(int i=0;i<m;i++)for(int j=0;j<=i;j++){
            reset(z);
            for(int p:groups.get(i))for(int q:groups.get(j))if(p!=q){
                int pos=(p*M+q)*W;
                for(int w=0;w<W;w++)z[w]&=~line[pos+w];
            }
            long a=0,b=0,c=0;
            for(int k=0;k<m;k++)if(has(z,groups.get(k)[0])){
                if(k<64)a|=1L<<k;else if(k<128)b|=1L<<k;else c|=1L<<k;
            }
            A[i][j]=a;B[i][j]=b;C[i][j]=c;
        }
        for(int i=0;i<m;i++)for(int j=i+1;j<m;j++)
            if(hit(A[j][j],B[j][j],C[j][j],i)){
                if(j<64)lo[i]|=1L<<j;else if(j<128)mi[i]|=1L<<j;else hi[i]|=1L<<j;
            }
        long x=mask(m),y=mask(m-64),z0=mask(m-128);
        visit(0,0,x,y,z0,x,y,z0);
        System.out.println("mode="+mode+" groups="+m+" small="+small+" counts="+Arrays.toString(totals)+" best="+best);
    }
    void visit(int d,int n,long x,long y,long z,long a,long b,long c){
        totals[n]++;
        int v=4*(Long.bitCount(x)+Long.bitCount(y)+Long.bitCount(z))-2*Long.bitCount(x&mask(small));
        if(v<best){
            best=v;
            int[] p=new int[n];int t=0;
            for(int i=0;i<d;i++)for(int q:groups.get(path[i]))p[t++]=q;
            show(p,n,v);
            if(v==0)System.exit(0);
        }
        if(n>18)return; // only two 2-point orbits can coexist and both are ordered first
        while((a|b|c)!=0){
            int i;
            if(a!=0){i=Long.numberOfTrailingZeros(a);a&=a-1;}
            else if(b!=0){i=64+Long.numberOfTrailingZeros(b);b&=b-1;}
            else{i=128+Long.numberOfTrailingZeros(c);c&=c-1;}
            long[] r=A[i],s=B[i],t=C[i];
            long u=x&r[i],v1=y&s[i],w=z&t[i];
            for(int j=0;j<d;j++){int q=path[j];u&=r[q];v1&=s[q];w&=t[q];}
            path[d]=i;
            visit(d+1,n+(i<small?2:4),u,v1,w,a&u&lo[i],b&v1&mi[i],c&w&hi[i]);
        }
    }
    public static void main(String[] args){for(int i=0;i<3;i++)new Symmetry().run(i);}
}
