import java.util.*;
/** Enumerate invariant cores by whole orbits. */
public class Rect extends Grid {
    final ArrayList<int[]> groups=new ArrayList<>();
    int m, small, minVacancies=676;
    int[] path=new int[8];
    long[] totals=new long[23];
    long[][] A,B,C;
    long[] lo,mi,hi;
    static long mask(int n){return n>63?-1L:n<=0?0:(1L<<n)-1;}
    static boolean hit(long a,long b,long c,int j){return ((j<64?a:j<128?b:c)&(1L<<j))!=0;}
    int mode,side,height;
    void run(int mode){this.mode=mode;
        int zmax=(side-1)*26+height-1;
        for(int i=0;i<side;i++)for(int j=0;j<height;j++){
            int p=i*N+j, q=i*N+height-1-j;
            if(p==zmax-p)continue;
            if(p<=Math.min(q,Math.min(zmax-p,zmax-q)))
                groups.add(p==q||p==zmax-q?new int[]{p,zmax-p}:new int[]{p,q,zmax-p,zmax-q});
        }
        groups.sort(Comparator.comparingInt(g->g.length));
        m=groups.size();if(m>192)throw new Error();
        while(small<m&&groups.get(small).length==2)small++;
        A=new long[m][m];B=new long[m][m];C=new long[m][m];
        lo=new long[m];mi=new long[m];hi=new long[m];
        long[] z=new long[W];
        for(int i=0;i<m;i++)for(int j=0;j<=i;j++){
            reset(z);
            for(int p:groups.get(i))for(int q:groups.get(j))if(p!=q){
                int pos=(p*M+q)*W;
                for(int w=0;w<W;w++)z[w]&=~line[pos+w];
            }
            long a=0,b=0,c=0;
            for(int k=0;k<m;k++)if(has(z,groups.get(k)[0])){
                if(k<64)a|=1L<<k;else if(k<128)b|=1L<<k;else c|=1L<<k;
            }
            A[i][j]=a;B[i][j]=b;C[i][j]=c;
        }
        for(int i=0;i<m;i++)for(int j=i+1;j<m;j++)
            if(hit(A[j][j],B[j][j],C[j][j],i)){
                if(j<64)lo[i]|=1L<<j;else if(j<128)mi[i]|=1L<<j;else hi[i]|=1L<<j;
            }
        long x=mask(m),y=mask(m-64),z0=mask(m-128);
        visit(0,0,x,y,z0,x,y,z0);
        System.err.println("side="+side+" height="+height+" total="+totals[16]+" bound="+probe+" hit="+hit);
    }
    void visit(int d,int n,long x,long y,long z,long a,long b,long c){
        totals[n]++;
        int v=4*(Long.bitCount(x)+Long.bitCount(y)+Long.bitCount(z))-2*Long.bitCount(x&mask(small));
        if(n==target){
            if(v<=max){
                probe++;
                int t=0;
                for(int j=0;j<d;j++)for(int p:groups.get(path[j]))cur[t++]=p;
                if((side+height)%2==0){
                    boolean fits=true;
                    for(int p:cur)if(p%N<(height-side)/2){fits=false;break;}
                    if(fits)return;
                }
                for(int y0=0;y0==0;y0++){
                    for(int j=0;j<16;j++)translated[j]=cur[j]+y0;
                    holes(translated,16,hbuf);
                    int h=count(hbuf);
                    if(h<=max){
                        Arrays.sort(translated);
                        StringBuilder sb=new StringBuilder(side+" "+height+" "+h);
                        for(int p:translated)sb.append(" ").append(p);
                        System.out.println(sb);hit++;
                    }
                }
            }
            return;
        }
        if(n>target)return;
        while((a|b|c)!=0){
            int i;
            if(a!=0){i=Long.numberOfTrailingZeros(a);a&=a-1;}
            else if(b!=0){i=64+Long.numberOfTrailingZeros(b);b&=b-1;}
            else{i=128+Long.numberOfTrailingZeros(c);c&=c-1;}
            long[] r=A[i],s=B[i],t=C[i];
            long u=x&r[i],v1=y&s[i],w=z&t[i];
            for(int j=0;j<d;j++){int q=path[j];u&=r[q];v1&=s[q];w&=t[q];}
            path[d]=i;
            visit(d+1,n+(i<small?2:4),u,v1,w,a&u&lo[i],b&v1&mi[i],c&w&hi[i]);
        }
    }
    int target,max;
    int[] cur=new int[16], translated=new int[16];
    long[] hbuf=new long[W];long probe,hit;
    public static void main(String[] args){
        java.util.stream.IntStream.rangeClosed(8,25).parallel().forEach(s->{
            for(int height=s+1;height<=26;height++){
                Rect c=new Rect();c.height=height;c.target=16;c.max=Integer.parseInt(args[0]);c.side=s;
                c.run(0);
            }
        });
    }
}
