import java.io.*;
import java.nio.file.*;
import java.util.*;

// java CheckPairs.java [path/to/pairs.txt]
// No floating-point arithmetic. Enumerate lines by walking primitive vectors.
public class CheckPairs {
    static final int N=26, G=N*N;
    static final boolean[][] forbidden=new boolean[G][G];
    static final int[][] through=new int[G][G];
    static final ArrayList<int[]> gridLines=new ArrayList<>();
    static final long[][] top=new long[G][9];
    static void check(boolean ok,String msg) {
        if(!ok) throw new IllegalStateException(msg);
    }
    static int gcd(int x,int y) { return y==0 ? x : gcd(y,x%y); }
    static boolean inside(int x,int y) {return x>=0 && x<N && y>=0 && y<N;}
    static boolean outer(int p) {
        int x=p/N,y=p%N;
        return x<2 || x>=N-2 || y<2 || y>=N-2;
    }
    static int move(int p,int s) {
        int x=p/N,y=p%N;
        if(s>=4) x=N-1-x;
        for(int t=0;t<s%4;t++){int tmp=x; x=N-1-y; y=tmp;}
        return x*N+y;
    }
    static void generate() {
        for(int[] a:through) Arrays.fill(a,-1);
        for(int dx=0;dx<N;dx++) for(int dy=1-N;dy<N;dy++) {
            if((dx==0 && dy!=1) || gcd(dx,Math.abs(dy))!=1) continue;
            for(int p=0;p<G;p++) {
                int x=p/N,y=p%N;
                if(inside(x-dx,y-dy) || !inside(x+dx,y+dy))continue;
                int[] line=new int[N];int n=0;
                while(inside(x,y)){line[n++]=N*x+y;x+=dx;y+=dy;}
                for(int i=0;i<n;i++) for(int j=0;j<i;j++) {
                    int a=line[i],b=line[j];
                    check(through[a][b]==-1,"duplicate line");
                    through[a][b]=through[b][a]=gridLines.size();
                }
                gridLines.add(Arrays.copyOf(line,n));
            }
        }
        for(int i=0;i<G;i++)for(int j=0;j<i;j++)check(through[i][j]>=0,"line missing");
        check(gridLines.size()==104374,"line count");
    }
    // Keep an ascending list of the nine largest masses for each point.
    static void add(long[] T,long v) {
        if(v<=T[0])return;
        int i=0;
        while(i+1<T.length && T[i+1]<v){T[i]=T[i+1];++i;}
        T[i]=v;
    }
    public static void main(String[] args) throws IOException {
        generate();
        long[] W=new long[gridLines.size()],w=new long[G],score=new long[G];
        int n=0; long minimum=Long.MAX_VALUE;
        try(BufferedReader in=Files.newBufferedReader(Path.of(args.length==0?"pairs.txt":args[0]))) {
            String row;
            while((row=in.readLine())!=null){
                n++;
                StringTokenizer tok=new StringTokenizer(row);
                int h=Integer.parseInt(tok.nextToken()),k=Integer.parseInt(tok.nextToken());
                check(h>=0 && h<k && k<G && outer(h) && outer(k) && !forbidden[h][k],"anchor error");
                long total=0;
                for(int i=0;i<G;i++){
                    w[i]=Long.parseLong(tok.nextToken());
                    check(0<=w[i] && w[i]<=1000000000L,"weight out of range");
                    total+=w[i];
                    Arrays.fill(top[i],0);
                }
                check(!tok.hasMoreTokens(),"trailing value");
                int fixed=through[h][k];
                for(int l=0;l<W.length;l++){
                    int[] pts=gridLines.get(l);
                    boolean free=true;long mass=0;
                    for(int p:pts){mass+=w[p]; if(p==h || p==k)free=false;}
                    W[l]=mass;
                    if(free)for(int p:pts)add(top[p],mass);
                }
                int m=0;
                for(int p=0;p<G;p++){
                    if(p==h || p==k || through[p][h]==fixed || forbidden[p][h] || forbidden[p][k])continue;
                    long v=2*(W[through[p][h]]+W[through[p][k]]-10*w[p]);
                    for(long extra:top[p])v+=extra;
                    score[m++]=v;
                }
                check(m>=10,"too few candidates");
                Arrays.sort(score,0,m);
                long bound=2*(W[fixed]-10*(w[h]+w[k]));
                for(int t=1;t<=10;t++)bound+=score[m-t];
                long gap=2*total-bound;
                check(gap>0,"failure at "+n+" pair "+h+" "+k+" gap "+gap);
                minimum=Math.min(minimum,gap);
                System.out.println(n+","+h+","+k+","+m+","+bound+","+(2*total)+","+gap);
                for(int s=0;s<8;s++){
                    int a=move(h,s),b=move(k,s);
                    forbidden[a][b]=forbidden[b][a]=true;
                }
            }
        }
        int covered=0;
        for(int p=0;p<G;p++)if(outer(p))for(int q=0;q<p;q++)if(outer(q)){
            check(forbidden[p][q],"missing pair "+p+" "+q);
            covered++;
        }
        check(n==2353 && covered==18336,"totals");
        System.err.println("PASS: "+n+" steps, "+covered+" forbidden pairs, minimum gap "+minimum);
    }
}
