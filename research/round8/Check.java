import java.util.*;
import java.nio.file.*;
/** Recheck all input cores directly, with determinant-based lines. */
public class Check {
    static boolean col(int p,int q,int r){
        return (p/26-q/26)*(p%26-r%26)==(p%26-q%26)*(p/26-r/26);
    }
    public static void main(String[] args)throws Exception{
        BitSet[][] lines=new BitSet[676][676];
        int checked=0;
        for(String s:Files.readAllLines(Path.of("combined.txt"))){
            int[] a=Arrays.stream(s.split(" ")).mapToInt(Integer::parseInt).toArray();
            BitSet seen=new BitSet(676);
            if(a.length!=17)throw new AssertionError();
            for(int i=1;i<=16;i++){
                int p=a[i];
                if((i>1&&a[i-1]>=p)||seen.get(p))throw new AssertionError();
                for(int j=1;j<i;j++){
                    int q=a[j];
                    if(lines[p][q]==null){
                        BitSet L=lines[p][q]=new BitSet(676);
                        for(int t=0;t<676;t++)if(col(p,q,t))L.set(t);
                    }
                    seen.or(lines[p][q]);
                }
            }
            if(676-seen.cardinality()!=a[0])throw new AssertionError();
            checked++;
        }
        System.out.println("Checked "+checked+" cores.");
    }
}
