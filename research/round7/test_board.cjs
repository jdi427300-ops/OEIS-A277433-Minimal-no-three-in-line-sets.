const assert=require('node:assert/strict');
const html=require('node:fs').readFileSync('board.html','utf8');
const mock={},document={getElementById:id=>mock[id]??={
    add(){},getContext:()=>new Proxy({},{get:()=>()=>{}}),getBoundingClientRect:()=>({left:0,top:0,width:1120,height:1120})
}};
function Option(){}
eval(html.split('<script>')[1].split('</script>')[0]+ `
function click(a,b){board.onclick({clientX:x(a),clientY:y(b)})}
for(let i=0;i<8;i++){
 start(i);assert.deepEqual(H,data[i].holes);assert.ok(!$('hint').textContent.includes('undefined'));
}
$('trap').onclick();
const outcomes=new Set();
for(const p of H){
 click(...p);assert.equal(H.length,3);
 for(const q of H){
  click(...q);assert.equal(H.length,0);assert.equal(P.length,22);
  outcomes.add($('hint').textContent);
  $('undo').onclick();assert.equal(H.length,3);
 }
 $('undo').onclick();assert.equal(H.length,4);
}
assert.equal(outcomes.size,6);
$('win').onclick();assert.equal(H.length,0);$('next').onclick();assert.equal(H.length,4);
click(2,19);$('reset').onclick();assert.equal(H.length,4);
console.log('8 boards, 12 paths, 6 endings, undo and reset OK');
`);
