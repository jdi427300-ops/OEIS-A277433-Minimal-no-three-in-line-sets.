import java.io.*;
import java.nio.file.*;
import java.util.*;

// java Check13.java [path/to/steps.txt]
// No floating-point arithmetic. Enumerate lines by walking primitive vectors.
public class Check13 {
    static final int N=26, G=N*N;
    static final int[][] through=new int[G][G];
    static final ArrayList<int[]> gridLines=new ArrayList<>();
    static void check(boolean ok,String msg) {
        if(!ok) throw new IllegalStateException(msg);
    }
    static int gcd(int x,int y) { return y==0 ? x : gcd(y,x%y); }
    static boolean inside(int x,int y) {return x>=0 && x<N && y>=0 && y<N;}
    static int depth(int p){
        int x=p/N,y=p%N;
        return Math.min(Math.min(x,y),Math.min(N-1-x,N-1-y));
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
    public static void main(String[] args) throws IOException {
        generate();
        Set<Integer> remaining=new TreeSet<>();
        for(int p=0;p<G;p++){
            int x=p/N,y=p%N;
            int a=Math.min(x,N-1-x),b=Math.min(y,N-1-y);
            int d=Math.min(a,b);
            if(d>=10)check(2*(N-2*d)<13,"row capacity");
            else remaining.add(N*d+Math.max(a,b));
        }
        check(remaining.size()==85,"orbit count");
        long[] w=new long[G],mass=new long[gridLines.size()],score=new long[G];
        long[][] ten=new long[G][10], eleven=new long[G][11];
        boolean[] pool=new boolean[G], allowed=new boolean[G];
        int current=-1,count=0,blocks=0;
        long min=Long.MAX_VALUE;
        try(BufferedReader in=Files.newBufferedReader(Path.of(args.length==0?"steps.txt":args[0]))) {
            String row;
            while((row=in.readLine())!=null) {
                ++count;
                StringTokenizer st=new StringTokenizer(row);
                int h=Integer.parseInt(st.nextToken()), k=Integer.parseInt(st.nextToken());
                if(current<0){
                    check(remaining.remove(h),"missing or duplicate block");
                    current=h; ++blocks;
                    for(int p=0;p<G;p++)pool[p]=p!=h && depth(p)>=Math.max(5,depth(h));
                }
                check(h==current,"previous block unfinished");
                boolean single=k==-1;
                check(single || (k>=0 && k<G && pool[k]),"invalid second anchor");
                int m=single?12:11;
                long total=0;
                long[][] top=single?eleven:ten;
                for(int p=0;p<G;p++){
                    w[p]=Long.parseLong(st.nextToken());
                    check(w[p]>=0 && w[p]<=1000000000L,"weight");
                    total+=w[p];
                    allowed[p]=pool[p] && (single || (p!=k && through[p][h]!=through[h][k]));
                    if(allowed[p])Arrays.fill(top[p],0);
                }
                check(!st.hasMoreTokens(),"unexpected value");
                for(int i=0;i<gridLines.size();i++){
                    int[] pts=gridLines.get(i);
                    long z=0;
                    boolean anchor=false;
                    int eligible=0;
                    for(int p:pts){
                        z+=w[p];
                        if(p==h || p==k)anchor=true;
                        if(allowed[p])eligible++;
                    }
                    mass[i]=z;
                    if(!anchor && eligible>=2)for(int p:pts)if(allowed[p])add(top[p],z);
                }
                int n=0;
                for(int p=0;p<G;p++)if(allowed[p]){
                    long s=2*mass[through[p][h]]-22*w[p];
                    if(!single)s+=2*mass[through[p][k]];
                    for(long v:top[p])s+=v;
                    score[n++]=s;
                }
                check(n>=m,"candidate count");
                Arrays.sort(score,0,n);
                long bound=-22*w[h];
                if(!single)bound+=2*mass[through[h][k]]-22*w[k];
                for(int i=1;i<=m;i++)bound+=score[n-i];
                long margin=2*total-bound;
                check(margin>0,"invalid bound at "+count+" gap "+margin);
                min=Math.min(min,margin);
                System.out.println(count+","+h+","+k+","+n+","+bound+","+(2*total)+","+margin);
                if(single)current=-1; else pool[k]=false;
            }
        }
        check(current<0 && remaining.isEmpty(),"unfinished blocks "+remaining);
        System.err.println("PASS "+blocks+" blocks, "+count+" rows. Minimum gap "+min);
    }
}
