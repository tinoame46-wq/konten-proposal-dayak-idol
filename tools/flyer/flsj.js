const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1440},deviceScaleFactor:1});
await p.goto('file:///home/user/planner-dayak-idol/flyer/selamat-junior.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);
const f=await p.$('#flyer');await f.screenshot({path:'/home/user/planner-dayak-idol/flyer/32-selamat-bergabung-junior.png'});
const fonts=await p.evaluate(()=>[...document.fonts].filter(f=>f.status=='loaded').map(f=>f.family));console.log(fonts.join(','));await b.close();})();
