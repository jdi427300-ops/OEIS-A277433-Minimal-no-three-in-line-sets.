"""Build an offline board viewer from verified coordinates."""
from pathlib import Path
import json
cases=json.loads(Path('duo.json').read_text())+json.loads(Path('classes.json').read_text())
cases=sorted({str(c['points']):c for c in reversed(cases)}.values(),key=lambda c:(len(c['holes']),-len(c['points']),c['points']))
html="""<!doctype html><html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>26 × 26 · 可放位置</title>
<style>
body{margin:0 auto;padding:3vw;max-width:1060px;background:#f7f6ef;color:#182e32;font:16px/1.65 system-ui}
main{display:grid;grid-template-columns:1.7fr 1fr;gap:3vw}
h1{font-size:clamp(23px,3vw,36px);margin:0}small{color:#586563}
canvas{width:100%;background:white;cursor:crosshair;border-radius:12px}
select,button{font:inherit;background:white;border:1px solid #b9c4c4;padding:.25em .6em;border-radius:6px;margin:.2em}
section{margin:1.3em 0}b{color:#176861}strong{color:#be4516}#msg{border-top:1px solid #bbc6bd;padding-top:1em}details{font-size:14px}
@media(max-width:760px){main{display:block}}
</style>
<small>A277433　/　26 × 26　/　Lin Chen</small>
<h1>还有哪些位置能放下一颗？</h1>
<section><button id="prev">上一局</button><select id="sel"></select><button id="next">下一局</button></section>
<main><canvas id="board" width="1120" height="1120"></canvas><aside>
<div id="summary"></div><p><b>● 已放棋子</b>　<strong>○ 可放位置</strong></p>
<p>点击格点，查看它和哪些棋子共线。坐标从左下角 (0,0) 开始。每个橙圈都能单独放一颗。</p>
<p id="msg"></p><details><summary>全部棋子坐标</summary><p id="coords"></p></details>
<p><small>仅展示本轮对称条件下的部分布局。22 点例子给出上界，未证明全局最优。</small></p></aside></main>
<script>
const data=DATA, $=id=>document.getElementById(id),sel=$('sel'),board=$('board'),ctx=board.getContext('2d');
data.forEach((c,i)=>sel.add(new Option((i+1)+' / '+data.length+'　'+c.points.length+' 颗 · '+c.holes.length+' 个可放位置',i)));
const x=a=>60+40*a,y=b=>1060-40*b,fmt=p=>'('+p.join(', ')+')',same=(a,b)=>String(a)===String(b);
function draw(r){
const c=data[sel.selectedIndex], P=c.points,H=c.holes;
$('coords').textContent=P.map(fmt).join('  ');
$('summary').textContent=H.length?'可放位置　'+H.map(fmt).join('  '):'已饱和。任意空位再加一颗都会出现三点共线。';
ctx.clearRect(0,0,1120,1120);ctx.font='19px sans-serif';ctx.fillStyle='#485959';ctx.textAlign='center';
for(let i=0;i<26;i++){ctx.strokeStyle='#d4dedb';ctx.lineWidth=1.5;ctx.beginPath();ctx.moveTo(x(i),60);ctx.lineTo(x(i),1060);ctx.moveTo(60,y(i));ctx.lineTo(1060,y(i));ctx.stroke();ctx.fillText(i,x(i),1097);ctx.fillText(i,26,y(i)+6)}
let hits=[],marked=[];
if(r && !P.some(p=>same(p,r)))for(let i=0;i<P.length;i++)for(let j=0;j<i;j++){
let a=P[i],b=P[j],u=b[0]-a[0],v=b[1]-a[1];
if(u*(r[1]-a[1])===v*(r[0]-a[0])){
hits.push(fmt(a)+' 和 '+fmt(b));marked.push(a,b);
ctx.strokeStyle='#4e68ba';ctx.lineWidth=4;ctx.beginPath();
for(let k of [a,b,r].sort((f,g)=>f[0]-g[0]||f[1]-g[1]))ctx.lineTo(x(k[0]),y(k[1]));ctx.stroke()}}
for(let p of [...P,...H]){ctx.beginPath();ctx.arc(x(p[0]),y(p[1]),13,0,7);ctx.fillStyle=marked.includes(p)?'#4e68ba':'#176861';ctx.strokeStyle='#dd591f';ctx.lineWidth=5;if(P.includes(p))ctx.fill();else ctx.stroke()}
if(r){ctx.strokeStyle='#132332';ctx.lineWidth=3;ctx.strokeRect(x(r[0])-18,y(r[1])-18,36,36)}
$('msg').textContent=r?fmt(r)+'　'+(P.some(p=>same(p,r))?'已有棋子':hits.length?'有 '+hits.length+' 对棋子阻挡。'+hits.join('。'):'可以放置。'):'点击图中的任意格点开始检查。'}
sel.onchange=()=>draw();
for(let [k,d] of [['prev',-1],['next',1]])$(k).onclick=()=>{sel.selectedIndex=(sel.selectedIndex+d+data.length)%data.length;draw()};
board.onclick=e=>{let b=board.getBoundingClientRect(),r=[Math.round(((e.clientX-b.left)*1120/b.width-60)/40),Math.round((1060-(e.clientY-b.top)*1120/b.height)/40)];if(r.every(n=>n>=0&&n<26))draw(r)};draw();
</script></html>"""
Path('board.html').write_text(html.replace('DATA',json.dumps(cases)),encoding='utf-8')
print(len(cases),'boards')
