const {chromium}=require('playwright');const {spawn}=require('child_process');
const [,,src,out,fps,dur,only]=process.argv;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+src);await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);
await p.evaluate(()=>document.getAnimations().forEach(a=>a.pause()));
const N=Math.round(fps*dur);const el=await p.$('#v');
if(only){for(const t of only.split(',')){await p.evaluate(t=>document.getAnimations().forEach(a=>a.currentTime=t*1000),+t);await el.screenshot({path:out+'-'+t+'.jpg',type:'jpeg',quality:80});}await b.close();return;}
const ff=spawn('ffmpeg',['-y','-f','image2pipe','-framerate',fps,'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','medium','-movflags','+faststart',out],{stdio:['pipe','ignore','inherit']});
for(let i=0;i<N;i++){const t=i/fps*1000;await p.evaluate(t=>document.getAnimations().forEach(a=>a.currentTime=t),t);
const buf=await el.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();})();
