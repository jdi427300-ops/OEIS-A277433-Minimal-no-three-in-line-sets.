const assert=require('node:assert/strict');
const html=require('node:fs').readFileSync('board.html','utf8');
const mock={},document={getElementById:id=>mock[id]??={
    add(){},getContext:()=>new Proxy({},{get:()=>()=>{}}),getBoundingClientRect:()=>({left:0,top:0,width:1120,height:1120})
}};
function Option(){}
eval(html.split('<script>')[1].split('</script>')[0]+ `
function click(a,b){board.onclick({clientX:x(a),clientY:y(b)})}
for(let i=0;i<16;i++){
    start(i);
    assert.deepEqual(H,data[i].holes);
    for(let p of H){ click(...p); $('undo').onclick();assert.deepEqual(H,data[i].holes) }
}
$('trap').onclick();
function testTrap(){
    if(!H.length){assert.equal(P.length,24);return 1}
    let total=0;
    for(let p of H){click(...p); total+=testTrap(); $('undo').onclick()}
    return total;
}
assert.equal(testTrap(),96);
$('win').onclick();click(18,17);assert.equal(H.length,4);
click(17,18);assert.equal(P.length,22);assert.equal(H.length,0);
$('reset').onclick();assert.equal(H.length,10);
console.log('16 cases, 96 trial A paths, trial B, undo and reset passed');
`);
