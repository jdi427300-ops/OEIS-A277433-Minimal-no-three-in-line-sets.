"""Render the two conditional results directly from the verification inputs."""
from pathlib import Path
import json
from verify import diag_peel, index, POINTS

base = Path(__file__).parent
solution = set(map(tuple, json.loads((base/'prior/points.json').read_text())['points']))
forbid = {index(t) for t in diag_peel}
bad = {p for p in POINTS if index(p) in forbid}
assert len(solution)==22 and all(4<=x<=21 and 4<=y<=21 for x,y in solution)
out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1060 640" width="1060" height="640">',
       '<rect width="1060" height="640" fill="#f6f6ef"/>',
       '<g font-family="Microsoft YaHei, PingFang SC, sans-serif" fill="#12384a">']
def label(x,y,size,s,color='#12384a',weight=400):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}">{s}</text>')
label(48,45,16,'A277433    /    26 × 26     •     09', '#137970',700)
label(48,91,25,'12 颗至少有 1 颗在浅黄区域',weight=700)
label(571,91,25,'若 12 颗且 m + d = 12',weight=700)
label(48,121,16,'对照组 · 青点是已验证的 22 颗摆法')
label(571,121,16,f'红叉标出此条件下排除的 {len(bad)} 个格点')
for side,x0 in enumerate((53,576)):
    out.append(f'<rect x="{x0-8}" y="147" width="416" height="416" rx="4" fill="{("#ffffff" if side else "#ffedb8")}"/>')
    if not side:
        out.append(f'<rect x="{x0+56}" y="211" width="288" height="288" fill="white" stroke="#c6ab62"/>')
    for x,y in POINTS:
        a,b=x0+16*x,155+16*(25-y)
        if side and (x,y) in bad:
            out.append(f'<path d="M{a-4} {b-4}l8 8m0 -8l-8 8" stroke="#c53327" stroke-width="2.7" stroke-linecap="round"/>')
        else:
            mark=not side and (x,y) in solution
            out.append(f'<circle cx="{a}" cy="{b}" r="{5.8 if mark else 1.65}" fill="{("#00766c" if mark else "#9aaeb2")}"/>')
    for i in (0,5,10,15,20,25):
        label(x0+16*i-5,582,12,i)
        label(x0-32,159+16*(25-i),12,i)
label(48,619,15,'中央白区为 18 × 18，饱和仍要求覆盖全盘。')
label(571,619,15,'m 计横竖连线，d 计斜率为 ±1 的连线。')
out.append('</g></svg>')
(base/'board.svg').write_text('\n'.join(out),encoding='utf-8')

