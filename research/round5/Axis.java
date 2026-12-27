import java.util.*;
public class Axis extends Mirror {
    Axis(){super(0);}
    static final int[][] bits=new int[L][L];
    static {
        for(int i=N;i<L;i++)for(int j=N;j<L;j++)bits[i][j]=(int)(masks[i][j][0]&FIX);
    }
    int[][] order=new int[12][L],coverage=new int[12][L], bucket=new int[12][30];
    int[] chosen=new int[12];
    long[] nodes=new long[12],hit=new long[27];
    long[][] blocked=new long[12][D];
    int target,total,record=0;
    void run(int t,int size){
        target=t;total=size;
        for(int i=N;i<L;i++){order[0][i-N]=i;coverage[0][i]=bits[i][i];}
        visit(0,325,0);
        System.out.println("size="+size+" target="+t+" nodes="+Arrays.toString(nodes)+" hit="+Arrays.toString(hit));
    }
    void visit(int d,int n,int H){
        nodes[d]++;
        int h=total-d, s=Integer.bitCount(H);
        if(h==0){
            hit[s]++;
            if(s>record){record=s;dump(s);}
            return;
        }
        if(n<h)return;
        int[] a=order[d],b=order[d+1],c=coverage[d],cc=coverage[d+1],freq=bucket[d];
        int max=2*d+1;
        Arrays.fill(freq,0);
        for(int j=0;j<n;j++)freq[Integer.bitCount(c[a[j]]&~H)]++;
        int need=target-s-h*(h-1),r=h,top=0;
        for(int j=max;j>=0&&r>0;j--){
            int z=Math.min(r,freq[j]);r-=z;top+=z*j;
        }
        if(top<need)return;
        int bound=0;
        // If the best h future scores fail, no completion among remaining options.
        for(int j=0;j<=max;j++){int z=freq[j];freq[j]=bound;bound+=z;}
        for(int j=0;j<n;j++){int p=a[j];b[freq[Integer.bitCount(c[p]&~H)]++]=p;}
        System.arraycopy(b,0,a,0,n);
        long[] prev=blocked[d],cur=blocked[d+1];
        for(int j=n-1;j>=h-1;j--){
            int p=a[j],hh=H|c[p],gain=Integer.bitCount(hh)-s;
            if(h*gain<need)break;
            chosen[d]=p;
            if(h==1){visit(d+1,0,hh);continue;}
            for(int w=0;w<D;w++)cur[w]=prev[w]|masks[p][p][w];
            for(int i=0;i<d;i++){
                long[] g=masks[p][chosen[i]];
                for(int w=0;w<D;w++)cur[w]|=g[w];
            }
            int nn=0;
            for(int u=0;u<j;u++){
                int q=a[u];if(!has(compatible[p],q)||has(cur,q))continue;
                cc[q]=c[q]|bits[p][q];b[nn++]=q;
            }
            visit(d+1,nn,hh);
        }
    }
    void dump(int s){
        int[] sol=new int[2*total];int m=0;
        for(int i=0;i<total;i++)for(int p:orbit[chosen[i]])sol[m++]=p;
        System.out.print("axis="+s+" ");long[] all=new long[W];holes(sol,m,all);show(sol,m,count(all));
    }
    public static void main(String[] args){new Axis().run(Integer.parseInt(args[0]),Integer.parseInt(args[1]));}
}
