import java.util.*;
public class Finish extends Grid {
    static final int L=351, D=6;
    static int[][] orbit=new int[L][];
    static long[][][] masks=new long[L][L][D];
    static long[][] compatible=new long[L][D];
    static final long FIX=(1L<<26)-1;
    static {
        for(int i=0;i<N;i++)orbit[i]=new int[]{27*i};
        int t=N;
        for(int i=0;i<N;i++)for(int j=i+1;j<N;j++)orbit[t++]=new int[]{26*i+j,26*j+i};
        for(int i=0;i<L;i++)for(int j=0;j<=i;j++){
            long[] mask=masks[i][j];masks[j][i]=mask;
            for(int p:orbit[i])for(int q:orbit[j])if(p!=q){
                int k=(p*M+q)*W;
                for(int h=0;h<L;h++){
                    int u=orbit[h][0];
                    if((line[k+(u>>6)]&(1L<<u))!=0)mask[h>>6]|=1L<<h;
                }
            }
        }
        for(int i=0;i<L;i++)for(int j=0;j<L;j++)
            if(i!=j&&!has(masks[i][i],j)&&!has(masks[j][j],i))compatible[i][j>>6]|=1L<<j;
    }
    int[] a=new int[11],opt=new int[L];
    long[] h=new long[D],cand=new long[D],g=new long[D];
    SplittableRandom rng;
    int best=1000,remaining=1000;
    long[] target=new long[D];
    int[] sol=new int[21];
    long[] cells=new long[W],after=new long[W];
    long tests,starts;
    void finish(int p,int score){
        int r=0;
        for(int j=0;j<=10;j++)for(int pt:orbit[j==10?p:a[j]])sol[r++]=pt;
        if(r!=20)throw new AssertionError();
        if(score<best){best=score;System.out.println("outside="+best+" anchor="+a[0]+" "+Arrays.toString(Arrays.copyOf(sol,20)));}
        holes(sol,20,cells);
        for(int x=Math.max(0,2*a[0]-25);x<a[0];x++){
            int q=26*x+2*a[0]-x;
            if(!has(cells,q))continue;
            tests++;
            place(after,cells,sol,20,q);
            int n=count(after);
            if(n<remaining){
                sol[20]=q;remaining=n;show(sol,21,n);
            }
        }
    }
    Finish(int seed){rng=new SplittableRandom(seed);}
    int step(int n,boolean pivot,double temp,int penalty){
        Arrays.fill(h,-1L);h[5]=(1L<<31)-1;
        Arrays.fill(cand,-1L);
        for(int i=0;i<n;i++){
            int p=a[i];
            h[p>>6]&=~(1L<<p);
            for(int w=0;w<D;w++)cand[w]&=compatible[p][w];
            for(int j=0;j<=i;j++){
                long[] f=masks[p][a[j]];
                for(int w=0;w<D;w++)h[w]&=~f[w];
            }
        }
        int chosen=-1,min=999;double value=1e9;
        for(int w=0;w<D;w++){
            long z=h[w]&cand[w];
            if(pivot)z&=w==0?FIX:0;
            else if(w==0)z&=~FIX;
            for(;z!=0;z&=z-1){
                int p=64*w+Long.numberOfTrailingZeros(z);
                for(int j=0;j<D;j++)g[j]=h[j]&~masks[p][p][j];
                if(pivot)g[0]&=~(1L<<p);
                for(int j=0;j<n;j++){
                    long[] f=masks[p][a[j]];
                    for(int k=0;k<D;k++)g[k]&=~f[k];
                }
                int d=Long.bitCount(g[0]&FIX),m=-d;for(long b:g)m+=2*Long.bitCount(b);
                int on=0;
                for(int j=0;j<D;j++)on+=2*Long.bitCount(g[j]&target[j]);
                int outside=m-on;
                if(n==10&&on>0&&(outside<best||outside<=14))finish(p,outside);
                double s=outside+penalty*d+temp*Math.log(-Math.log(rng.nextDouble()));
                if(s<value){value=s;min=m;chosen=p;}

            }
        }
        if(chosen!=-1)a[n]=chosen;
        return min;
    }
    void run(int rounds){
        outer:for(int r=0;r<rounds;r++){
            a[0]=rng.nextInt(1,13); Arrays.fill(target,0);for(int i=26;i<L;i++){int q=orbit[i][0];if(q/N+q%N==2*a[0])target[i>>6]|=1L<<i;}
            for(int i=1;i<=10;i++)if(step(i,i==1,5,0)==999)continue outer;
            starts++;int penalty=0;
            for(int j=0;j<300;j++){
                int k=rng.nextInt(1,11);
                int p=a[k];a[k]=a[10];a[10]=p;
                step(10,p<26,0.25+6*(1-(j%100)/100.),penalty);
            }
        }
        System.out.println("starts="+starts+" tests="+tests+" outsideMin="+best+" remaining="+remaining);
    }
    public static void main(String[] args){
        java.util.stream.IntStream.range(0,4).parallel().forEach(i->new Finish(101+i).run(Integer.parseInt(args[0])));
    }
}


