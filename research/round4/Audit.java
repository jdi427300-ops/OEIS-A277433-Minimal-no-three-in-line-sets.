import java.util.*;
/** Extend any 18-point diagonal-symmetric core by up to three arbitrary points. */
public class Audit extends Grid {
    final ArrayList<int[]> groups=new ArrayList<>();
    int m, small, minVacancies=676;
    int[] path=new int[8];
    long[] totals=new long[23];
    long[][] A,B,C;
    long[] lo,mi,hi;
    static long mask(int n){return n>63?-1L:n<=0?0:(1L<<n)-1;}
    static boolean hit(long a,long b,long c,int j){return ((j<64?a:j<128?b:c)&(1L<<j))!=0;}
    void run(boolean diag){
        for(int p=0;p<M;p++){
            int q=diag?p%N*N+p/N:p/N*N+25-p%N;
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
        System.out.println("index="+fixed+" diag="+diag+" groups="+m+" small="+small+" counts="+Arrays.toString(totals)+" minVacancies="+minVacancies+" passed="+pass+" pairs="+pairs+" tests="+tests);
    }
    void visit(int d,int n,long x,long y,long z,long a,long b,long c){
        totals[n]++;
        int v=4*(Long.bitCount(x)+Long.bitCount(y)+Long.bitCount(z))-2*Long.bitCount(x&mask(small));
        if(n==18) {minVacancies=Math.min(minVacancies,v);if(v<=LIMIT)throw new AssertionError();search(x,y,z,v-LIMIT);return;}
        if(n>14)return;
        while((a|b|c)!=0){
            int i;
            if(a!=0){i=Long.numberOfTrailingZeros(a);a&=a-1;}
            else if(b!=0){i=64+Long.numberOfTrailingZeros(b);b&=b-1;}
            else{i=128+Long.numberOfTrailingZeros(c);c&=c-1;}
            long[] r=A[i],s=B[i],t=C[i];
            long u=x&r[i],v1=y&s[i],w=z&t[i];
            for(int j=0;j<d;j++){int q=path[j];u&=r[q];v1&=s[q];w&=t[q];}
            // Exactly one diagonal pair and four general orbits. Fix the pair on y=x.
            if(d==0 && i!=fixed || d>0 && i<small)continue;
            path[d]=i;
            visit(d+1,n+(i<small?2:4),u,v1,w,a&u&lo[i],b&v1&mi[i],c&w&hi[i]);
        }
    }
    static final int LIMIT=8;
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
        for(int x=0;x<26;x++)longLines[nLines++]=(26*x*M+26*x+1)*W;
        for(int j=-12;j<=12;j++){
            int p=j>=0?j:-26*j;
            longLines[nLines++]=(p*M+p+27)*W;
            p=j>=0?25-j:25-26*j;
            longLines[nLines++]=(p*M+p+25)*W;
        }
    }
    long[] a0,a1,a2,a3,a4;
    // Score a candidate by holes lost to its lines through old points, including itself.
    int make(int p){
        int s=0;
        for(int k=0;k<W;k++){
            int j=p*W+k;
            long b=H[k]&(a0[j]|a1[j]|a2[j]|a3[j]|a4[j]);
            single[j]=b;
            s+=Long.bitCount(b);
        }
        return s;
    }
    // v is the number that must be covered to leave at most LIMIT holes.
    void search(long x,long y,long z,int v){
        int nr=0;
        Arrays.fill(H,0L);
        for(int t=0;t<3;t++)for(long b=t==0?x:t==1?y:z;b!=0;b&=b-1){
            int i=64*t+Long.numberOfTrailingZeros(b);
            reps[nr++]=i;
            for(int p:groups.get(i))H[p>>6]|=1L<<p;
        }
        a0=spans[path[0]];a1=spans[path[1]];a2=spans[path[2]];a3=spans[path[3]];a4=spans[path[4]];
        int top=0;
        for(int t=0;t<nr;t++){
            int i=reps[t];
            score[i]=make(groups.get(i)[0]);
            top=Math.max(top,score[i]);
        }
        if(3*(top+24)<v)return;
        // Non-queen lines have at most 13 points. Column counts equal row counts
        // by symmetry. Both long diagonal families are checked explicitly.
        int cap=13;
        for(int t=0;t<nLines;t++){
            int s=0,l=longLines[t];
            for(int k=0;k<W;k++)s+=Long.bitCount(H[k]&line[l+k]);
            cap=Math.max(cap,s);
        }
        cap-=2; // endpoints already counted by the individual scores
        if(3*(top+cap)<v)return;
        pass++;
        int count=0;
        for(int t=0;t<nr;t++){
            int i=reps[t];
            if(score[i]+2*top+3*cap<v)continue;
            for(int p:groups.get(i)){
                if(p!=groups.get(i)[0])make(p);
                cells[count++]=p;
            }
        }
        for(int t=0;t<nr;t++){
            int i=reps[t],si=score[i];
            if(3*(si+cap)<v)continue;
            // Use symmetry only for the first point of a nonincreasing score triple.
            int p=groups.get(i)[0];
            if(si>=v)found(p,-1,-1);
            for(int j=0;j<count;j++){
                int q=cells[j],sj=score[id[q]];
                if(sj>si||si+2*sj+3*cap<v||(single[p*W+(q>>6)]&(1L<<q))!=0) continue;
                int l=(p*M+q)*W,s=0;pairs++;
                for(int k=0;k<W;k++){
                    rest[k]=H[k]&~(single[p*W+k]|single[q*W+k]|line[l+k]);
                    s+=Long.bitCount(rest[k]);
                }
                if(s<=LIMIT)found(p,q,-1);
                if(s>sj+2*cap+LIMIT)continue;
                next:for(int u=0;u<count;u++){
                    int r=cells[u],sr=score[id[r]];
                    if(sr>sj||s>sr+2*cap+LIMIT||!has(rest,r))continue;
                    tests++;int left=0;
                    for(int k=0;k<W;k++)
                        if((left+=Long.bitCount(rest[k]&~(single[r*W+k]|line[(p*M+r)*W+k]|line[(q*M+r)*W+k])))>LIMIT)continue next;
                    found(p,q,r);
                }
            }
        }
    }
    void found(int p,int q,int r){
        int[] sol=new int[21];int n=0;
        for(int t=0;t<5;t++)for(int w:groups.get(path[t]))sol[n++]=w;
        sol[n++]=p;if(q>=0)sol[n++]=q;if(r>=0)sol[n++]=r;long[] check=new long[W];holes(sol,n,check);show(sol,n,count(check));if(count(check)>LIMIT)throw new AssertionError();
    }
    public static void main(String[] args){
        java.util.stream.IntStream.range(0,13).parallel().forEach(index->{
        Audit e=new Audit();e.fixed=2*index;e.run(true);
        if(e.groups.get(e.fixed)[0]!=27*index)throw new AssertionError();
        System.out.println("fixed "+Arrays.toString(e.groups.get(e.fixed)));});
    }
}

