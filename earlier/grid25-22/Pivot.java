import java.util.*;
/** Exact extension search. Choose a still uncovered cell and branch on its witnesses. */
public class Pivot extends Grid {
    static final int B=256;
    int[] a=new int[32],free=new int[M],path=new int[32];
    int[][] pairs=new int[B][];
    int[] order=new int[B];
    long[][] l=new long[B+1][B],h=new long[B+1][B],u=new long[B+1][B],v=new long[B+1][B];
    int m,base;
    long nodes;
    int first(long x,long y,long z,long e){
        int p=0;
        if(x!=0)p=Long.numberOfTrailingZeros(x);
        else if(y!=0)p=64+Long.numberOfTrailingZeros(y);
        else if(z!=0)p=128+Long.numberOfTrailingZeros(z);
        else p=192+Long.numberOfTrailingZeros(e);
        return p;
    }
    // Add one or two points, removing every cell they cover, including themselves.
    void add(int d,int k,long x,long y,long z,long e,long cx,long cy,long cz,long ce,int i,int j){
        do{
            x&=~l[B][i];y&=~h[B][i];z&=~u[B][i];e&=~v[B][i];
            for(int t=0;t<d;t++){
                int q=path[t]; x&=~l[q][i];y&=~h[q][i];z&=~u[q][i];e&=~v[q][i];
            }
            a[base+d]=free[i];path[d++]=i;k--;
            i=j;j=-1;
        }while(i>=0);
        visit(d,k,x,y,z,e,cx&x,cy&y,cz&z,ce&e);
    }
    void visit(int d,int k,long x,long y,long z,long e,long cx,long cy,long cz,long ce){
        nodes++;
        if((x|y|z|e)==0){show(a,d+base,0);System.exit(0);}
        if(k==0||(cx|cy|cz|ce)==0)return;
        if(k==1){
            // The last point has to cover every remaining hole.
            for(int w=0;w<4;w++){
                long bits=w==0?x:w==1?y:w==2?z:e;
                while(bits!=0){
                    int r=w*64+Long.numberOfTrailingZeros(bits);bits&=bits-1;
                    long f=l[B][r],g=h[B][r],b=u[B][r],o=v[B][r];
                    for(int t=0;t<d;t++){int q=path[t];f|=l[q][r];g|=h[q][r];b|=u[q][r];o|=v[q][r];}
                    cx&=f;cy&=g;cz&=b;ce&=o;
                    if((cx|cy|cz|ce)==0)return;
                }
            }
            add(d,k,x,y,z,e,cx,cy,cz,ce,first(cx,cy,cz,ce),-1);
            return;
        }
        int r=0;
        for(int t=0;t<m;t++){
            r=order[t];
            if(((r<64?x:r<128?y:r<192?z:e)&(1L<<r))!=0)break;
        }
        long f=l[B][r],g=h[B][r],b=u[B][r],o=v[B][r];
        for(int t=0;t<d;t++){int q=path[t];f|=l[q][r];g|=h[q][r];b|=u[q][r];o|=v[q][r];}
        f&=cx;g&=cy;b&=cz;o&=ce;
        while((f|g|b|o)!=0){
            int i=first(f,g,b,o);
            long mask=~(1L<<i);
            if(i<64){cx&=mask;f&=mask;}else if(i<128){cy&=mask;g&=mask;}else if(i<192){cz&=mask;b&=mask;}else{ce&=mask;o&=mask;}
            add(d,k,x,y,z,e,cx,cy,cz,ce,i,-1);
        }
        for(int ij:pairs[r]){
            int i=ij>>8,j=ij&255;
            if(((i<64?cx:i<128?cy:i<192?cz:ce)&(1L<<i))==0||((j<64?cx:j<128?cy:j<192?cz:ce)&(1L<<j))==0)continue;
            // An old point on ij would already have made i and j single witnesses for r.
            add(d,k,x,y,z,e,cx,cy,cz,ce,i,j);
        }
    }
    static long word(int n){return n>=64?-1L:n<=0?0:(1L<<n)-1;}
    void solve(int[] core,int limit){
        base=core.length;System.arraycopy(core,0,a,0,base);
        long[] holes=new long[W],temp=new long[W];holes(a,base,holes);
        m=list(holes,free);
        if(m>B)throw new IllegalArgumentException();
        Integer[] idx=new Integer[m];int[] cost=new int[m];
        int[] pq=new int[m*m];
        for(int r=0;r<m;r++){
            int len=0;
            idx[r]=r;
            place(temp,holes,a,base,free[r]);
            for(int i=0;i<m;i++){
                if(!has(temp,free[i])){
                    if(i<64)l[B][r]|=1L<<i;else if(i<128)h[B][r]|=1L<<i;else if(i<192)u[B][r]|=1L<<i;else v[B][r]|=1L<<i;
                    cost[r]+=10;
                }
                if(i==r)continue;
                int pos=(free[i]*M+free[r])*W;
                for(int j=0;j<m;j++){
                    int p=free[j];
                    if((line[pos+(p>>6)]&(1L<<p))!=0){
                        if(j<64)l[i][r]|=1L<<j;else if(j<128)h[i][r]|=1L<<j;else if(j<192)u[i][r]|=1L<<j;else v[i][r]|=1L<<j;
                        if(j>i&&j!=r&&has(temp,p)&&has(temp,free[i]))pq[len++]=i*256+j;
                    }
                }
            }
            pairs[r]=Arrays.copyOf(pq,len);cost[r]+=len;
        }
        Arrays.sort(idx,Comparator.comparingInt(i->cost[i]));
        for(int i=0;i<m;i++)order[i]=idx[i];
        long x=word(m),y=word(m-64),z=word(m-128),e=word(m-192);
        visit(0,limit-base,x,y,z,e,x,y,z,e);
    }
    static int transform(int p,int i){
        if(i>=4)p=p%N*N+p/N;
        for(int j=0;j<i%4;j++)p=rot(p);
        return p;
    }
    public static void main(String[] args){
        if(N!=25)throw new IllegalArgumentException();
        int[] b=Extension.CORE;
        int omit=Integer.parseInt(args[1]),limit=Integer.parseInt(args[0]);
        int[][] maps=new int[8][16];
        for(int i=0;i<8;i++)for(int j=0;j<16;j++)
            maps[i][j]=Arrays.binarySearch(b,transform(b[j],i));
        int count=0;long sum=0;
        next:for(int mask=0;mask<65536;mask++){
            if(Integer.bitCount(mask)!=omit)continue;
            for(int i=1;i<8;i++){
                int other=0;
                for(int j=0;j<16;j++)if((mask&(1<<j))!=0)other|=1<<maps[i][j];
                if(other<mask)continue next;
            }
            int[] core=new int[16-omit];
            for(int j=0,t=0;j<16;j++)if((mask&(1<<j))==0)core[t++]=b[j];
            Pivot f=new Pivot();
            f.solve(core,limit);
            sum+=f.nodes;count++;
            System.out.println(mask+" free="+f.m+" nodes="+f.nodes);
        }
        System.out.println("No solution: classes="+count+" nodes="+sum);
    }
}
