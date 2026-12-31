import java.util.*;
import java.util.concurrent.*;
import java.util.stream.*;
public class Exhaust extends Grid14 {
  static int[] rank=new int[M*M],raw=new int[M*M];
  static int img(int p,int i){
    if(i>=4)p=p%N*N+p/N;
    for(int j=0;j<i%4;j++)p=rot(p);return p;
  }
  static int pop(long x,long y,long z,long r){return Long.bitCount(x)+Long.bitCount(y)+Long.bitCount(z)+Long.bitCount(r);}
  static {
    for(int e=0;e<M*M;e++){
      int a=e/M,b=e%M;
      raw[e]=(14-pop(line[4*e],line[4*e+1],line[4*e+2],line[4*e+3]))*M*M+Math.min(a,b)*M+Math.max(a,b);
    }
    for(int e=0;e<M*M;e++){
      rank[e]=raw[e];
      for(int j=1;j<8;j++)rank[e]=Math.min(rank[e],raw[img(e/M,j)*M+img(e%M,j)]);
    }
  }
  final int[] path=new int[14];
  final int[][] pool=new int[14][M], gain=new int[14][M];
  final long[][] masks=new long[14][4*M];
  final long[] allowed=new long[4*M],vis=new long[14];
  final int limit;
  int extra;
  Exhaust(int l){limit=l;}
  static long bit(int i){return 1L<<i;}
  void dfs(int d,long x,long y,long z,long f,int n){
    vis[d]++;
    int t=limit-d,h=pop(x,y,z,f);
    if(h==0){show(path,d,0);System.exit(2);}
    if(t==0 || n<t)return;
    int min=Math.max(1,(h+t-1-t*(t-1)/2*extra)/t);
    int[] list=pool[d],g=gain[d],next=pool[d+1];
    long[] old=masks[d-1],now=masks[d];
    int base=path[d-1]*M*4,max=0;
    for(int j=0;j<n;j++){
      int q=list[j],b=4*q;
      long u=old[b]|line[base+b],v=old[b+1]|line[base+b+1],w=old[b+2]|line[base+b+2],o=old[b+3]|line[base+b+3];
      now[b]=u;now[b+1]=v;now[b+2]=w;now[b+3]=o;
      int s=pop(u&x,v&y,w&z,o&f);
      max=Math.max(max,s);g[j]=s*256-q;
    }
    if(max<min)return;
    if(max==h){
      for(int j=0;j<n;j++)if(g[j]>256*(h-1)){path[d]=list[j];show(path,d+1,0);System.exit(2);}
    }
    if(t==1)return;
    for(int j=0;j<n;j++){
      int k=g[j];if(k<=256*(min-1))continue;
      int q=list[j],b=q*4;
      long u=x&~now[b],v=y&~now[b+1],w=z&~now[b+2],o=f&~now[b+3];
      long ca=u&allowed[b],cb=v&allowed[b+1],cc=w&allowed[b+2],cd=o&allowed[b+3];
      int m=0;
      for(int i=0;i<n;i++){
        int r=list[i];long a=r<64?ca:r<128?cb:r<192?cc:cd;
        next[m]=r;
        if(g[i]<=k && (a&bit(r))!=0)m++;
      }
      if(m!=0){path[d]=q;dfs(d+1,u,v,w,o,m);}
    }
  }
  void run(int e){
    int p=e/M,q=e%M;extra=12-raw[e]/(M*M);
    int n=0;
    for(int i=0;i<M;i++)for(int j=0;j<M;j++)if(rank[i*M+j]>=raw[e])allowed[4*i+(j>>6)]|=bit(j);
    System.arraycopy(line,p*M*4,masks[1],0,4*M);
    for(int i=0;i<M;i++)if(rank[p*M+i]>=raw[e]&&rank[q*M+i]>=raw[e]&&(line[4*e+(i>>6)]&bit(i))==0)pool[2][n++]=i;
    path[0]=p;path[1]=q;
    dfs(2,~line[4*e],~line[4*e+1],~line[4*e+2],15L&~line[4*e+3],n);
  }
  public static void main(String[] a)throws Exception{
    int k=Integer.parseInt(a[0]),threads=Integer.parseInt(a[1]),lo=Integer.parseInt(a[2]),hi=Integer.parseInt(a[3]);
    long start=System.nanoTime();
    List<Integer> todo=new ArrayList<>();
    for(int e=0;e<M*M;e++)if(e/M<e%M&&raw[e]==rank[e]&&k+k*(k-1)/2*(12-raw[e]/(M*M))>=M)todo.add(e);
    Collections.sort(todo,Comparator.comparingInt(i->raw[i]));
    System.out.println("k="+k+" total="+todo.size()+" range="+lo+".."+Math.min(hi,todo.size()));
    ForkJoinPool f=new ForkJoinPool(threads);
    f.submit(()->IntStream.range(lo,Math.min(hi,todo.size())).parallel().forEach(i->{
      int e=todo.get(i);Exhaust s=new Exhaust(k);s.run(e);
      System.out.println(i+" pair="+e+" length="+(s.extra+2)+" visits="+Arrays.toString(s.vis)+" ms="+(System.nanoTime()-start)/1000000);
    })).get();
    System.out.println("DONE range "+lo+" "+Math.min(hi,todo.size()));
  }
}
