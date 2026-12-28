"""Recompute the alternative implementation without changing the archived logs."""
from pathlib import Path
from tempfile import TemporaryDirectory
from check import require, tasks, load, compare
import argparse, subprocess
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--threads",type=int,default=4)
    p.add_argument("--range",type=int,nargs=3,metavar=("K","FIRST","END"))
    a=p.parse_args()
    require(a.threads>0,"thread count")
    jobs=tasks()
    data=load(jobs)
    with TemporaryDirectory(dir=".") as tmp:
        subprocess.run(["javac","-encoding","UTF-8","-d",tmp,"Replay.java","ReplayFast.java","Recompute.java"],check=True)
        for k,i,j in ([a.range] if a.range else [(10,0,634),(11,0,732)]):
            require(k in jobs and 0<=i<j<=len(jobs[k]),"range")
            cmd=["java","-Xmx256m","-cp",tmp,"Recompute",str(k),str(a.threads),str(i),str(j)]
            rows=[]
            with subprocess.Popen(cmd,stdout=subprocess.PIPE,text=True) as java:
                for row in java.stdout:
                    rows.append(row.strip())
                    print(f"k={k}, finished {len(rows)} of {j-i}",flush=True)
                require(java.wait()==0,"abnormal exit")
            compare(k,rows,data,range(i,j))
            print("PASS",k,i,j,flush=True)
if __name__=="__main__":main()
