import java.util.*;
import java.util.stream.*;
import java.util.concurrent.*;

/**
 * Independent deterministic replay of the 13 by 13 search.
 * No Grid, Ten, Cap or Quick dependencies. Uses all integer determinants.
 * Usage: java ReplayFast [Ten|Cap|Quick] k start stop threads
 * Ranges are zero-based, half-open.  Quick assumes no solutions smaller than k.
 */
public final class ReplayFast {
    static final int SIDE=13, N=169;
    static int x(int p){ return p/13; }
    static int y(int p){ return p%13; }
    static int[] images(int p) {
        int a=x(p),b=y(p),c=12-a,d=12-b;
        return new int[]{13*a+b,13*a+d,13*c+b,13*c+d,13*b+a,13*b+c,13*d+a,13*d+c};
    }
    static int key(int a,int b){ return Math.min(a,b)*N+Math.max(a,b); }
    static int count(long a,long b,long c){
        return Long.bitCount(a)+Long.bitCount(b)+Long.bitCount(c);
    }
    static final int[][] group=new int[N][N];
    static final long[][] lo=new long[N][N],md=new long[N][N],hi=new long[N][N];
    static final List<Integer> tasks=new ArrayList<>();
    static final List<long[]> longLines=new ArrayList<>();
    static final int STRIDE=N*N;
    static {
        Set<BitSet> seen=new HashSet<>();
        for(int p=0;p<N;p++) for(int q=p+1;q<N;q++){
            BitSet line=new BitSet(192);
            for(int s=0;s<N;s++)
                if((x(p)-x(s))*(y(q)-y(s))==(y(p)-y(s))*(x(q)-x(s)))line.set(s);
            int L=line.cardinality();
            long[] words=Arrays.copyOf(line.toLongArray(),3);
            if(L>=8 && seen.add(line))longLines.add(words);
            lo[p][q]=lo[q][p]=words[0];
            md[p][q]=md[q][p]=words[1];
            hi[p][q]=hi[q][p]=words[2];
            int id=STRIDE;
            int[] a=images(p),b=images(q);
            for(int r=0;r<8;r++)id=Math.min(id,key(a[r],b[r]));
            group[p][q]=group[q][p]=id-L*STRIDE;
            if(id==key(p,q))tasks.add(group[p][q]);
        }
        Collections.sort(tasks);
        if(longLines.size()!=48)throw new AssertionError();
    }
    static final long[] la=new long[48],lb=new long[48],lc=new long[48];
    static {
        for(int i=0;i<48;i++) {
            long[] l=longLines.get(i);
            la[i]=l[0];lb[i]=l[1];lc[i]=l[2];
        }
    }
    final int size,first,extra;
    final boolean adaptive,exact;
    final int[] chosen=new int[13];
    final long[] visits=new long[14];
    final int[][] pool=new int[13][N],value=new int[13][N];
    final long[][] coverA=new long[13][N],coverB=new long[13][N],coverC=new long[13][N];
    ReplayFast(String mode,int limit,int task){
        size=limit;
        first=tasks.get(task);
        extra=-Math.floorDiv(first,STRIDE)-2;
        adaptive=!mode.equals("Ten");
        exact=mode.equals("Quick");
    }
    static boolean contains(long a,long b,long c,int p){
        long w=p<64?a:p<128?b:c;
        return ((w >>> (p%64)) & 1)!=0;
    }
    void solved(int n){
        System.out.println("FOUND "+Arrays.toString(Arrays.copyOf(chosen,n)));
        throw new IllegalStateException("candidate needs verification");
    }
    int allowance(long a,long b,long c,int d,int left){
        int pairs=left*(left-1)/2;
        int bound=pairs*extra;
        if(adaptive && d>=4 && left>=3 && extra>5){
            int sum=0,max=0;
            for(int i=0;i<48;i++){
                int e=Math.max(0,count(a&la[i],b&lb[i],c&lc[i])-7);
                sum+=e;max=Math.max(max,e);
            }
            bound=Math.min(bound,5*pairs+Math.min(sum,max*pairs));
        }
        return bound;
    }
    void dfs(int d,int n,long a,long b,long c){
        visits[d]++;
        int holes=count(a,b,c),left=size-d;
        if(holes==0)solved(d);
        int[] candidates=pool[d],scores=value[d];
        long[] A=coverA[d],B=coverB[d],C=coverC[d];
        int maximum=0;
        for(int j=0;j<n;j++){
            int p=candidates[j];
            // A child only sees candidates of its parent and a subset of its holes.
            // Reuse the parent's intersection and add the newest line.
            int q=chosen[d-1], f=chosen[0];
            long u=(d==2?lo[f][p]:coverA[d-1][p]) | lo[q][p];
            long v=(d==2?md[f][p]:coverB[d-1][p]) | md[q][p];
            long w=(d==2?hi[f][p]:coverC[d-1][p]) | hi[q][p];
            A[p]=u&a;B[p]=v&b;C[p]=w&c;
            int score=scores[p]=count(A[p],B[p],C[p]);
            maximum=Math.max(maximum,score);
            if(score==holes){chosen[d]=p;solved(d+1);}
        }
        if(left==1 || maximum*left+extra*left*(left-1)/2<holes)return;
        int bonus=allowance(a,b,c,d,left);
        if(maximum*left+bonus<holes)return;
        for(int j=0;j<n;j++){
            int p=candidates[j],score=scores[p];
            if(left*score+bonus<holes)continue;
            int m=0;
            int upper=score+bonus+(left-1)*(score-3);
            for(int k=0;k<n;k++){
                int q=candidates[k];
                if(scores[q]>score || (scores[q]==score && q<=p))continue;
                if(group[p][q]<first || contains(A[p],B[p],C[p],q))continue;
                pool[d+1][m++]=q;
                if(exact)upper+=Math.max(0,scores[q]-(score-3));
            }
            if(m==0 || (exact && (m<left-1 || upper<holes)))continue;
            chosen[d]=p;
            dfs(d+1,m,a^A[p],b^B[p],c^C[p]);
        }
    }
    void run(int id){
        int code=Math.floorMod(first,STRIDE);
        int p=chosen[0]=code/N,q=chosen[1]=code%N;
        int n=0;
        for(int r=0;r<N;r++){
            if(contains(lo[p][q],md[p][q],hi[p][q],r))continue;
            if(group[p][r]>=first && group[q][r]>=first)pool[2][n++]=r;
        }
        dfs(2,n,~lo[p][q],~md[p][q],(~hi[p][q])&0x1ffffffffffL);
        System.out.println(id+" pair="+code+" length="+(extra+2)+" visits="+Arrays.toString(visits)+" ms=0");
    }
    public static void main(String[] args)throws Exception {
        String mode=args[0];
        if(!List.of("Ten","Cap","Quick").contains(mode))throw new IllegalArgumentException();
        int k=Integer.parseInt(args[1]),start=Integer.parseInt(args[2]),stop=Integer.parseInt(args[3]);
        ForkJoinPool threads=new ForkJoinPool(Integer.parseInt(args[4]));
        threads.submit(()->IntStream.range(start,stop).parallel()
            .forEach(i->new ReplayFast(mode,k,i).run(i))).get();
        threads.shutdown();
    }
}


