import java.util.*;
public class Melt {
    static final int N=26,M=676,K=21;
    static final short[][] ray=new short[M*M][];
    static int gcd(int a,int b){return b==0?a:gcd(b,a%b);}
    static {
        for(int p=0;p<M;p++)for(int q=0;q<p;q++){
            int x=p/N,y=p%N,a=q/N-x,b=q%N-y;
            int g=gcd(Math.abs(a),Math.abs(b));a/=g;b/=g;
            while(x-a>=0&&x-a<N&&y-b>=0&&y-b<N){x-=a;y-=b;}
            short[] arr=new short[N];int i=0;
            for(;x>=0&&x<N&&y>=0&&y<N;x+=a,y+=b){
                int z=x*N+y;if(z!=p&&z!=q)arr[i++]=(short)z;
            }
            ray[p*M+q]=ray[q*M+p]=Arrays.copyOf(arr,i);
        }
    }
    int[] a=new int[K],deg=new int[M],pool=new int[M];
    boolean[] used=new boolean[M];
    int h=M,n,bad;
    int best=999,near=999;
    SplittableRandom rng;
    Melt(int seed){rng=new SplittableRandom(seed);}
    void add(int p){
        if(used[p])throw new AssertionError();
        bad+=deg[p];if(deg[p]==0)h--;
        used[p]=true;
        for(int i=0;i<n;i++)for(short z:ray[p*M+a[i]])if(deg[z]++==0&&!used[z])h--;
        a[n++]=p;
    }
    void drop(int j){
        int p=a[j];a[j]=a[--n];
        bad-=deg[p];if(deg[p]==0)h++;
        used[p]=false;
        for(int i=0;i<n;i++)for(short z:ray[p*M+a[i]])if(--deg[z]==0&&!used[z])h++;
    }
    int gain(int p){
        int s=deg[p]==0?1:0;
        for(int i=0;i<n;i++)for(short z:ray[p*M+a[i]])if(deg[z]==0&&!used[z])s++;
        return s;
    }
    int random(){int p;do{p=rng.nextInt(M);}while(used[p]);return p;}
    void report(){
        if(bad==0&&h<best||bad>0&&h+bad<near){
            if(bad==0)best=h;else near=h+bad;
            if(h+bad<=12){
                int[] b=a.clone();Arrays.sort(b);
                System.out.println("triples="+bad+" holes="+h+" "+Arrays.toString(b));
            }
        }
        if(h+bad==0)System.exit(0);
    }
    void run(int rounds,int id){
        long illegal=0,legal=0;
        for(int r=0;r<rounds;r++){
            while(n>0)drop(n-1);
            while(n<K)add(random());
            double base=1.5+rng.nextDouble()*3;
            for(int t=0;t<1800;t++){
                double phase=(t%600)/600.;
                double temp=(1-phase)*(1-phase)*base+0.27;
                double w=2.5+phase*phase*11;
                int j=rng.nextInt(K);
                if(bad>0&&rng.nextInt(3)==0)while(deg[a[j]]==0)j=rng.nextInt(K);
                int old=a[j];drop(j);
                int p=old;double vmax=gain(p)-w*deg[p];
                int tries=phase<0.5?10:35;
                for(int i=0;i<tries;i++){
                    int q=random();
                    if(deg[q]>3&&phase>0.3)continue;
                    double v=gain(q)-w*deg[q]+temp*Math.log(1.0/rng.nextDouble()-1);
                    if(v>vmax){p=q;vmax=v;}
                }
                add(p);
                if(bad==0)legal++;else illegal++;
                report();
            }
        }
        System.out.println("id="+id+" legal="+legal+" illegal="+illegal+" best="+best+" near="+near);
    }
    public static void main(String[] args){
        java.util.stream.IntStream.range(0,5).parallel().forEach(i->new Melt(i+31).run(Integer.parseInt(args[0]),i));
    }
}
