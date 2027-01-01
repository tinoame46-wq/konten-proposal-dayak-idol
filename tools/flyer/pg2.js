const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:1600}});
await p.goto('file:///home/user/planner-dayak-idol/flyer/promo-gelombang2.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);
const ids=await p.$$eval('.f',e=>e.map(x=>x.id));const fs=require('fs');fs.mkdirSync('/home/user/planner-dayak-idol/flyer/promo-gelombang2',{recursive:true});
for(const id of ids){const el=await p.$('#'+id);
 const ov=await el.evaluate(f=>{const bd=f.querySelector('.bd');return bd?bd.scrollHeight-bd.clientHeight:0});if(ov>0)console.log('OVERFLOW',id,ov);
 await el.screenshot({path:'/home/user/planner-dayak-idol/flyer/promo-gelombang2/'+id.slice(1)+'.png'});}
console.log(ids.length);await b.close();})();
