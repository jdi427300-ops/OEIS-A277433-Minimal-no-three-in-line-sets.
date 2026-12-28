import java.nio.file.*;
import java.util.*;
public class Near {
    public static void main(String[] args)throws Exception{
        int limit=Integer.parseInt(args[1]);
        List<String> rows=Files.readAllLines(Path.of(args[0]));
        java.util.stream.IntStream.range(0,rows.size()).parallel().forEach(idx->{
            int[] v=Arrays.stream(rows.get(idx).split(" ")).mapToInt(Integer::parseInt).toArray();
            Almost s=new Almost();s.slack=Integer.parseInt(args[2]);s.solve(Arrays.copyOfRange(v,1,v.length),limit);
            if(s.m!=v[0])throw new AssertionError();
            System.out.println("row="+idx+" nodes="+s.nodes);
        });
    }
}

