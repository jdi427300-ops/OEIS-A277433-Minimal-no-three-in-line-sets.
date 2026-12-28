import java.util.*;
import java.util.concurrent.*;
import java.util.stream.*;
public class Quick extends Grid {
  static int[] rank=new int[M*M],raw=new int[M*M];
  static int img(int p,int i){
    if(i>=4)p=p%N*N+p/N;
    for(int j=0;j<i%4;j++)p=rot(p);return p;
  }
  static int pop(long x,long y,long z){return Long.bitCount(x)+Long.bitCount(y)+Long.bitCount(z);}
  static {
    for(int e=0;e<M*M;e++){
      int a=e/M,b=e%M;
      raw[e]=(13-pop(line[3*e],line[3*e+1],line[3*e+2]))*M*M+Math.min(a,b)*M+Math.max(a,b);
    }
    for(int e=0;e<M*M;e++){
      rank[e]=raw[e];
      for(int j=1;j<8;j++)rank[e]=Math.min(rank[e],raw[img(e/M,j)*M+img(e%M,j)]);
    }
  }
  final int[] path=new int[14];
  final int[][] pool=new int[14][M], gain=new int[14][M];
  final long[][] masks=new long[14][3*M];
  final long[] allowed=new long[3*M],vis=new long[14];
  static final long[] big=new long[3*128];
  static int len=0;
  static {
     Set<String> seen=new HashSet<>();
     for(int b=0;b<line.length;b+=3){
       if(pop(line[b],line[b+1],line[b+2])<=7)continue;
       if(seen.add(line[b]+","+line[b+1]+","+line[b+2])){
         System.arraycopy(line,b,big,len,3);len+=3;
       }
     }
  }
  final int limit;
  int extra;
  Quick(int l){limit=l;}
  static long bit(int i){return 1L<<i;}
  void dfs(int d,long x,long y,long z,int n){
    vis[d]++;
    int t=limit-d,h=pop(x,y,z);
    if(h==0){show(path,d,0);System.exit(2);}
    int pairs=t*(t-1)/2;
    int cap=pairs*extra;
    int min=Math.max(1,(h+t-1-cap)/t);
    int[] list=pool[d],g=gain[d],next=pool[d+1];
    long[] old=masks[d-1],now=masks[d];
    int base=path[d-1]*M*3,max=0;
    int sumtop=0;
    for(int j=0;j<n;j++){
      int q=list[j],b=3*q;
      long u=old[b]|line[base+b],v=old[b+1]|line[base+b+1],w=old[b+2]|line[base+b+2];
      now[b]=u;now[b+1]=v;now[b+2]=w;
      int s=pop(u&x,v&y,w&z);
      max=Math.max(max,s);g[j]=s*256-q;
    }
    if(max<min)return;
    if(max==h){
      for(int j=0;j<n;j++)if(g[j]>256*(h-1)){path[d]=list[j];show(path,d+1,0);System.exit(2);}
    }
    if(d>=4 && t>=3 && extra>5){
       int excess=0,top=0;
       for(int i=0;i<len;i+=3){
          int e=pop(x&big[i],y&big[i+1],z&big[i+2])-7;
          excess+=Math.max(e,0);top=Math.max(top,e);
       }
       cap=Math.min(cap,pairs*5+Math.min(excess,top*pairs));
    }
    min=Math.max(1,(h+t-1-cap)/t);
    if(max<min)return;
    for(int j=0;j<n;j++){
      int k=g[j];if(k<=256*(min-1))continue;
      int q=list[j],b=q*3;
      long u=x&~now[b],v=y&~now[b+1],w=z&~now[b+2];
      long ca=u&allowed[b],cb=v&allowed[b+1],cc=w&allowed[b+2];
      int m=0,deficit=0,sg=(k+255)>>8,slack=sg*t+cap-h;
      for(int i=0;i<n;i++){
        int r=list[i];long a=r<64?ca:r<128?cb:cc;
        next[m]=r;
        int take=((g[i]-k-1)>>>31)&(int)(a>>>r);
        m+=take;
        deficit+=take*Math.max(0,3-sg+((g[i]+255)>>8));
      }
      if(m>=t-1 && deficit+slack>=3*(t-1)){path[d]=q;dfs(d+1,u,v,w,m);}
    }
  }
  void run(int e){
    int p=e/M,q=e%M;extra=11-raw[e]/(M*M);
    int n=0;
    for(int i=0;i<M;i++)for(int j=0;j<M;j++)if(rank[i*M+j]>=raw[e])allowed[3*i+(j>>6)]|=bit(j);
    System.arraycopy(line,p*M*3,masks[1],0,3*M);
    for(int i=0;i<M;i++)if(rank[p*M+i]>=raw[e]&&rank[q*M+i]>=raw[e]&&(line[3*e+(i>>6)]&bit(i))==0)pool[2][n++]=i;
    path[0]=p;path[1]=q;
    dfs(2,~line[3*e],~line[3*e+1],((1L<<41)-1)&~line[3*e+2],n);
  }
  public static void main(String[] a)throws Exception{
    int k=Integer.parseInt(a[0]),threads=Integer.parseInt(a[1]),lo=Integer.parseInt(a[2]),hi=Integer.parseInt(a[3]);
    long start=System.nanoTime();
    List<Integer> todo=new ArrayList<>();
    for(int e=0;e<M*M;e++)if(e/M<e%M&&raw[e]==rank[e]&&k+k*(k-1)/2*(11-raw[e]/(M*M))>=M)todo.add(e);
    Collections.sort(todo,Comparator.comparingInt(i->raw[i]));
    System.out.println("k="+k+" total="+todo.size()+" range="+lo+".."+Math.min(hi,todo.size()));
    ForkJoinPool f=new ForkJoinPool(threads);
    f.submit(()->IntStream.range(lo,Math.min(hi,todo.size())).parallel().forEach(i->{
      int e=todo.get(i);Quick s=new Quick(k);s.run(e);
      System.out.println(i+" pair="+e+" length="+(s.extra+2)+" visits="+Arrays.toString(s.vis)+" ms="+(System.nanoTime()-start)/1000000);
    })).get();
    System.out.println("DONE range "+lo+" "+Math.min(hi,todo.size()));
  }
}
