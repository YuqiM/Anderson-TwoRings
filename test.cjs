const assert=require('node:assert/strict');
const html=require('node:fs').readFileSync('Lab.html','utf8');
const [core,display]=Array.from(html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g),m=>m[1]);
new Function('assert',core+'\n'+String.raw`
for(let m=1;m<=100;m++)for(const n of [4*m,4*m+2])for(const mode of ['track','wide','fixed'])for(const c of [1,2.5,4,12]){
 const h=width(n,c,mode);
 assert.ok(Math.abs(finite(n,h)-exact(n,h))<1e-10);
}
for(const [n,v] of [[40000,.65651764],[40002,.38079708]])assert.ok(Math.abs(exact(n,4/n)-v)<1e-7);
`)(assert);
const ctx=new Proxy({},{get(){return ()=>{};}});
const nodes={n:{value:'3'},e:{value:'6'},mode:{value:'track'},order:{},power:{},metrics:{},answer:{},table:{}};
new Function('document',core+'\n'+display)({getElementById:id=>nodes[id],querySelector:()=>({getContext:()=>ctx}),querySelectorAll:()=>[]});
assert.ok(nodes.answer.textContent.length>0);
console.log('Calculation tests and first render passed.');
