import java.util.*;
/** Extend any 20-point symmetric core by up to two arbitrary points. */
public class Duo extends Grid {
    final ArrayList<int[]> groups=new ArrayList<>();
    int m, small, minVacancies=676;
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
        init();visit(0,0,x,y,z0,x,y,z0);
        System.out.println("index="+fixed+" mode="+mode+" groups="+m+" small="+small+" counts="+Arrays.toString(totals)+" minVacancies="+minVacancies+" passed="+pass+" pairs="+pairs+" tests="+tests);
    }
    void visit(int d,int n,long x,long y,long z,long a,long b,long c){
        totals[n]++;
        int v=4*(Long.bitCount(x)+Long.bitCount(y)+Long.bitCount(z))-2*Long.bitCount(x&mask(small));
        if(n==20) {minVacancies=Math.min(minVacancies,v);search(x,y,z,v,d);return;}
        if(n>16)return;
        while((a|b|c)!=0){
            int i;
            if(a!=0){i=Long.numberOfTrailingZeros(a);a&=a-1;}
            else if(b!=0){i=64+Long.numberOfTrailingZeros(b);b&=b-1;}
            else{i=128+Long.numberOfTrailingZeros(c);c&=c-1;}
            long[] r=A[i],s=B[i],t=C[i];
            long u=x&r[i],v1=y&s[i],w=z&t[i];
            for(int j=0;j<d;j++){int q=path[j];u&=r[q];v1&=s[q];w&=t[q];}
            if(d==0 && i%parts!=fixed)continue;
            if(d==1 && path[0]<small && i>=small)continue;
            path[d]=i;
            visit(d+1,n+(i<small?2:4),u,v1,w,a&u&lo[i],b&v1&mi[i],c&w&hi[i]);
        }
    }
    static int parts;
    int fixed;
    long pass,pairs,tests;
    long[][] spans;
    long[] H=new long[W],rest=new long[W],single=new long[M*W];
    int[] id=new int[M], reps=new int[M],score=new int[M],cells=new int[M];
    int[] longLines=new int[100];
    int nLines;
    void init(){
        spans=new long[m][M*W];
        for(int i=0;i<m;i++)for(int p:groups.get(i)){
            id[p]=i;
            for(int q=0;q<M;q++)
                for(int k=0;k<W;k++)spans[i][q*W+k]|=line[(p*M+q)*W+k];
        }
    }
    long[] zero=new long[M*W];
    void search(long x,long y,long z,int v,int d){
        int nr=0;
        Arrays.fill(H,0L);
        for(int t=0;t<3;t++)for(long b=t==0?x:t==1?y:z;b!=0;b&=b-1){
            int i=64*t+Long.numberOfTrailingZeros(b);
            reps[nr++]=i;
            for(int p:groups.get(i))H[p>>6]|=1L<<p;
        }
        long[] a0=spans[path[0]],a1=spans[path[1]],a2=spans[path[2]],a3=spans[path[3]],a4=spans[path[4]],a5=d==6?spans[path[5]]:zero;
        for(int t=0;t<nr;t++){
            int p=groups.get(reps[t])[0];
            int j0=p*W;
            int left=Long.bitCount(rest[0]=H[0]&~(a0[j0+0]|a1[j0+0]|a2[j0+0]|a3[j0+0]|a4[j0+0]|a5[j0+0]))+
                Long.bitCount(rest[1]=H[1]&~(a0[j0+1]|a1[j0+1]|a2[j0+1]|a3[j0+1]|a4[j0+1]|a5[j0+1]))+
                Long.bitCount(rest[2]=H[2]&~(a0[j0+2]|a1[j0+2]|a2[j0+2]|a3[j0+2]|a4[j0+2]|a5[j0+2]))+
                Long.bitCount(rest[3]=H[3]&~(a0[j0+3]|a1[j0+3]|a2[j0+3]|a3[j0+3]|a4[j0+3]|a5[j0+3]))+
                Long.bitCount(rest[4]=H[4]&~(a0[j0+4]|a1[j0+4]|a2[j0+4]|a3[j0+4]|a4[j0+4]|a5[j0+4]))+
                Long.bitCount(rest[5]=H[5]&~(a0[j0+5]|a1[j0+5]|a2[j0+5]|a3[j0+5]|a4[j0+5]|a5[j0+5]))+
                Long.bitCount(rest[6]=H[6]&~(a0[j0+6]|a1[j0+6]|a2[j0+6]|a3[j0+6]|a4[j0+6]|a5[j0+6]))+
                Long.bitCount(rest[7]=H[7]&~(a0[j0+7]|a1[j0+7]|a2[j0+7]|a3[j0+7]|a4[j0+7]|a5[j0+7]))+
                Long.bitCount(rest[8]=H[8]&~(a0[j0+8]|a1[j0+8]|a2[j0+8]|a3[j0+8]|a4[j0+8]|a5[j0+8]))+
                Long.bitCount(rest[9]=H[9]&~(a0[j0+9]|a1[j0+9]|a2[j0+9]|a3[j0+9]|a4[j0+9]|a5[j0+9]))+
                Long.bitCount(rest[10]=H[10]&~(a0[j0+10]|a1[j0+10]|a2[j0+10]|a3[j0+10]|a4[j0+10]|a5[j0+10]));
            if(left<=5)found(d,p,-1,left);
            if(2*left>v+24)continue;
            pass++;
            // Adding q must cover all of rest. For each r there it must lie on
            // an old secant through r and one of the 20 points, or on pr.
            int k=0;while(rest[k]==0)k++;
            int r=64*k+Long.numberOfTrailingZeros(rest[k]);
            int pr=(p*M+r)*W;
            next:for(int w=0;w<W;w++){
                int j=r*W+w;
                long ok=rest[w]&(a0[j]|a1[j]|a2[j]|a3[j]|a4[j]|a5[j]|line[pr+w]);
                for(int u=0;u<W && ok!=0;u++)for(long b=rest[u];b!=0&&ok!=0;b&=b-1){
                    int h=64*u+Long.numberOfTrailingZeros(b);
                    j=h*W+w;
                    ok&=a0[j]|a1[j]|a2[j]|a3[j]|a4[j]|a5[j]|line[(p*M+h)*W+w];
                }
                while(ok!=0){found(d,p,64*w+Long.numberOfTrailingZeros(ok),0);ok&=ok-1;}
            }
        }
    }
    void found(int d,int p,int q,int n){
        int[] sol=new int[22];int s=0;
        for(int t=0;t<d;t++)for(int w:groups.get(path[t]))sol[s++]=w;
        sol[s++]=p;if(q>=0)sol[s++]=q;long[] check=new long[W];holes(sol,s,check);show(sol,s,count(check));if(count(check)!=n || n==0&&q<0)throw new AssertionError();
    }
    public static void main(String[] args){
        int mode=Integer.parseInt(args[0]);parts=Integer.parseInt(args[1]);
        java.util.stream.IntStream.range(Integer.parseInt(args[2]),Integer.parseInt(args[3])).parallel().forEach(index->{
        Duo e=new Duo();e.fixed=index;e.run(mode);});
    }
}

