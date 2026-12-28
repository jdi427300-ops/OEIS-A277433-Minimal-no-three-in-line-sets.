"""Generate a standalone step viewer from the certified 21-line branch."""
import json
from pathlib import Path
from verify import POINTS, DEPTH, TYPES, CHAIN21

base=Path(__file__).parent
data=json.loads((base/'certificates.json').read_text())
steps=[dict(name='反设',title='先限制落子范围',desc='假设 12 颗全部落在中央 20 × 20 内，四个方向的连线合计至多 21 条。浅灰的外围仍须全部封住。',out=[],mark=[])]
removed=set()
for name in CHAIN21[:-1]:
    f,t,sign=data[name]['conditions'][0]
    ids=[i for i,j in enumerate(TYPES) if f[j] and DEPTH[i]>=3]
    if sign==1:
        width=max(DEPTH[i] for i in ids)+1
        assert all(f[j]==int(DEPTH[i]<width) for i,j in enumerate(TYPES))
        title=f'最外 {width} 圈至少有 {t+1} 颗'
        desc=f'假如这一区域至多有 {t} 颗，整数不等式就会矛盾。浅橙标出区域内尚未排除的位置。'
    else:
        assert t==1 and not removed.intersection(ids)
        removed.update(ids)
        x,y=POINTS[ids[0]]
        title=f'排除 {len(ids)} 个对称位置'
        desc=f'这些位置包括 ({x}, {y})。任取其中一个放棋，都会与已有条件矛盾。棋局本身无需对称。'
    steps.append(dict(name=name,title=title,desc=desc,out=sorted(removed),mark=ids))
assert len(removed)==200 and len(steps)==35
steps.append(dict(name='done21',title='最后 200 个候选位置也不够',desc='在剩余位置任取 12 颗，覆盖所需的总权重仍超出上限。故四个方向至少有 22 条连线。',out=sorted(removed),mark=[]))
html="""<!doctype html><html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>12 颗候选布局的 35 步排除证明</title>
<style>
*{box-sizing:border-box}body{background:#f5f3ed;color:#193741;font:16px/1.65 system-ui,sans-serif;margin:0;padding:4vw}main{max-width:1060px;margin:auto}header{border-top:3px solid #1e494e;padding-top:14px;letter-spacing:2px;color:#116961;font-size:13px;font-weight:bold}h1{font-size:clamp(23px,3.1vw,36px);margin:.45em 0}article{display:grid;grid-template-columns:1.35fr 1fr;gap:4vw;align-items:center}svg{width:100%;height:auto;background:white;border-radius:8px}section{min-width:0}h2{font-size:23px;line-height:1.45;margin:16px 0 8px}p{margin:4px 0 18px}button{cursor:pointer;background:#146460;border:none;color:white;border-radius:6px;padding:9px 14px;font-size:15px}button:disabled{opacity:.35;cursor:default}input{width:100%;accent-color:#116961;margin:20px 0}small{color:#435f66}#code{font:14px monospace;color:#116961}#legend{font-size:14px;display:flex;gap:14px;flex-wrap:wrap}#count{border-top:1px solid #a7bbb7;margin-top:20px;padding-top:14px}#detail{min-height:5em}footer{font-size:14px;padding-top:20px;color:#52686c}@media(max-width:730px){article{grid-template-columns:1fr;gap:15px}#detail{min-height:0}svg{max-height:52vh}}
</style>
<main><header>A277433 &nbsp; / &nbsp; 26 × 26 &nbsp; / &nbsp; 第十轮</header>
<h1>为什么中央 20 × 20 至少需要 22 条连线？</h1>
<p>假设有 12 颗饱和且无三点共线的棋子。这里计数的方向为水平、竖直和斜率 ±1。</p>
<article><div><svg id="grid" viewBox="0 0 566 566" role="img" aria-label="棋盘候选位置"></svg>
<div id="legend"><span style="color:#086663">● 候选</span><span style="color:#a94e3a">× 已排除</span><span>· 范围外</span><span style="color:#97500f">■ 本步检查</span></div></div>
<section><div id="code"></div><h2 id="title"></h2><p id="detail"></p><div id="count"></div>
<input aria-label="证明步数" type="range" min="0" max="35" value="0" id="range">
<div><button id="prev">上一步</button> <button id="next">下一步</button> <button id="end">看结论</button></div>
</section></article><footer>动手拖动滑块，查看每步的附加条件。最后一步整体排除该分支，单个候选点无需逐一排除。完整证书可用 python verify.py 复核。</footer></main>
<script>
const steps=STEPS;
const el=id=>document.getElementById(id);
function show(k){
 k=Math.max(0,Math.min(35,k));const s=steps[k];el('range').value=k;
 el('code').textContent='STEP '+String(k).padStart(2,'0')+' / 35   ·   '+s.name;
 el('title').textContent=s.title;el('detail').textContent=s.desc;
 el('count').textContent='逐点排除 '+s.out.length+' 个   ·   余下 '+(400-s.out.length)+' 个位置';
 el('prev').disabled=k===0;el('next').disabled=k===35;el('end').disabled=k===35;
 const out=new Set(s.out),mark=new Set(s.mark);
 let svg='<rect x="84" y="84" width="400" height="400" fill="#eaf5ef"/>';
 for(let i=0;i<=25;i+=5)svg+='<g fill="#52686c" font-size="12" text-anchor="middle"><text y="558" x="'+(34+20*i)+'">'+i+'</text><text x="13" y="'+(538-20*i)+'">'+i+'</text></g>';
 for(let i=0;i<676;i++){
 const x=Math.floor(i/26),y=i%26,cx=34+20*x,cy=534-20*y,inside=Math.min(x,y,25-x,25-y)>=3;
 svg+='<g transform="translate('+cx+','+cy+')"><title>('+x+', '+y+')</title>';
 if(mark.has(i))svg+='<rect x="-10" y="-10" width="20" height="20" fill="#ffdb9a"/>';
 svg+=out.has(i)?'<path d="M-4 -4 L4 4 M4 -4 L-4 4" stroke="#b84a32" stroke-width="2.3"/>':inside?'<circle r="3.8" fill="#12776e"/>':'<circle r="2" fill="#afbbbb"/>';
 svg+='</g>'}
 el('grid').innerHTML=svg;
}
el('range').oninput=e=>show(+e.target.value);
el('prev').onclick=()=>show(+el('range').value-1);
el('next').onclick=()=>show(+el('range').value+1);
el('end').onclick=()=>show(35);
show(0);
</script></html>"""
(base/'board.html').write_text(html.replace('STEPS',json.dumps(steps,ensure_ascii=False)),encoding='utf-8')

