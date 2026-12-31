"""Full or selective replay. Example: python -B replay.py fast10 --threads 4"""
from audit import ROOT,readlog,require
from verify import runs
import argparse, subprocess, tempfile, json
from pathlib import Path

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('names',nargs='*',help='log stems (default all); use repair5 for local repair')
    parser.add_argument('--threads',type=int,default=4)
    args=parser.parse_args()
    require(args.threads>0,'threads')
    names=set(args.names) or {s[3] for s in runs}|{'repair5'}
    require(names<=({s[3] for s in runs}|{'repair5'}),'unknown task')
    with tempfile.TemporaryDirectory() as t:
        tmp=Path(t)
        loc=ROOT/'27'/'local'
        sources=[*ROOT.glob('*.java'),*loc.glob('*.java')]
        subprocess.run(['javac','-d',t,*map(str,sources)],check=True)
        java=['java','-Xmx320m','-cp',t]
        if 'repair5' in names:
            pts=json.loads((loc/'candidate.json').read_text())['points']
            got=subprocess.check_output(java+['Repair','22','5',*[str(27*x+y) for x,y in pts]],text=True)
            require(got.strip()==(loc/'repair5.log').read_text().strip(),'repair')
            print('PASS repair5',flush=True)
        for n,k,cls,name,lo,hi in runs:
            if name not in names:continue
            print('Running',name,flush=True)
            dest=tmp/(name+'.log')
            with dest.open('wb') as log:
                subprocess.run(java+[cls,str(k),str(args.threads),str(lo),str(hi)],stdout=log,check=True)
            got=readlog(n,k,dest,lo,hi)
            want=readlog(n,k,ROOT/dest.name,lo,hi)
            require(got==want,name)
            print('PASS',name,flush=True)
if __name__=='__main__':
    main()

