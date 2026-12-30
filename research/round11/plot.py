"""Build the offline case viewer from the verified data."""
import json,csv
from pathlib import Path
base=Path(__file__).parent
with (base/'checks.csv').open() as f:
    cases=[[int(v) for v in row] for row in list(csv.reader(f))[1:]]
assert len(cases)==88
html="""<!doctype html>
<html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>12 颗棋子的边界限制 · A277433</title>
<style>
*{box-sizing:border-box}body{background:#f7f5ef;color:#163845;font:16px/1.7 system-ui,sans-serif;margin:0 auto;padding:3vw;max-width:1150px}header{font-size:13px;border-top:3px solid #116760;color:#12645b;letter-spacing:2px;padding-top:12px}h1{font-size:clamp(23px,3.6vw,37px);line-height:1.4;margin:.5em 0}h2{font-size:21px;margin:16px 0 5px}p{margin:4px 0 14px}main{display:grid;grid-template-columns:1.2fr 1fr;gap:3vw;align-items:center}svg{width:100%;background:white;border-radius:8px;cursor:crosshair}section{padding:8px}select,button{padding:8px;border:1px solid #759890;background:white;border-radius:5px;font-size:15px;color:#123d41}button{background:#126660;color:white;cursor:pointer}button:disabled{opacity:.5}small{font-size:14px;color:#45636a}b{color:#ac3d22}dl{display:grid;grid-template-columns:1fr auto;border-top:1px solid #a7bcb9;border-bottom:1px solid #a7bcb9;padding:12px 0}dd{font-variant-numeric:tabular-nums;margin:0;text-align:right}footer{font-size:14px;margin-top:20px;color:#45636a}@media(max-width:730px){main{grid-template-columns:1fr}svg{max-height:55vh}}
</style>
<header>A277433   /   26 × 26   /   第十一轮</header>
<h1>如果 12 颗可以封满，至少两颗在最外两圈</h1>
<p>点击任一格点，查看它作为最靠近边界的一颗棋子时，怎样排除最外两圈至多一颗的假设。</p>
<main><div><svg id="board" viewBox="0 0 560 560" role="img" aria-label="26 阶点阵与固定点的对称位置"></svg>
<small>浅黄为最外两圈，青色为其余 11 颗的允许区域。<b>红色实点</b>为标准位置，红圈与它对称等价。所有格点都须覆盖。</small></div>
<section><button id="prev">上一个</button> <select id="pick" aria-label="标准位置"></select> <button id="next">下一个</button>
<h2 id="head"></h2><p id="desc"></p><dl id="stats"></dl><small id="note"></small>
<p><button id="tight">查看差额最小的一例</button></p></section></main>
<footer>固定一点 H 后，其余 11 颗必须位于经过 H 的 11 条不同直线上。每个标准位置都使用独立的整数权重。差额是该证书内的严格不等式余量，不表示布局存在的概率。运行 verify.py 和 audit.py 可复算。</footer>
<script>
const cases=ROWS, el=id=>document.getElementById(id);
const fmt=n=>n.toLocaleString('en-US');
const options=cases.concat([[11,11],[11,12],[12,12]]);
function pair(x,y){return [Math.min(x,25-x),Math.min(y,25-y)].sort((a,b)=>a-b)}
el('pick').innerHTML=options.map(([a,b],i)=>'<option value="'+i+'">'+(i<88?i+1+' / 88':'行数界')+' · ('+a+', '+b+')</option>').join('');
function show(i){
 const [a,b,c,t,g,m]=options[i];el('pick').value=i;el('prev').disabled=i===0;el('next').disabled=i===90;
 const u=Math.max(2,a),w=26-2*u;
 let s='<rect x="20" y="20" width="520" height="520" fill="#ffedb9"/><rect x="60" y="60" width="440" height="440" fill="#f1f2ef"/><rect x="'+(20+20*u)+'" y="'+(20+20*u)+'" width="'+20*w+'" height="'+20*w+'" fill="#d6efea"/>';
 for(let k=0;k<=25;k+=5)s+='<g text-anchor="middle" fill="#234755" font-size="12"><text x="'+(30+k*20)+'" y="554">'+k+'</text><text x="10" y="'+(534-k*20)+'">'+k+'</text></g>';
 for(let x=0;x<26;x++)for(let y=0;y<26;y++){
  const [h,j]=pair(x,y),sym=h===a&&j===b,main=x===a&&y===b;
  s+='<circle cx="'+(30+20*x)+'" cy="'+(530-20*y)+'" r="'+(sym?6:2.1)+'" stroke="'+(sym?'#b54221':'none')+'" stroke-width="2" fill="'+(main?'#b54221':sym?'white':h>=u?'#28726c':'#a19b87')+'"><title>('+x+', '+y+')</title></circle>'
 }
 el('board').innerHTML=s;
 el('head').textContent='固定 H = ('+a+', '+b+')';
 el('desc').textContent=a<2?'假设只有 H 在最外两圈，其余 11 颗都必须在中央 22 × 22 内。':'最小边距为 '+a+'，因此所有棋子都在中央 '+w+' × '+w+' 内。';
 el('stats').innerHTML=(i<88?[['全盘总权重 T',t],['覆盖上限 U',c],['每对允许的缺口',g],['差额 T − U',m]]:[['可用行数',w],['最多可放',2*w]]).map(([k,v])=>'<dt>'+k+'</dt><dd>'+fmt(v)+'</dd>').join('');
 el('note').textContent=i<88?'饱和要求 T ≤ U。上表差额为正，这个假设下无法饱和。':'每行至多放两颗，连 12 颗都放不下，无需权重证书。';
}
el('board').onclick=e=>{let p=new DOMPoint(e.clientX,e.clientY).matrixTransform(el('board').getScreenCTM().inverse());let [a,b]=pair(Math.floor((p.x-20)/20),25-Math.floor((p.y-20)/20));if(a>=0)show(options.findIndex(([x,y])=>x===a&&y===b))};
el('pick').onchange=e=>show(+e.target.value);
el('next').onclick=()=>show(+el('pick').value+1);el('prev').onclick=()=>show(+el('pick').value-1);
el('tight').onclick=()=>show(cases.findIndex(x=>x[5]===Math.min(...cases.map(t=>t[5]))));el('tight').onclick();
</script></html>"""
(base/'board.html').write_text(html.replace('ROWS',json.dumps(cases)),encoding='utf8')

