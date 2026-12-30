const fs = require('node:fs'), vm=require('node:vm'),assert=require('node:assert/strict')
const js=fs.readFileSync('board.html','utf8').split('<script>')[1].split('</script>')[0]
const nodes={},document={getElementById:id=>nodes[id]??={}}
class DOMPoint {constructor(x,y){this.x=x;this.y=y} matrixTransform(){return this}}
vm.runInNewContext(js,{document,DOMPoint})
nodes.board.getScreenCTM=()=>({inverse:()=>null})
assert.ok(nodes.head.textContent.includes('(2, 12)'))
for(let i=0;i<91;i++){
 nodes.pick.onchange({target:{value:String(i)}})
 assert.equal((nodes.board.innerHTML.match(/<circle/g)||[]).length,676)
 assert.equal(nodes.prev.disabled,i===0)
 assert.equal(nodes.next.disabled,i===90)
 if(i!==90){nodes.next.onclick();assert.equal(nodes.pick.value,i+1);nodes.prev.onclick();assert.equal(nodes.pick.value,i)}
}
for(let x=0;x<26;x++)for(let y=0;y<26;y++){
 nodes.board.onclick({clientX:30+20*x,clientY:530-20*y})
 const a=Math.min(x,25-x),b=Math.min(y,25-y)
 assert.equal(nodes.head.textContent,'固定 H = ('+Math.min(a,b)+', '+Math.max(a,b)+')')
}
console.log('PASS: all 91 cases and 676 grid selections.')

