import java.util.*;
import java.nio.file.*;
public class Rings extends Grid {
    public static void main(String[] args)throws Exception{
        TreeMap<Integer,List<int[]>> groups=new TreeMap<>();
        for(String row:Files.readAllLines(Path.of("rings.txt"))){
            int[] a=Arrays.stream(row.split(" ")).mapToInt(Integer::parseInt).toArray();
            long[] h=new long[W];holes(a,a.length,h);
            groups.computeIfAbsent(count(h),i->new ArrayList<>()).add(a);
        }
        int count=0;long nodes=0;
        for(var entry:groups.entrySet()){
            if(entry.getKey()<=Integer.parseInt(args[0])){
                for(int[] b:entry.getValue()){
                    Pivot f=new Pivot();f.solve(b,21);nodes+=f.nodes;count++;
                }
            }
            System.out.println(entry.getKey()+" "+entry.getValue().size()+" checked="+count+" nodes="+nodes);
        }
    }
}
