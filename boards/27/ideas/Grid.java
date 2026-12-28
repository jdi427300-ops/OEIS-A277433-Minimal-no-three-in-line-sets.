import java.util.*;
import java.nio.file.*;

public class Grid {
    static final int N=27, M=N*N, W=(M+63)/64;
    static final long[] line=new long[M*M*W];
    static int gcd(int a,int b){return b==0?a:gcd(b,a%b);}
    static {
        for(int p=0;p<M;p++)for(int q=p+1;q<M;q++){
            int x=p/N,y=p%N,u=q/N-x,v=q%N-y;
            int g=gcd(Math.abs(u),Math.abs(v)); u/=g;v/=g;
            while(x-u>=0&&x-u<N&&y-v>=0&&y-v<N){x-=u;y-=v;}
            for(;x>=0&&x<N&&y>=0&&y<N;x+=u,y+=v){
                int z=x*N+y;
                line[(p*M+q)*W+(z>>6)]|=1L<<z;
                line[(q*M+p)*W+(z>>6)]|=1L<<z;
            }
        }
    }
    static int rot(int p){return p%N*N+N-1-p/N;}
    static int[] core(String row){
        String[] t=row.trim().split(" +");
        int[] a=new int[20];
        for(int i=0;i<5;i++){
            int p=Integer.parseInt(t[i+1]);
            for(int r=0;r<4;r++){a[i*4+r]=p;p=rot(p);}
        }
        return a;
    }
    static void reset(long[] h){
        Arrays.fill(h,-1L);h[W-1]=-1L>>>(-M&63);
    }
    static void holes(int[] a,int n,long[] h){
        reset(h);
        for(int i=0;i<n;i++)for(int j=0;j<i;j++){
            int pos=(a[i]*M+a[j])*W;
            for(int w=0;w<W;w++)h[w]&=~line[pos+w];
        }
    }
    static int count(long[] h){
        int c=0;for(long b:h)c+=Long.bitCount(b);return c;
    }
    static int list(long[] h,int[] out){
        int n=0;
        for(int w=0;w<W;w++)for(long b=h[w];b!=0;b&=b-1)
            out[n++]=64*w+Long.numberOfTrailingZeros(b);
        return n;
    }
    static boolean has(long[] h,int p){return (h[p>>6]&(1L<<p))!=0;}
    static void place(long[] dest,long[] h,int[] a,int n,int p){
        System.arraycopy(h,0,dest,0,W);
        for(int i=0;i<n;i++){
            int pos=(p*M+a[i])*W;
            for(int w=0;w<W;w++)dest[w]&=~line[pos+w];
        }
    }
    static void show(int[] a,int n,int c){
        int[] z=Arrays.copyOf(a,n);Arrays.sort(z);
        System.out.println("n="+n+" holes="+c+" "+Arrays.toString(z));
    }
}



