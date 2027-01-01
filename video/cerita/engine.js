// Mesin animasi cerita Dayak Idol (1080x1920). Data cerita ada di window.STORY.
(function(){
const S=window.STORY, T=S.T;
const V=document.getElementById('v');
const $=s=>document.querySelector(s);
const ESC=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
function anim(el,kf,s,d,e='cubic-bezier(.2,.8,.2,1)',f='both',it=1){
  (typeof el==='string'?document.querySelectorAll(el):[el]).forEach(x=>x&&x.animate(kf,{delay:s*1000,duration:d*1000,fill:f,easing:e,iterations:it}))}
function win(el,s,e,fi=.18,fo=.18){const k=[{opacity:0,offset:0}];if(s>0)k.push({opacity:0,offset:Math.max(0,s/T)});
  k.push({opacity:1,offset:Math.min((s+fi)/T,1)});if(e<T){k.push({opacity:1,offset:Math.max((e-fo)/T,(s+fi)/T)});k.push({opacity:0,offset:e/T});k.push({opacity:0,offset:1});}else k.push({opacity:1,offset:1});
  (typeof el==='string'?document.querySelectorAll(el):[el]).forEach(x=>x.animate(k,{duration:T*1000,fill:'both'}))}
let sd=S.seed||11;const rnd=()=>(sd=(sd*9301+49297)%233280)/233280;
const mk=(tag,cls,html,parent)=>{const d=document.createElement(tag);if(cls)d.className=cls;if(html!=null)d.innerHTML=html;(parent||V).appendChild(d);return d};

/* ---------------- tokoh ---------------- */
let UID=0;
function charSVG(sp){
  const u='c'+(UID++);
  const skin=sp.skin||'#e3a878',hair=sp.hairColor||'#1d130b',shirt=sp.shirt||'#c0263f',pants=sp.pants||'#22304f',acc=sp.motif||'#ffd65a';
  let hb='',hf='';
  switch(sp.hair){
    case 'long':hb=`<path d="M74 140Q66 52 150 50Q234 52 226 140L236 318Q150 346 64 318Z" fill="${hair}"/>`;hf=`<path d="M80 140Q88 64 150 62Q212 64 220 140Q196 96 150 100Q108 96 80 140Z" fill="${hair}"/>`;break;
    case 'short':hf=`<path d="M77 146Q70 56 150 54Q230 56 223 146Q208 96 150 99Q92 96 77 146Z" fill="${hair}"/>`;break;
    case 'spiky':hf=`<path d="M78 140L84 84L102 98L110 60L132 86L150 50L168 86L190 60L198 98L216 84L222 140Q192 100 150 102Q108 100 78 140Z" fill="${hair}"/>`;break;
    case 'bun':hb=`<circle cx="150" cy="56" r="36" fill="${hair}"/>`;hf=`<path d="M78 146Q76 62 150 60Q224 62 222 146Q202 98 150 100Q98 98 78 146Z" fill="${hair}"/>`;break;
    case 'pony':hb=`<path d="M206 96Q282 130 252 270Q236 196 200 150Z" fill="${hair}"/>`;hf=`<path d="M78 144Q74 58 150 56Q226 58 222 144Q200 92 140 102Q100 108 78 144Z" fill="${hair}"/>`;break;
    case 'kid':hf=`<path d="M76 150Q70 58 150 56Q230 58 224 150Q214 108 186 104L176 92L160 106L140 90L124 106Q92 108 76 150Z" fill="${hair}"/>`;break;
    case 'grey':hb=`<circle cx="150" cy="60" r="34" fill="${hair}"/>`;hf=`<path d="M80 146Q78 64 150 62Q222 64 220 146Q206 104 150 106Q94 104 80 146Z" fill="${hair}"/>`;break;
    case 'cap':hf=`<path d="M74 128Q76 54 150 52Q224 54 226 128Z" fill="${hair}"/><path d="M200 118Q250 120 262 134L196 136Z" fill="${hair}"/>`;break;
  }
  const glasses=sp.glasses?`<g fill="none" stroke="#3a2a1a" stroke-width="5"><circle cx="124" cy="146" r="20"/><circle cx="176" cy="146" r="20"/><path d="M144 146h12"/></g>`:'';
  const motif=`<path d="M92 300l16-14 16 14 16-14 16 14 16-14 16 14 16-14 16 14 16-14 16 14" fill="none" stroke="${acc}" stroke-width="7" stroke-linejoin="round"/><path d="M92 326h116" stroke="${acc}" stroke-width="4"/>`;
  const shawl=sp.shawl?`<path d="M84 236Q150 300 216 236L224 300Q150 350 76 300Z" fill="${sp.shawl}"/>`:'';
  let hand='';
  if(sp.acc==='mic')hand=`<g class="mic"><rect x="226" y="178" width="16" height="70" rx="7" fill="#2a2a2a" transform="rotate(-18 234 214)"/><circle cx="222" cy="178" r="17" fill="#cfcfcf" stroke="#8a8a8a" stroke-width="3"/></g>`;
  if(sp.acc==='guitar')hand=`<g transform="rotate(-28 150 360)"><rect x="140" y="200" width="18" height="150" fill="#5a3416"/><ellipse cx="150" cy="390" rx="62" ry="54" fill="#c8742a" stroke="#6b3a12" stroke-width="5"/><circle cx="150" cy="386" r="16" fill="#3a1f0a"/></g>`;
  if(sp.acc==='phone')hand=`<rect x="214" y="236" width="40" height="70" rx="8" fill="#1a1a1a" stroke="#888" stroke-width="3"/>`;
  if(sp.acc==='sticks')hand=`<g stroke="#e8c48a" stroke-width="8" stroke-linecap="round"><path d="M44 330L16 268"/><path d="M256 330L284 268"/></g>`;
  const armR=sp.acc==='mic'?`<path d="M212 240Q252 250 238 214" stroke="${shirt}" stroke-width="30" fill="none" stroke-linecap="round"/><circle cx="236" cy="212" r="16" fill="${skin}"/>`
    :`<path d="M214 240Q236 300 232 350" stroke="${shirt}" stroke-width="30" fill="none" stroke-linecap="round"/><circle cx="232" cy="356" r="16" fill="${skin}"/>`;
  const armL=`<g class="arml" style="transform-origin:86px 240px"><path d="M86 240Q64 300 68 350" stroke="${shirt}" stroke-width="30" fill="none" stroke-linecap="round"/><circle cx="68" cy="356" r="16" fill="${skin}"/></g>`;
  const legs=sp.skirt?`<path d="M96 420H204L222 560H78Z" fill="${pants}"/><rect x="108" y="556" width="26" height="46" fill="${skin}"/><rect x="166" y="556" width="26" height="46" fill="${skin}"/>`
    :`<rect x="104" y="420" width="40" height="182" rx="14" fill="${pants}"/><rect x="156" y="420" width="40" height="182" rx="14" fill="${pants}"/>`;
  return `<svg viewBox="0 0 300 620" width="100%" height="100%" style="overflow:visible">
  <ellipse cx="150" cy="612" rx="96" ry="12" fill="rgba(0,0,0,.25)"/>
  ${hb}${legs}<ellipse cx="124" cy="604" rx="30" ry="13" fill="#2b1a10"/><ellipse cx="176" cy="604" rx="30" ry="13" fill="#2b1a10"/>
  <rect x="136" y="196" width="28" height="34" fill="${skin}"/>
  <path d="M86 236Q150 210 214 236L210 430H90Z" fill="${shirt}"/>${motif}${shawl}
  ${armL}${armR}
  <circle cx="78" cy="148" r="14" fill="${skin}"/><circle cx="222" cy="148" r="14" fill="${skin}"/>
  <circle cx="150" cy="142" r="74" fill="${skin}"/>
  ${hf}
  <g class="eyes" style="transform-box:fill-box;transform-origin:center"><ellipse cx="124" cy="148" rx="8" ry="11" fill="#1a1010"/><ellipse cx="176" cy="148" rx="8" ry="11" fill="#1a1010"/><circle cx="127" cy="143" r="3" fill="#fff"/><circle cx="179" cy="143" r="3" fill="#fff"/></g>
  <path d="M108 122q16-9 30 0M162 122q16-9 30 0" stroke="${hair}" stroke-width="6" fill="none" stroke-linecap="round"/>
  <ellipse cx="104" cy="172" rx="13" ry="8" fill="#f08a8a" opacity=".45"/><ellipse cx="196" cy="172" rx="13" ry="8" fill="#f08a8a" opacity=".45"/>
  ${glasses}
  <path d="M132 180q18 14 36 0" stroke="#7a2430" stroke-width="5" fill="none" stroke-linecap="round" class="smile"/>
  <ellipse class="mouth" cx="150" cy="186" rx="15" ry="12" fill="#6e1b28" style="transform-box:fill-box;transform-origin:center;opacity:0"/>
  ${hand}</svg>`;
}

/* ---------------- latar ---------------- */
const SKY=(a,b)=>`<rect width="1080" height="1920" fill="url(#g${a.slice(1)}${b.slice(1)})"/><defs><linearGradient id="g${a.slice(1)}${b.slice(1)}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient></defs>`;
const BG={
 kampungMalam:()=>`${SKY('#0b1440','#2a1f4a')}${stars(40,900)}<circle cx="860" cy="260" r="70" fill="#fff3c4"/>
  <path d="M0 980Q260 860 540 960T1080 930V1920H0Z" fill="#14203f"/>
  <g fill="#3b2414"><rect x="60" y="760" width="420" height="300"/><path d="M30 770L270 610L510 770Z"/></g><g fill="#ffcf6b" opacity=".85"><rect x="110" y="830" width="70" height="80"/><rect x="230" y="830" width="70" height="80"/><rect x="350" y="830" width="70" height="80"/></g>
  <rect x="0" y="1060" width="1080" height="860" fill="#4a2e1a"/><rect x="0" y="1060" width="1080" height="18" fill="#6b4426"/>
  <path d="M40 560Q540 700 1040 560" stroke="#333" stroke-width="3" fill="none"/>${bulbs(40,1040,560,700,14)}
  <rect x="560" y="1010" width="460" height="70" fill="#7a4a22"/><rect x="560" y="1000" width="460" height="14" fill="#a8682e"/>
  ${crowd(1640,'#120a18',9)}`,
 kamar:()=>`<rect width="1080" height="1920" fill="#f3d9b1"/><rect y="1240" width="1080" height="680" fill="#b07a4a"/><rect y="1240" width="1080" height="14" fill="#8a5a32"/>
  <rect x="640" y="330" width="320" height="380" rx="10" fill="#9fd4ff" stroke="#fff" stroke-width="18"/><path d="M800 330V710M640 520H960" stroke="#fff" stroke-width="12"/>
  <rect x="110" y="360" width="250" height="340" rx="8" fill="#0a1f5c" stroke="#f5b70a" stroke-width="8"/><text x="235" y="500" text-anchor="middle" font-family="Anton" font-size="62" fill="#ffd65a">DAYAK</text><text x="235" y="570" text-anchor="middle" font-family="Anton" font-size="62" fill="#fff">IDOL</text><text x="235" y="630" text-anchor="middle" font-family="Plus Jakarta Sans" font-weight="800" font-size="26" fill="#cfdaff">SEASON 2</text>
  <rect x="40" y="1050" width="460" height="200" rx="24" fill="#5d7fc4"/><rect x="40" y="1010" width="140" height="80" rx="20" fill="#fff"/>`,
 kamarMalam:()=>`<rect width="1080" height="1920" fill="#1b2550"/><rect y="1240" width="1080" height="680" fill="#2c2440"/>
  <rect x="640" y="330" width="320" height="380" rx="10" fill="#0b1236" stroke="#3a4680" stroke-width="18"/>${stars(12,700,650,960,330)}<circle cx="880" cy="420" r="40" fill="#fff3c4"/>
  <rect x="60" y="1060" width="620" height="210" rx="24" fill="#3f5596"/><rect x="60" y="1020" width="160" height="80" rx="20" fill="#cfd6ef"/><rect x="200" y="1060" width="480" height="120" rx="20" fill="#5a6fb0"/>`,
 rumah:()=>`<rect width="1080" height="1920" fill="#e9c995"/><rect y="1250" width="1080" height="670" fill="#9a6338"/>
  <g opacity=".5" stroke="#b8894f" stroke-width="6" fill="none"><path d="M0 300h1080M0 360h1080"/><path d="M0 330l40-26 40 26 40-26 40 26 40-26 40 26 40-26 40 26 40-26 40 26 40-26 40 26 40-26 40 26 40-26 40 26 40-26 40 26 40-26 40 26 40-26 40 26 40-26 40 26 40-26 40 26 40-26 40 26"/></g>
  <rect x="80" y="440" width="300" height="360" rx="10" fill="#bfe6ff" stroke="#fff" stroke-width="16"/><path d="M230 440V800" stroke="#fff" stroke-width="10"/>
  <rect x="560" y="1020" width="480" height="230" rx="40" fill="#c0263f"/><rect x="560" y="960" width="480" height="120" rx="40" fill="#d84a5f"/>
  <ellipse cx="540" cy="1560" rx="420" ry="90" fill="#c08a3a"/><path d="M180 1560h720" stroke="#7a4e1a" stroke-width="10" stroke-dasharray="30 20"/>`,
 kamarMandi:()=>`<rect width="1080" height="1920" fill="#bfe8ef"/><g stroke="#9ccfd8" stroke-width="4">${Array.from({length:14},(_,i)=>`<path d="M0 ${200+i*90}H1080"/>`).join('')}${Array.from({length:12},(_,i)=>`<path d="M${i*90} 0V1300"/>`).join('')}</g>
  <rect y="1300" width="1080" height="620" fill="#7fb3c2"/><path d="M860 200V420Q860 460 820 460H760" stroke="#9aa" stroke-width="18" fill="none"/><ellipse cx="740" cy="470" rx="60" ry="22" fill="#9aa"/>
  <rect x="80" y="380" width="200" height="260" rx="20" fill="#e9fbff" stroke="#fff" stroke-width="10"/>`,
 garasi:()=>`<rect width="1080" height="1920" fill="#5b5f6b"/><g stroke="#4a4e59" stroke-width="10">${Array.from({length:9},(_,i)=>`<path d="M60 ${230+i*80}H1020"/>`).join('')}</g><rect x="60" y="200" width="960" height="760" fill="none" stroke="#3c3f48" stroke-width="16"/>
  <rect y="1220" width="1080" height="700" fill="#3c3f48"/><rect y="1220" width="1080" height="14" fill="#2a2c33"/>
  <g transform="translate(700 1000)"><ellipse cx="120" cy="190" rx="120" ry="40" fill="#d8d8d8" stroke="#444" stroke-width="6"/><rect x="0" y="190" width="240" height="70" fill="#c0263f"/><ellipse cx="120" cy="260" rx="120" ry="40" fill="#a01d33"/><ellipse cx="-20" cy="120" rx="70" ry="18" fill="#f5c542"/><path d="M-20 120V230" stroke="#888" stroke-width="6"/><ellipse cx="260" cy="110" rx="70" ry="18" fill="#f5c542"/><path d="M260 110V230" stroke="#888" stroke-width="6"/></g>
  <rect x="60" y="1040" width="190" height="220" rx="12" fill="#1d1d1d"/><circle cx="155" cy="1150" r="70" fill="#333" stroke="#555" stroke-width="8"/>
  <rect x="380" y="260" width="320" height="200" rx="10" fill="#0a1f5c" stroke="#f5b70a" stroke-width="6"/><text x="540" y="370" text-anchor="middle" font-family="Anton" font-size="56" fill="#ffd65a">BAND KAMI</text>`,
 panggung:()=>`<rect width="1080" height="1920" fill="#060b26"/>
  <path d="M0 0H300Q240 600 120 1300H0Z" fill="#8a0f24"/><path d="M1080 0H780Q840 600 960 1300H1080Z" fill="#8a0f24"/>
  <rect x="190" y="180" width="700" height="320" rx="20" fill="#0a1f5c" stroke="#f5b70a" stroke-width="8"/><text x="540" y="330" text-anchor="middle" font-family="Anton" font-size="120" fill="#ffd65a">DAYAK IDOL</text><text x="540" y="430" text-anchor="middle" font-family="Anton" font-size="60" fill="#fff" letter-spacing="10">SEASON 2</text>
  <g class="beam" opacity=".22"><path d="M200 0L60 1300H420Z" fill="#fff6c8"/><path d="M880 0L660 1300H1020Z" fill="#fff6c8"/></g>
  <rect y="1300" width="1080" height="620" fill="#1a1030"/><ellipse cx="540" cy="1310" rx="520" ry="60" fill="#2c1b52"/><ellipse cx="540" cy="1300" rx="300" ry="40" fill="#ffe9a0" opacity=".25"/>
  ${crowd(1700,'#05030c',11)}`,
 mimpi:()=>`<rect width="1080" height="1920" fill="#2a0610"/><circle cx="540" cy="700" r="600" fill="#5a0c1e" opacity=".6"/>
  <rect y="1300" width="1080" height="620" fill="#14030a"/>${eyesCrowd()}`,
 rumahPanjang:()=>`${SKY('#7fc8ff','#d8f1ff')}<circle cx="880" cy="250" r="80" fill="#fff3a0"/>
  <path d="M0 900Q300 700 600 860T1080 780V1920H0Z" fill="#5fae5a"/><path d="M0 1000Q360 880 720 980T1080 940V1920H0Z" fill="#3f8f45"/>
  <g fill="#6b4220"><rect x="60" y="760" width="960" height="260"/><path d="M20 770L540 560L1060 770Z" fill="#4a2c14"/></g>
  <g stroke="#ffd65a" stroke-width="6" fill="none"><path d="M60 800l30-20 30 20 30-20 30 20 30-20 30 20 30-20 30 20 30-20 30 20 30-20 30 20 30-20 30 20 30-20 30 20 30-20 30 20 30-20 30 20 30-20 30 20 30-20 30 20 30-20 30 20 30-20 30 20 30-20 30 20 30-20 30 20"/></g>
  <g fill="#3a220e">${Array.from({length:9},(_,i)=>`<rect x="${90+i*110}" y="1010" width="22" height="200"/>`).join('')}</g>
  <rect y="1200" width="1080" height="720" fill="#8a5a2e"/><rect y="1200" width="1080" height="18" fill="#6a4220"/>`,
 ruangKayu:()=>`<rect width="1080" height="1920" fill="#a8703a"/><g stroke="#8c5a2c" stroke-width="6">${Array.from({length:12},(_,i)=>`<path d="M${i*96} 0V1260"/>`).join('')}</g>
  <rect x="380" y="300" width="320" height="300" rx="8" fill="#ffe7a8" stroke="#5a3416" stroke-width="16"/>
  <rect y="1250" width="1080" height="670" fill="#6a4220"/><rect x="90" y="1330" width="900" height="300" rx="30" fill="#d9a441"/><path d="M90 1400h900M90 1480h900M90 1560h900" stroke="#b07a24" stroke-width="10"/>`,
 pagi:()=>`<rect width="1080" height="1920" fill="#ffe6c2"/><rect y="1240" width="1080" height="680" fill="#c48a5a"/>
  <rect x="640" y="330" width="320" height="380" rx="10" fill="#bfe9ff" stroke="#fff" stroke-width="18"/><circle cx="740" cy="420" r="50" fill="#ffe27a"/><path d="M800 330V710M640 520H960" stroke="#fff" stroke-width="12"/>
  <rect x="60" y="1060" width="560" height="200" rx="24" fill="#7fa0e0"/><rect x="60" y="1020" width="160" height="80" rx="20" fill="#fff"/>`,
 lapangan:()=>`${SKY('#ffb36b','#ffe2a8')}<circle cx="540" cy="760" r="160" fill="#fff0b0" opacity=".8"/><path d="M0 980Q300 860 600 960T1080 900V1920H0Z" fill="#4c8a3e"/>
  <g fill="#6b4220"><rect x="80" y="780" width="300" height="220"/><path d="M50 790L230 660L410 790Z" fill="#4a2c14"/></g><g fill="#6b4220"><rect x="720" y="800" width="280" height="200"/><path d="M690 810L860 690L1030 810Z" fill="#4a2c14"/></g>
  <rect y="1220" width="1080" height="700" fill="#7a5a32"/>${crowd(1660,'#2a1a0c',10)}`,
 end:()=>`${SKY('#0a1f5c','#030a24')}`
};
function stars(n,h,x0=0,x1=1080,y0=0){let s='';for(let i=0;i<n;i++)s+=`<circle cx="${x0+rnd()*(x1-x0)}" cy="${y0+rnd()*(h-y0)}" r="${1.5+rnd()*3}" fill="#fff" opacity="${.4+rnd()*.6}"/>`;return s}
function bulbs(x0,x1,y,yc,n){let s='';for(let i=0;i<n;i++){const t=i/(n-1),x=x0+(x1-x0)*t,yy=(1-t)*(1-t)*y+2*(1-t)*t*yc+t*t*y;s+=`<circle class="bulb" cx="${x}" cy="${yy+10}" r="12" fill="${['#ffd65a','#ff6b81','#7ad3ff','#9dff8a'][i%4]}"/>`}return s}
function crowd(y,c,n){let s='';for(let i=0;i<n;i++){const x=i*(1080/(n-1))+(rnd()-.5)*40,r=46+rnd()*14;s+=`<circle cx="${x}" cy="${y-60}" r="${r}" fill="${c}"/><rect x="${x-r*1.2}" y="${y-20}" width="${r*2.4}" height="400" rx="${r}" fill="${c}"/>`}return s}
function eyesCrowd(){let s='';for(let i=0;i<14;i++){const x=60+rnd()*960,y=1380+rnd()*420;s+=`<ellipse cx="${x}" cy="${y}" rx="14" ry="9" fill="#ffe27a"/><ellipse cx="${x+40}" cy="${y}" rx="14" ry="9" fill="#ffe27a"/>`}return s}

/* ---------------- kerangka ---------------- */
const cam=mk('div','L','');cam.id='cam';
// segmen adegan
const segs=[];S.lines.forEach((l,i)=>{const last=segs[segs.length-1];if(last&&last.s===l.s){last.e=l.t1;last.lines.push(i)}else segs.push({s:l.s,b:l.t0,e:l.t1,lines:[i]})});
segs.forEach((g,i)=>{g.start=i===0?0:(segs[i-1].e+g.b)/2;});segs.forEach((g,i)=>{g.end=i<segs.length-1?segs[i+1].start:T});
const charEls={};
segs.forEach((g,gi)=>{
  const sc=S.scenes[g.s];const lay=mk('div','L scene','',cam);
  const bgw=mk('div','L','<svg viewBox="0 0 1080 1920" width="1080" height="1920">'+BG[sc.bg]()+'</svg>',lay);
  anim(bgw,[{transform:'scale(1.0)'},{transform:'scale(1.06)'}],g.start,g.end-g.start,'linear','both');
  win(lay,g.start,gi<segs.length-1?segs[gi+1].start+.5:g.end,gi===0?.01:.45,.05);
  charEls[gi]={};
  (sc.place||[]).forEach((p,pi)=>{const sp=Object.assign({},S.chars[p.c],p.o||{});const sz=(p.s||1)*(sp.kid?.78:1)*1.25;
    const w=300*sz,h=620*sz;const d=mk('div','ch',`<div class="in" style="width:100%;height:100%;${p.flip?'transform:scaleX(-1)':''}">${charSVG(sp)}</div>`,lay);
    d.style.cssText=`left:${p.x-w/2}px;top:${(p.y||1420)-h}px;width:${w}px;height:${h}px`;
    charEls[gi][p.c]=d;
    anim(d,[{opacity:0,transform:`translateX(${p.x<540?-160:160}px)`},{opacity:1,transform:'none'}],g.start+.15+pi*.12,.55);
    const eyes=d.querySelector('.eyes');anim(eyes,[{transform:'scaleY(1)'},{transform:'scaleY(1)',offset:.93},{transform:'scaleY(.1)',offset:.96},{transform:'scaleY(1)'}],rnd()*2,3.2+rnd(),'linear','none',Math.ceil(T/3)+2);
  });
  (sc.props||[]).forEach(pr=>{const e=mk('div','prop',pr.html,lay);e.style.cssText=pr.css||''});
});
// bicara: mulut & goyang
S.lines.forEach(l=>{const gi=segs.findIndex(g=>g.lines.includes(S.lines.indexOf(l)));const d=charEls[gi]&&charEls[gi][l.who];if(!d)return;
  const dur=l.t1-l.t0,n=Math.max(1,Math.floor(dur/.2));
  anim(d.querySelector('.mouth'),[{opacity:1,transform:'scaleY(.25)'},{opacity:1,transform:'scaleY(1)'},{opacity:1,transform:'scaleY(.35)'}],l.t0,dur/n,'ease-in-out','none',n);
  anim(d.querySelector('.smile'),[{opacity:0},{opacity:0}],l.t0,dur,'linear','none');
  anim(d.querySelector('.in'),[{transform:(d.querySelector('.in').style.transform||'')+' translateY(0)'},{transform:(d.querySelector('.in').style.transform||'')+' translateY(-10px)'},{transform:(d.querySelector('.in').style.transform||'')+' translateY(0)'}],l.t0,.55,'ease-in-out','none',Math.max(1,Math.floor(dur/.55)));
  // sorot tokoh yang bicara
  anim(d,[{filter:'drop-shadow(0 0 0 rgba(255,214,90,0))'},{filter:'drop-shadow(0 0 26px rgba(255,214,90,.75))'}],l.t0,.3,'ease-out','none');
});

/* ---------------- efek ---------------- */
const FX=mk('div','L','');
function particles(sym,t0,t1,n,opt={}){for(let i=0;i<n;i++){const e=mk('div','pt',sym,FX);const x=(opt.x||540)+(rnd()-.5)*(opt.w||800),y=(opt.y||900)+(rnd()-.5)*(opt.h||500);
  e.style.cssText=`left:${x}px;top:${y}px;font-size:${(opt.size||60)*(.7+rnd()*.6)}px;color:${opt.color||'#ffd65a'}`;const st=t0+rnd()*Math.max(.2,(t1-t0)-1);
  anim(e,[{opacity:0,transform:'translateY(40px) scale(.3)'},{opacity:1,transform:'translateY(0) scale(1.1)',offset:.25},{opacity:0,transform:`translateY(${opt.rise||-260}px) scale(1)`}],st,1.4+rnd()*.8,'ease-out','none')}}
function phone(mode,t0,t1){const ph=mk('div','phone'+(mode==='rec'?' land':''),'',FX);const scr=mk('div','scr','',ph);
  win(ph,t0,t1,.3,.3);if(mode!=='rec')anim(ph,[{transform:'translateY(260px) scale(.7)'},{transform:'none'}],t0,.5);
  if(mode==='flyer'){scr.innerHTML='<img src="assets/flyer-promo.jpg" style="width:100%;height:100%;object-fit:cover">'}
  if(mode==='rec'){scr.innerHTML=`<div class="rec"><svg viewBox="0 0 400 220" width="100%" height="100%"><rect width="400" height="220" fill="#2b3b6e"/><circle cx="200" cy="80" r="34" fill="#f3d9b1"/><path d="M140 220Q145 130 200 128Q255 130 260 220Z" fill="#c0263f"/><circle cx="240" cy="100" r="9" fill="#ccc"/></svg><b class="dot">● REC</b></div>`;
    anim(ph,[{transform:'rotate(90deg) scale(.75)'},{transform:'rotate(90deg) scale(.75)',offset:.3},{transform:'rotate(0deg) scale(1)'}],t0,1.5,'ease-in-out','both');
    anim(scr.querySelector('.dot'),[{opacity:1},{opacity:.2},{opacity:1}],t0,1,'linear','none',Math.ceil(t1-t0));
    const tags=mk('div','tags',(S.recTags||['✓ HP mendatar (landscape)','✓ Suara jelas, tempat tenang','✓ Kirim ke WA admin']).map(x=>`<span>${x}</span>`).join(''),FX);
    win(tags,t0+1.6,t1,.2,.3);tags.querySelectorAll('span').forEach((s,i)=>anim(s,[{opacity:0,transform:'translateX(-60px)'},{opacity:1,transform:'none'}],t0+1.8+i*.5,.4))}
  if(mode==='social'){scr.innerHTML=`<div class="feed"><div class="post"><div class="ph2"></div><p><b>@${S.socialName||'calonbintang'}</b> Latihan hari ke-12 🎤 #dayakidol</p><div class="likes">❤ <span class="n0">12</span><span class="n1">148</span><span class="n2">1.204</span></div></div><div class="cm c1">Semangat! 🔥</div><div class="cm c2">Suaramu khas banget 😍</div><div class="cm c3">Kampung kita dukung! 💛</div></div>`;
    const d=(t1-t0);[['.n0',t0,t0+d*.3],['.n1',t0+d*.3,t0+d*.62],['.n2',t0+d*.62,t1]].forEach(([s,a,b])=>win(scr.querySelector(s),a,b,.05,.05));
    ['.c1','.c2','.c3'].forEach((s,i)=>anim(scr.querySelector(s),[{opacity:0,transform:'translateY(30px)'},{opacity:1,transform:'none'}],t0+.6+i*d*.25,.35));
    particles('❤',t0+.3,t1,14,{x:540,y:1000,w:500,h:300,color:'#ff4d6d',size:56})}
  if(mode==='vote'){scr.innerHTML=`<div class="vote"><p class="vh">dayakidol.com</p><div class="vc"><div class="av"></div><b>${S.voteName||'Peserta'}</b><span>Kategori Umum</span><div class="vn">❤ <i class="a">25</i><i class="b">310</i><i class="c">1.250</i> vote</div><div class="vb">VOTE</div></div></div>`;
    const d=t1-t0;[['.a',t0,t0+d*.33],['.b',t0+d*.33,t0+d*.66],['.c',t0+d*.66,t1]].forEach(([s,a,b])=>win(scr.querySelector(s),a,b,.05,.05));
    anim(scr.querySelector('.vb'),[{transform:'scale(1)'},{transform:'scale(1.1)'},{transform:'scale(1)'}],t0+.5,.6,'ease-in-out','none',Math.floor(d/.6))}
}
function thought(who,text,t0,t1){const gi=segs.findIndex(g=>t0>=g.start&&t0<g.end);const d=charEls[gi]&&charEls[gi][who];const b=mk('div','thought',ESC(text),FX);
  const r=d?{x:parseFloat(d.style.left)+parseFloat(d.style.width)/2,y:parseFloat(d.style.top)}:{x:540,y:500};b.style.left=Math.min(Math.max(r.x-230,40),580)+'px';b.style.top=Math.max(r.y-230,260)+'px';
  win(b,t0+.2,t1,.25,.25);anim(b,[{transform:'scale(.4)'},{transform:'scale(1)'}],t0+.2,.4,'cubic-bezier(.3,1.6,.5,1)')}
S.lines.forEach(l=>{(l.act||[]).forEach(a=>{const[k,arg]=a.split(':');const t0=l.t0,t1=l.t1+.2;
  if(k==='sparkle')particles('✦',t0,t1,16,{y:700,h:700});
  if(k==='notes')particles(['♪','♫'][0],t0,t1,10,{x:arg?+arg:540,y:780,w:420,h:240,color:'#fff'}),particles('♫',t0,t1,8,{x:arg?+arg:540,y:780,w:420,h:240,color:'#ffd65a'});
  if(k==='hearts')particles('❤',t0,t1,18,{y:900,h:700,color:'#ff4d6d'});
  if(k==='q')particles('?',t0,t1,12,{y:700,h:600,color:'#fff',size:90});
  if(k==='bubbles')particles('○',t0,t1,16,{y:900,h:700,color:'#e8fbff',size:70});
  if(k==='shake')anim(cam,[{transform:'translate(0,0)'},{transform:'translate(-12px,8px)'},{transform:'translate(10px,-6px)'},{transform:'translate(-6px,-8px)'},{transform:'translate(0,0)'}],t0,.35,'linear','none',Math.max(1,Math.floor((t1-t0)/.35)));
  if(k==='phone')phone(arg,t0,t1);
  if(k==='thought')thought(l.who==='narr'?S.lines.find(x=>x.who!=='narr'&&x.s===l.s)?.who:l.who,a.slice(8),t0,t1);
  if(k==='flash')anim('#fl',[{opacity:0},{opacity:.8,offset:.15},{opacity:0}],t0,.4,'ease-out','none');
  if(k==='spot')anim('.beam',[{opacity:.15},{opacity:.4},{opacity:.15}],t0,1.2,'ease-in-out','none',Math.ceil((t1-t0)/1.2));
})});
// lampu kampung berkedip
anim('.bulb',[{opacity:1},{opacity:.45},{opacity:1}],0,.9,'ease-in-out','none',Math.ceil(T/.9));

/* ---------------- kartu akhir ---------------- */
const E=S.endAt;const end=mk('div','L endc',`<img src="assets/logo.png" class="elogo"><div class="et1">Gelombang 2 dibuka!</div><div class="et2">Daftar sampai <b>3 Januari 2027</b></div>
<div class="eqr"><img src="assets/qr.png"><div><b>SCAN &amp; DAFTAR</b><span>daftar.dayakidol.com</span><small>WA 0821-7888-898</small></div></div><div class="et3">🏆 Total hadiah senilai Rp20 juta</div>
<div class="emp"><small>MEDIA PARTNER OFFICIAL</small><div><img src="assets/mp/mp-folkkh.png"><img src="assets/mp/mp-sekadau-update.png"><img src="assets/mp/mp-ppdk-official.png"></div></div>`,cam);
win(end,E,T,.4,.01);anim(end.querySelector('.elogo'),[{opacity:0,transform:'scale(.3)'},{opacity:1,transform:'scale(1)'}],E+.2,.5,'cubic-bezier(.3,1.5,.5,1)');
['.et1','.et2','.eqr','.et3','.emp'].forEach((s,i)=>anim(end.querySelector(s),[{opacity:0,transform:'translateY(60px)'},{opacity:1,transform:'none'}],E+.5+i*.3,.45));
particles('✦',E+.3,T,18,{y:700,h:900});

/* ---------------- teks & judul ---------------- */
const hdr=mk('div','hdr',`<span class="pill">CERITA DAYAK IDOL · EPS ${S.ep}</span><img src="assets/logo.png">`);win(hdr,S.intro-.2,E,.3,.3);
S.lines.forEach(l=>{if(l.nosub)return;const c=S.chars[l.who];const box=mk('div','sub'+(l.who==='narr'?' narr':''),`${c?`<span class="tag" style="background:${c.tag||'#f5b70a'}">${ESC(c.name)}</span>`:''}<p>${ESC(l.text)}</p>`);
  win(box,l.t0-.08,l.t1+.25,.12,.12)});
const ttl=mk('div','L title',`<div class="tp">Cerita Dayak Idol · Episode ${S.ep}</div><div class="tt">${S.title}</div><div class="ts">${S.sub||''}</div>`);
win(ttl,0,S.intro,.01,.35);anim(ttl.querySelector('.tt'),[{opacity:0,transform:'scale(1.6)',filter:'blur(8px)'},{opacity:1,transform:'scale(1)',filter:'blur(0)'}],.25,.5);
anim(ttl.querySelector('.ts'),[{opacity:0,transform:'translateY(40px)'},{opacity:1,transform:'none'}],.8,.4);
mk('div','L flash','').id='fl';mk('div','L vig','');
window.__ready=true;
})();
