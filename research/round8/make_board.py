"""Build an offline board viewer from verified coordinates."""
from pathlib import Path
import json
cases=json.loads(Path('examples.json').read_text())
html="""<!doctype html><html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>26 × 26 · 试摆与封盘</title>
<style>
body{margin:0 auto;padding:3vw;max-width:1060px;background:#f7f6ef;color:#182e32;font:16px/1.65 system-ui}
main{display:grid;grid-template-columns:1.7fr 1fr;gap:3vw}
h1{font-size:clamp(23px,3vw,36px);margin:0}small{color:#586563}
canvas{width:100%;background:white;cursor:crosshair;border-radius:12px}
select,button{font:inherit;max-width:96%;background:white;border:1px solid #b9c4c4;padding:.25em .6em;border-radius:6px;margin:.2em}
section{margin:1.3em 0}b{color:#176861}strong{color:#be4516}#msg{border-top:1px solid #bbc6bd;padding-top:1em}details{font-size:14px}
@media(max-width:760px){main{display:block}}
</style>
<small>A277433　/　26 × 26　/　Lin Chen</small>
<h1>同样剩六个位置，最后要放多少颗？</h1>
<div style="margin-top:1em"><button id="trap">六个可放位置</button><button id="win">十个可放位置</button><button id="undo">悔棋</button><button id="reset">重新开始</button></div><section><button id="prev">上一局</button><select id="sel"></select><button id="next">下一局</button></section>
<main><canvas id="board" width="1120" height="1120"></canvas><aside>
<p id="hint"></p><div id="summary"></div><p><b>● 初始棋子</b>　<span style="color:#724ab2">● 新加棋子</span><b></b>　<strong>○ 可放位置</strong></p>
<p>点击橙圈放一颗。点击其他空位，查看是哪对棋子挡住了它。坐标从左下角 (0,0) 开始。每个橙圈都能单独放一颗。</p>
<p id="msg"></p><details><summary>全部棋子坐标</summary><p id="coords"></p></details>
<p><small>前三局展示三种空位结构，后三局给出可补成 23 颗的路线。初始位置固定，只能加子。坐标原点在左下角。</small></p></aside></main>
<script>
const data=DATA, $=id=>document.getElementById(id),sel=$('sel'),board=$('board'),ctx=board.getContext('2d');
const names=['A · 四点共线','B · 向上平移一格','C · 六点都能加入','D · 三步封满','E · 两步封满','F · 一步封满'];data.forEach((c,i)=>sel.add(new Option(names[i]+'　'+c.points.length+' 颗 · '+c.holes.length+' 个可放位置',i)));
const x=a=>60+40*a,y=b=>1060-40*b,fmt=p=>'('+p.join(', ')+')',same=(a,b)=>String(a)===String(b);

let played=[], P=[], H=[];
function draw(r){
const n=sel.selectedIndex,c=data[n]; P=c.points.concat(played);
H=c.holes.filter(q=>!P.some(p=>same(p,q))&&!P.some((a,i)=>P.slice(0,i).some(b=>(b[0]-a[0])*(q[1]-a[1])===(b[1]-a[1])*(q[0]-a[0]))));
$('undo').disabled=!played.length;
const core=c.points.map(String);
const route=c.finish?.filter(q=>!played.some(r=>same(q,r)));
$('hint').textContent='当前 '+P.length+' 颗 · '+H.length+' 个可放位置。'+(H.length?(n<3?['试着在虚线上加两颗。','两条虚线上各能加几颗？','试试看，放一颗会挡住其他位置吗？'][n]:played.every(q=>c.finish.some(p=>same(q,p)))?'一种可行的补法是 '+route.map(fmt).join('、')+'。':'已偏离提示路线，可继续试摆或悔棋。'):'已封满，试试下一局。');
$('coords').textContent=P.map(fmt).join('  ');
$('summary').textContent=H.length?'可放位置　'+H.map(fmt).join('  '):'已饱和。任意空位再加一颗都会出现三点共线。';
ctx.clearRect(0,0,1120,1120);ctx.font='19px sans-serif';ctx.fillStyle='#485959';ctx.textAlign='center';
for(let i=0;i<26;i++){ctx.strokeStyle='#d4dedb';ctx.lineWidth=1.5;ctx.beginPath();ctx.moveTo(x(i),60);ctx.lineTo(x(i),1060);ctx.moveTo(60,y(i));ctx.lineTo(1060,y(i));ctx.stroke();ctx.fillText(i,x(i),1097);ctx.fillText(i,26,y(i)+6)}
for(const k of n===0?[28]:n===1?[21,29]:[]){
 const a=Math.max(0,k-25),b=Math.min(25,k);ctx.save();ctx.lineWidth=3;ctx.setLineDash([10,7]);ctx.strokeStyle='#db8c42';ctx.beginPath();ctx.moveTo(x(a),y(b));ctx.lineTo(x(b),y(a));ctx.stroke();ctx.restore()}
let hits=[],marked=[];
if(r && !P.some(p=>same(p,r)))for(let i=0;i<P.length;i++)for(let j=0;j<i;j++){
let a=P[i],b=P[j],u=b[0]-a[0],v=b[1]-a[1];
if(u*(r[1]-a[1])===v*(r[0]-a[0])){
hits.push(fmt(a)+' 和 '+fmt(b));marked.push(a,b);
ctx.strokeStyle='#4e68ba';ctx.lineWidth=4;ctx.beginPath();
for(let k of [a,b,r].sort((f,g)=>f[0]-g[0]||f[1]-g[1]))ctx.lineTo(x(k[0]),y(k[1]));ctx.stroke()}}
for(let p of [...P,...H]){ctx.beginPath();ctx.arc(x(p[0]),y(p[1]),13,0,7);ctx.fillStyle=marked.includes(p)?'#4e68ba':core.includes(String(p))?'#176861':'#724ab2';ctx.strokeStyle='#dd591f';ctx.lineWidth=5;if(P.includes(p))ctx.fill();else ctx.stroke()}
if(r){ctx.strokeStyle='#132332';ctx.lineWidth=3;ctx.strokeRect(x(r[0])-18,y(r[1])-18,36,36)}
$('msg').textContent=r?fmt(r)+'　'+(P.some(p=>same(p,r))?'已有棋子':hits.length?'有 '+hits.length+' 对棋子阻挡。'+hits.join('。'):'可以放置。'):'点击图中的任意格点开始检查。'}
function start(n){sel.selectedIndex=n;played=[];draw()}
sel.onchange=()=>start(sel.selectedIndex);
$('trap').onclick=()=>start(0);$('win').onclick=()=>start(3);$('undo').onclick=()=>{played.pop();draw()};$('reset').onclick=sel.onchange;
for(let [k,d] of [['prev',-1],['next',1]])$(k).onclick=()=>{start((sel.selectedIndex+d+data.length)%data.length)};
board.onclick=e=>{let b=board.getBoundingClientRect(),r=[Math.round(((e.clientX-b.left)*1120/b.width-60)/40),Math.round((1060-(e.clientY-b.top)*1120/b.height)/40)];if(r.every(n=>n>=0&&n<26)){if(H.some(p=>same(p,r)))played.push(r);draw(r)}};start(0);
</script></html>"""
Path('board.html').write_text(html.replace('DATA',json.dumps(cases)),encoding='utf-8')
print(len(cases),'boards')




