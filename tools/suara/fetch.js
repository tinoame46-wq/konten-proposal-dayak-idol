const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:900}});
await p.goto('https://dayakidol.com/',{waitUntil:'networkidle',timeout:60000});await p.waitForTimeout(4000);
let t='';for(const f of p.frames()){try{t+=await f.evaluate(()=>document.body.innerText)}catch(e){}}
require('fs').writeFileSync('vote.txt',t);
const imgs=[];for(const f of p.frames()){try{imgs.push(...await f.evaluate(()=>[...document.querySelectorAll('img')].map(i=>(i.alt||'')+' | '+i.src)))}catch(e){}}
require('fs').writeFileSync('imgs.txt',imgs.join('\n'));await b.close()})();
