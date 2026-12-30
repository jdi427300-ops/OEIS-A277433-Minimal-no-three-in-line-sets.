import java.io.*;
import java.nio.file.*;
import java.util.*;

// java CheckInner.java [path/to/inner.txt]
// No floating-point arithmetic. Enumerate lines by walking primitive vectors.
public class CheckInner {
    static final int N=26, G=N*N;
    static final boolean[][] forbidden=new boolean[G][G];
    static final int[][] through=new int[G][G];
    static final ArrayList<int[]> gridLines=new ArrayList<>();

    static void check(boolean ok,String msg) {
        if(!ok) throw new IllegalStateException(msg);
    }
    static int gcd(int x,int y) { return y==0 ? x : gcd(y,x%y); }
    static boolean inside(int x,int y) {return x>=0 && x<N && y>=0 && y<N;}
    static boolean outer(int p) {
        int x=p/N,y=p%N;
        return Math.min(Math.min(x,N-1-x),Math.min(y,N-1-y))<4;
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
    // Keep an ascending list of the largest masses for each point.
    static void add(long[] T,long v) {
        if(v<=T[0])return;
        int i=0;
        while(i+1<T.length && T[i+1]<v){T[i]=T[i+1];++i;}
        T[i]=v;
    }
    static int level(int p){return Math.min(Math.min(p/N,N-1-p/N),Math.min(p%N,N-1-p%N));}
    static int rank(int p){return Math.max(Math.min(p/N,N-1-p/N),Math.min(p%N,N-1-p%N));}
    static boolean ring(int p){return level(p)==3;}
    static boolean inPool(int p,int h,int k,boolean[] removed){
        return p!=h && p!=k && !removed[p] && through[h][p]!=through[h][k]
            && (level(p)>3 || (ring(p) && rank(p)>=Math.max(rank(h),rank(k))));
    }
    public static void main(String[] args) throws IOException {
        generate();
        long[] W=new long[gridLines.size()],w=new long[G],score=new long[G];
        long[][] ten=new long[G][10],nine=new long[G][9];
        boolean[] possible=new boolean[G],removed=new boolean[G];
        int n=0,blocks=0,curH=-1,curK=-1;
        long min=Long.MAX_VALUE;
        try(BufferedReader in=Files.newBufferedReader(Path.of(args.length==0?"inner.txt":args[0]))){
            String row;
            while((row=in.readLine())!=null){
                ++n;
                StringTokenizer tok=new StringTokenizer(row);
                int h=Integer.parseInt(tok.nextToken()),k=Integer.parseInt(tok.nextToken()),t=Integer.parseInt(tok.nextToken());
                check(h>=0 && h<k && k<G && ring(h) && ring(k) && !forbidden[h][k],"invalid pair");
                if(curH==-1){
                    curH=h;curK=k;
                    Arrays.fill(removed,false);
                }
                check(h==curH && k==curK,"premature change of pair");
                if(t==-2){
                    check(!tok.hasMoreTokens(),"unexpected fields");
                    for(int p=0;p<G;p++)check(!(ring(p)&&inPool(p,h,k,removed)),"ring not empty");
                    for(int i=0;i<8;i++){
                        int a=move(h,i),b=move(k,i);
                        forbidden[a][b]=forbidden[b][a]=true;
                    }
                    blocks++;curH=-1;
                    System.out.println(n+","+h+","+k+",-2,0,0,0,0");
                    continue;
                }
                long total=0;
                int hk=through[h][k];
                boolean pair=t==-1;
                int m=pair?11:10;
                long[][] top=pair?ten:nine;
                for(int p=0;p<G;p++){
                    w[p]=Long.parseLong(tok.nextToken());
                    check(w[p]>=0 && w[p]<=1000000000L,"weight");
                    total+=w[p];
                    possible[p]=inPool(p,h,k,removed);
                    Arrays.fill(top[p],0);
                }
                check(!tok.hasMoreTokens(),"trailing value");
                if(!pair){
                    check(t>=0 && t<G && possible[t],"invalid third site");
                    for(int p=0;p<G;p++)if(p==t || through[h][p]==through[h][t] || through[k][p]==through[k][t])possible[p]=false;
                }
                for(int i=0;i<W.length;i++){
                    int[] pts=gridLines.get(i);
                    long z=0;
                    boolean anchor=false;
                    int eligible=0;
                    for(int p:pts){
                        z+=w[p]; if(p==h || p==k || p==t)anchor=true;
                        if(possible[p])eligible++;
                    }
                    W[i]=z;
                    if(!anchor && eligible>=2)for(int p:pts)if(possible[p])add(top[p],z);
                }
                int size=0;
                for(int p=0;p<G;p++)if(possible[p]){
                    long s=2*(W[through[h][p]]+W[through[k][p]]-11*w[p]);
                    if(!pair)s+=2*W[through[t][p]];
                    for(long v:top[p])s+=v;
                    score[size++]=s;
                }
                check(size>=m,"too few points");
                Arrays.sort(score,0,size);
                long bound=2*(W[hk]-11*(w[h]+w[k]));
                if(!pair)bound+=2*(W[through[h][t]]+W[through[k][t]]-11*w[t]);
                for(int i=1;i<=m;i++)bound+=score[size-i];
                long gap=2*total-bound;
                check(gap>0,"failed row "+n+" "+h+" "+k+" "+t+" gap "+gap);
                min=Math.min(gap,min);
                System.out.println(n+","+h+","+k+","+t+","+size+","+bound+","+(2*total)+","+gap);
                if(pair){
                    for(int i=0;i<8;i++){
                        int a=move(h,i),b=move(k,i);
                        forbidden[a][b]=forbidden[b][a]=true;
                    }
                    blocks++;curH=-1;
                }else removed[t]=true;
            }
        }
        int full=0;
        for(int p=0;p<G;p++)if(ring(p))for(int q=0;q<p;q++)if(ring(q)){
            check(forbidden[p][q],"missing pair "+p+" "+q);
            full++;
        }
        check(full==2850 && curH==-1,"incomplete");
        System.err.println("PASS "+n+" steps, "+blocks+" classes, "+full+" pairs, min gap "+min);
    }
}
