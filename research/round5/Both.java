import java.util.*;
public class Both extends Mirror{
    Both(){super(0);}
    static final int[][] edge=new int[L][L];
    static int cap;
    // Count off-axis orbits excluding endpoints, without deducting overlaps.
    static {
        for(int i=N;i<L;i++)for(int j=0;j<L;j++){
            int v=0;for(long x:masks[i][j])v+=Long.bitCount(x);
            v-=Long.bitCount(masks[i][j][0]&FIX);
            if(i!=j)v-=j<N?1:2;
            edge[i][j]=v;
            if(i!=j&&j>=N&&has(compatible[i],j))cap=Math.max(cap,v);
        }
    }
    int target=325,total,shard;
    static int shards;
    int[] chosen=new int[10];
    long[] nodes=new long[10];
    int[][] order=new int[10][L],scores=new int[10][L],fval=new int[10][N],freq=new int[10][512];
    long[][] blocked=new long[10][D];
    long checks;
    void run(int n){
        total=n;
        for(int i=N;i<L;i++){
            order[0][i-N]=i;
            int u=0,v=0;
            for(int j=0;j<N;j++)if(has(compatible[i],j)){
                int b=edge[i][j];if(b>u){v=u;u=b;}else v=Math.max(v,b);
            }
            scores[0][i]=edge[i][i]+u+v;
        }
        visit(0,325);
        System.out.println("shard="+shard+" size="+(2*n+2)+" cap="+cap+" nodes="+Arrays.toString(nodes)+" checks="+checks);
    }
    void visit(int d,int n){
        nodes[d]++;
        int left=total-d;
        if(n<left)return;
        int u=0,v=0;
        for(int t=0;t<N;t++)if(!has(blocked[d],t)){
            int b=fval[d][t];if(b>u){v=u;u=b;}else v=Math.max(v,b);
        }
        int covered=-Long.bitCount(blocked[d][0]&FIX);
        for(long x:blocked[d])covered+=Long.bitCount(x);
        int need=target-covered-u-v-cap*(left*(left-1)/2);
        int[] a=order[d],b=order[d+1],s=scores[d],r=scores[d+1];
        if(left==1){
            for(int j=0;j<n;j++)if(s[a[j]]>=need)finish(d,a[j]);
            return;
        }
        int[] f=freq[d];int max=0;
        for(int j=0;j<n;j++)max=Math.max(max,s[a[j]]);
        if(left*max<need)return;
        Arrays.fill(f,0,max+1,0);
        for(int j=0;j<n;j++)f[s[a[j]]]++;
        int z=0;
        for(int i=0;i<=max;i++){int tmp=f[i];f[i]=z;z+=tmp;}
        for(int j=0;j<n;j++)b[f[s[a[j]]]++]=a[j];
        System.arraycopy(b,0,a,0,n);
        long[] prev=blocked[d],cur=blocked[d+1];
        for(int j=n-1;j>=left-1;j--){
            if(d==0&&j%shards!=shard)continue;
            int p=a[j];
            if(left*s[p]<need)break;
            chosen[d]=p;
            for(int w=0;w<D;w++)cur[w]=prev[w]|masks[p][p][w];
            for(int i=0;i<d;i++)for(int w=0;w<D;w++)cur[w]|=masks[p][chosen[i]][w];
            int[] e=edge[p];
            for(int t=0;t<N;t++)fval[d+1][t]=fval[d][t]+e[t];
            int nn=0;
            for(int k=0;k<j;k++){
                int q=a[k];if(!has(compatible[p],q)||has(cur,q))continue;
                r[q]=s[q]+e[q];b[nn++]=q;
            }
            visit(d+1,nn);
        }
    }
    int[] sol=new int[22], gain=new int[N];
    long[] tmp=new long[D];
    void finish(int d,int p){
        checks++;chosen[d]=p;
        int holes=0;
        for(int w=0;w<D;w++){
            long b=blocked[d][w]|masks[p][p][w];
            for(int k=0;k<d;k++)b|=masks[p][chosen[k]][w];
            tmp[w]=b;holes+=Long.bitCount(b);
        }
        holes=325-holes+Long.bitCount(tmp[0]&FIX);
        for(int i=0;i<N;i++){
            if(has(tmp,i))continue;
            gain[i]=fval[d][i]+edge[p][i];
            for(int j=0;j<i;j++)if(!has(tmp,j)&&gain[i]+gain[j]>=holes){
                int t=0;
                for(int k=0;k<=d;k++)for(int a:orbit[chosen[k]])sol[t++]=a;
                sol[t++]=27*i;sol[t++]=27*j;
                long[] board=new long[W];holes(sol,t,board);
                if(count(board)==0){show(sol,t,0);throw new AssertionError();}
            }
        }
    }
    public static void main(String[] args){
        int n=Integer.parseInt(args[0]);shards=Integer.parseInt(args[1]);
        java.util.stream.IntStream.range(0,shards).parallel().forEach(j->{
            Both o=new Both();o.shard=j;o.run(n);
        });
    }
}
