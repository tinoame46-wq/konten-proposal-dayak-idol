const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:1600},deviceScaleFactor:1});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file:///home/user/planner-dayak-idol/flyer/sumber.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);
const ids=await p.$$eval('.f',a=>a.map(e=>e.id));
const over=await p.$$eval('.f',a=>a.map(f=>{const bd=f.querySelector('.bd');const ft=f.querySelector('.ft');return [f.id, bd?bd.scrollHeight-bd.clientHeight:0, ft.getBoundingClientRect().bottom-f.getBoundingClientRect().bottom]}).filter(x=>x[1]>0||x[2]>-60));
console.log('overflow',JSON.stringify(over));
for(const id of ids){await (await p.$('#'+id)).screenshot({path:'/home/user/planner-dayak-idol/flyer/'+id.slice(1)+'.png'});}
console.log(ids.length);await b.close();})();
