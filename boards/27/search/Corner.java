import java.util.*;
/** Split the last translate into subproblems for the four-word solver. */
public class Corner extends Grid {
    final Pivot f = new Pivot();
    int calls;
    void go(int[] a) {
        int n=a.length;
        long[] open=new long[W];
        holes(a,n,open);
        if(count(open)<=256){ f.solve(a,22);calls++;return; }
        if(n>=22)return;
        int r=-1,low=Integer.MAX_VALUE;
        long[] next=new long[W];
        for(int i=0;i<M;i++)if(has(open,i)){
            place(next,open,a,n,i);
            int cost=count(open)-count(next);
            for(int j=0;j<M;j++)if(has(next,j)){
                int pos=(i*M+j)*W;
                for(int w=0;w<W;w++)cost+=Long.bitCount(line[pos+w]&next[w]);
            }
            if(cost<low){low=cost;r=i;}
        }
        place(next,open,a,n,r);
        System.out.println("holes="+count(open)+" pivot="+r+" depth="+n);
        for(int i=0;i<M;i++)if(has(open,i)){
            if(!has(next,i)){
                int[] b=Arrays.copyOf(a,n+1);b[n]=i;go(b);
            }else if(n+2<=22){
                for(int j=0;j<i;j++)if(has(next,j) &&
                    (line[(i*M+r)*W+(j>>6)]&(1L<<j))!=0){
                    int[] b=Arrays.copyOf(a,n+2);b[n]=i;b[n+1]=j;go(b);
                }
            }
        }
    }
    public static void main(String[] args){
        int[] a={222,273,274,301,303,325,327,348,350,372,374,401,402,453};
        for(int i=0;i<a.length;i++)a[i]=(a[i]/26+9)*27+a[i]%26+9;
        Corner x=new Corner();
        x.go(a);
        System.out.println("DONE calls="+x.calls+" nodes="+x.f.nodes+" seed="+Arrays.toString(a));
    }
}
