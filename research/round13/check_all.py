"""Run from any directory with Python 3.10+. No third-party packages."""
from pathlib import Path
from subprocess import run
import sys

if __name__=='__main__':
    base=Path(__file__).resolve().parent
    for script in ('prior/lower.py','boundary/verify.py','verify_pairs.py','prior/verify22.py'):
        print('Checking',script,flush=True)
        run([sys.executable, '-B', str(base/script)], cwd=base, check=True)
    print('PASS: 13 <= a(26) <= 22')
