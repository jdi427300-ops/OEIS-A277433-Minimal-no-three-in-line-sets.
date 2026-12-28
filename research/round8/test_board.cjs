const assert=require('node:assert/strict');
const html=require('node:fs').readFileSync('board.html','utf8');
const mock={},document={getElementById:id=>mock[id]??={
    add(){},getContext:()=>new Proxy({},{get:()=>()=>{}}),getBoundingClientRect:()=>({left:0,top:0,width:1120,height:1120})
}};
function Option(){}
eval(html.split('<script>')[1].split('</script>')[0]+ `
function click(a,b){board.onclick({clientX:x(a),clientY:y(b)})}
function explore(k){
 if(!H.length){assert.equal(P.length,k);return 1}
 let n=0;
 for(let p of H){click(...p);n+=explore(k);$('undo').onclick()}
 return n
}
for(let i=0;i<3;i++){
 start(i);assert.equal(explore([24,24,26][i]),[144,216,720][i]);
}
for(let i=3;i<6;i++){
 start(i);for(let p of data[i].finish)click(...p);
 assert.equal(H.length,0);assert.equal(P.length,23);
}
console.log('1080 legal paths and all three 23-point routes verified')
`);
