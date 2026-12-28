import java.util.*;
import java.io.*;
import java.nio.file.*;
import java.util.concurrent.*;
/** Load previously recorded assignments in descending cost order, without
 * using the searcher's numbers to prune or otherwise affect the result. */
public class Recompute {
    public static void main(String[] args) throws Exception {
        int k=Integer.parseInt(args[0]),threads=Integer.parseInt(args[1]);
        int first=Integer.parseInt(args[2]),last=Integer.parseInt(args[3]);
        List<String[]> jobs=new ArrayList<>();
        List<String> manifest=Files.readAllLines(Path.of("tasks.csv"));
        for(String row: manifest.subList(1,manifest.size())) {
            String[] c=row.split(",");
            int i=Integer.parseInt(c[1]);
            if (Integer.parseInt(c[0])==k && i>=first && i<last)jobs.add(c);
        }
        if(jobs.size()!=last-first)throw new AssertionError("manifest");
        jobs.sort(Comparator.comparingLong(r -> -Long.parseLong(r[8])));
        ExecutorService pool=Executors.newFixedThreadPool(threads);
        List<Future<?>> work=new ArrayList<>();
        for(String[] r:jobs)work.add(pool.submit(()->{
            int i=Integer.parseInt(r[1]);
            if(k==11 && i<216)new ReplayFast(r[7],k,i).run(i);
            else new Replay(r[7],k,i).run(i);
        }));
        pool.shutdown();
        for(Future<?> f:work)f.get();
        System.err.println("Finished "+jobs.size()+" roots.");
    }
}


