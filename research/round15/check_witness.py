from pathlib import Path
import json,runpy
root=Path(__file__).resolve().parent
prior=root.parent/'round13'/'prior'
program=runpy.run_path(str(prior/'verify22.py'))
program['verify']()
S=json.loads((prior/'points.json').read_text())['points']
if not all(4<=x<=21 and 4<=y<=21 for x,y in S):
    raise ArithmeticError("not inside central square")
print("PASS: all 22 points are inside the central 18 by 18 square.")
