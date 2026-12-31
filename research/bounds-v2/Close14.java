import java.util.*;
import java.util.concurrent.*;
import java.util.stream.*;
public class Close14 extends Grid14 {
  static int[] rank=new int[M*M],raw=new int[M*M];
  static int img(int p,int i){
    if(i>=4)p=p%N*N+p/N;
    for(int j=0;j<i%4;j++)p=rot(p);return p;
  }
  static int pop(long x,long y,long z,long f){return Long.bitCount(x)+Long.bitCount(y)+Long.bitCount(z)+Long.bitCount(f);}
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
  static final long[] big=new long[4*128];
  static int len=0;
  static {
     Set<String> seen=new HashSet<>();
     for(int b=0;b<line.length;b+=4){
       if(pop(line[b],line[b+1],line[b+2],line[b+3])<=7)continue;
       if(seen.add(line[b]+","+line[b+1]+","+line[b+2]+","+line[b+3])){
         System.arraycopy(line,b,big,len,4);len+=4;
       }
     }
  }
  final int limit;
  int extra;
  final int[][] hist=new int[14][197];
  Close14(int l){limit=l;}
  static long bit(int i){return 1L<<i;}
  void dfs(int d,long x,long y,long z,long f,int n){
    vis[d]++;
    int t=limit-d,h=pop(x,y,z,f);
    if(h==0){show(path,d,0);System.exit(2);}
    if(t<=0 || n<t)return;
    int pairs=t*(t-1)/2;
    int cap=pairs*extra;
    int min=Math.max(1,(h+t-1-cap)/t);
    int[] list=pool[d],g=gain[d],next=pool[d+1];
    long[] old=masks[d-1],now=masks[d];
    int[] freq=hist[d];Arrays.fill(freq,0,134,0);
    int base=path[d-1]*M*4,max=0;
    
    for(int j=0;j<n;j++){
      int q=list[j],b=4*q;
      long u=old[b]|line[base+b],v=old[b+1]|line[base+b+1],w=old[b+2]|line[base+b+2],l=old[b+3]|line[base+b+3];
      now[b]=u;now[b+1]=v;now[b+2]=w;now[b+3]=l;
      int s=pop(u&x,v&y,w&z,l&f);
      freq[s]++;max=Math.max(max,s);g[j]=s*512-q;
    }
    if(max<min)return;
    if(max==h){
      for(int j=0;j<n;j++)if(g[j]>512*(h-1)){path[d]=list[j];show(path,d+1,0);System.exit(2);}
    }
    if(t==1)return;
    if(d>=4 && t>=3 && extra>5){
       int excess=0,top=0;long histo=0;
       for(int i=0;i<len;i+=4){
          int e=pop(x&big[i],y&big[i+1],z&big[i+2],f&big[i+3])-7;
          if(e>0)histo+=1L<<(8*e);
       }
       for(int i=7,left=pairs;i>0 && left>0;i--){int take=Math.min(left,(int)(histo>>>(8*i))&255);excess+=take*i;left-=take;}
       cap=Math.min(cap,pairs*5+excess);
    }
    int need=h-cap;
    min=Math.max(1,(need+t-1)/t);
    if(max<min)return;
    if(d>=4 && need>0){
       int sum=0,left=t;
       for(int i=max;i>0 && left>0;i--){
          int take=Math.min(left,freq[i]);sum+=take*i;left-=take;
       }
       if(sum<need)return;
       // If every chosen gain is at most i, total loss below i is at least
       // the sum of t smallest shortfalls over candidates with gain <= i.
       for(int i=min;i<=max;i++)if(freq[i]>0){
          int budget=t*i-need;
          int more=t-freq[i];
          for(int r=i-1;r>=1 && more>0 && budget>=0;r--){
             int count=Math.min(more,freq[r]);more-=count;budget-=count*(i-r);
          }
          if(more==0 && budget>=0){min=i;break;}
       }
    }
    for(int j=0;j<n;j++){
      int k=g[j];if(k<=512*(min-1))continue;
      int q=list[j],b=q*4;
      long u=x&~now[b],v=y&~now[b+1],w=z&~now[b+2],l=f&~now[b+3];
      long c0=u&allowed[b],c1=v&allowed[b+1],c2=w&allowed[b+2],c3=l&allowed[b+3];
      int m=0,deficit=0,sg=(k+511)>>9,slack=sg*t+cap-h;
      for(int i=0;i<n;i++){
        int r=list[i];long a=r<64?c0:r<128?c1:r<192?c2:c3;
        next[m]=r;
        int take=((g[i]-k-1)>>>31)&(int)(a>>>r);
        m+=take;
        deficit+=take*Math.max(0,3-sg+((g[i]+511)>>9));
      }
      if(m>=t-1 && deficit+slack>=3*(t-1)){path[d]=q;dfs(d+1,u,v,w,l,m);}
    }
  }
  void run(int e){
    int p=e/M,q=e%M;extra=12-raw[e]/(M*M);
    int n=0;
    for(int i=0;i<M;i++)for(int j=0;j<M;j++)if(rank[i*M+j]>=raw[e])allowed[4*i+(j>>6)]|=bit(j);
    System.arraycopy(line,p*M*4,masks[1],0,4*M);
    for(int i=0;i<M;i++)if(rank[p*M+i]>=raw[e]&&rank[q*M+i]>=raw[e]&&(line[4*e+(i>>6)]&bit(i))==0)pool[2][n++]=i;
    path[0]=p;path[1]=q;
    dfs(2,~line[4*e],~line[4*e+1],~line[4*e+2],((1L<<4)-1)&~line[4*e+3],n);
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
      int e=todo.get(i);Close14 s=new Close14(k);s.run(e);
      System.out.println(i+" pair="+e+" length="+(s.extra+2)+" visits="+Arrays.toString(s.vis)+" ms="+(System.nanoTime()-start)/1000000);
    })).get();
    System.out.println("DONE range "+lo+" "+Math.min(hi,todo.size()));
  }
}
