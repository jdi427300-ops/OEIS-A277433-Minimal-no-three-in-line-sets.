import java.util.*;
public class Involution extends Grid{
    static final int L=338,D=6;
    static int[] rep=new int[L],id=new int[M];
    static long[][] compat=new long[L][D];
    static long[][][] mask=new long[L][L][D];
    static int[][] e=new int[L][L];
    static int mode,cap;
    static int mate(int p){return mode==0?675-p:p/N*N+25-p%N;}
    static void init(){
        int n=0;
        for(int p=0;p<M;p++)if(p<mate(p)){rep[n]=p;id[p]=id[mate(p)]=n++;}
        if(n!=L)throw new AssertionError();
        for(int i=0;i<L;i++)for(int j=0;j<=i;j++){
            long[] a=mask[i][j];mask[j][i]=a;
            for(int p:new int[]{rep[i],mate(rep[i])})for(int q:new int[]{rep[j],mate(rep[j])})if(p!=q){
                int k=(p*M+q)*W;
                for(int w=0;w<W;w++)for(long b=line[k+w];b!=0;b&=b-1){
                    int r=id[64*w+Long.numberOfTrailingZeros(b)];a[r>>6]|=1L<<r;
                }
            }
            e[i][j]=e[j][i]=count(a)-(i==j?0:2);
        }
        for(int i=0;i<L;i++)for(int j=0;j<L;j++)
            if(!has(mask[i][i],j)&&!has(mask[j][j],i)){
                compat[i][j>>6]|=1L<<j;cap=Math.max(cap,e[i][j]);
            }
    }
    int[] chosen=new int[6];
    long[] nodes=new long[7];
    int[][] order=new int[7][L],scores=new int[7][L],freq=new int[7][512];
    long[][] blocked=new long[7][D];
    long checks;
    int target;
    void run(int i,int limit){
        target=limit;chosen[0]=i;
        blocked[1]=mask[i][i];
        int n=0;
        for(int j=0;j<L;j++)if(has(compat[i],j)&&rank(j)>=rank(i)){
            order[1][n++]=j;
            scores[1][j]=e[j][j]+e[i][j];
        }
        visit(1,n);
        System.out.println("mode="+mode+" start="+i+" cap="+cap+" nodes="+Arrays.toString(nodes)+" checks="+checks);
    }
    void visit(int d,int n){
        nodes[d]++;
        int left=6-d;
        if(n<left)return;
        int need=target-count(blocked[d])-cap*(left*(left-1)/2);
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
            int p=a[j];
            if(left*s[p]<need)break;
            chosen[d]=p;
            for(int w=0;w<D;w++)cur[w]=prev[w]|mask[p][p][w];
            for(int i=0;i<d;i++)for(int w=0;w<D;w++)cur[w]|=mask[p][chosen[i]][w];
            int[] gain=e[p];int nn=0;
            int nextNeed=target-count(cur)-cap*((left-1)*(left-2)/2);
            int top=0;
            for(int k=0;k<j;k++){
                int q=a[k];if(!has(compat[p],q)||has(cur,q))continue;
                top=Math.max(top,r[q]=s[q]+gain[q]);b[nn++]=q;
            }
            if(top*(left-1)>=nextNeed)visit(d+1,nn);
        }
    }
    void finish(int d,int p){
        checks++;chosen[d]=p;
        int covered=0;
        for(int w=0;w<D;w++){
            long bits=blocked[d][w]|mask[p][p][w];
            for(int k=0;k<d;k++)bits|=mask[p][chosen[k]][w];
            covered+=Long.bitCount(bits);
        }
        if(covered>=target){
            int[] sol=new int[12];int j=0;
            for(int t:chosen){sol[j++]=rep[t];sol[j++]=mate(rep[t]);}
            show(sol,12,2*(L-covered));throw new AssertionError();
        }
    }
    static int rank(int i){
        int p=rep[i],x=Math.min(p/26,25-p/26),y=Math.min(p%26,25-p%26);
        return mode==0?Math.min(x,y)*13+Math.max(x,y):x*13+y;
    }
    public static void main(String[] args){
        mode=Integer.parseInt(args[0]);init();
        java.util.stream.IntStream.range(0,L).parallel().forEach(i->{
            int x=rep[i]/26,y=rep[i]%26;
            if(x>12||y>12||mode==0&&x>y)return;
            new Involution().run(i,L);
        });
    }
}
