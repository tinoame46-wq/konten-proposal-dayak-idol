# Musik groove drum + bas (125 BPM) + efek suara untuk TikTok "Wilayah Audisi" (56 detik, voice over tanpa sapaan).
import numpy as np, wave
SR=44100; DUR=56.0; N=int(SR*DUR); rng=np.random.default_rng(7)
L=np.zeros(N); R=np.zeros(N)
def add(sig,t,gain=1.0,pan=0.0):
    i=int(t*SR); s=sig[:max(0,min(len(sig),N-i))]*gain
    L[i:i+len(s)]+=s*np.sqrt((1-pan)/2); R[i:i+len(s)]+=s*np.sqrt((1+pan)/2)
def env(n,a,d):  # attack/decay seconds
    t=np.arange(n)/SR; e=np.minimum(1,t/max(a,1e-4))*np.exp(-t/d); return e
def lowpass(x,k):  # simple one-pole
    y=np.zeros_like(x); a=k; acc=0.0
    a=np.broadcast_to(np.asarray(k,float),x.shape)
    for i in range(len(x)): acc+=a[i]*(x[i]-acc); y[i]=acc
    return y
_SC={}
def sape(freq,dur=1.6):
    k=(freq,dur,len(_SC)%3)
    if k not in _SC: _SC[k]=_sape(freq,dur)
    return _SC[k]
def _sape(freq,dur=1.6):  # Karplus-Strong petikan dawai
    n=int(SR*dur); p=int(SR/freq); buf=rng.uniform(-1,1,p); out=np.zeros(n)
    for i in range(n):
        out[i]=buf[i%p]; buf[i%p]=0.4985*(buf[i%p]+buf[(i+1)%p])
    return out*np.linspace(1,0.6,n)
def kick():
    n=int(SR*.35); t=np.arange(n)/SR; f=50+90*np.exp(-t*30)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)
def hat():
    n=int(SR*.06); return rng.uniform(-1,1,n)*np.exp(-np.arange(n)/SR*70)*.35
def clap():
    n=int(SR*.2); x=rng.uniform(-1,1,n)*np.exp(-np.arange(n)/SR*22); return x*.5
def whoosh(d=0.7,up=True):
    n=int(SR*d); x=rng.uniform(-1,1,n); t=np.linspace(0,1,n)
    k=(0.02+0.25*t) if up else (0.27-0.25*t); y=np.zeros(n); acc=0.0
    for i in range(n): acc+=k[i]*(x[i]-acc); y[i]=acc
    return y*np.sin(np.pi*t)**1.5*2.2
def impact():
    n=int(SR*1.4); t=np.arange(n)/SR
    boom=np.sin(2*np.pi*np.cumsum(40+60*np.exp(-t*12))/SR)*np.exp(-t*3)
    return boom*1.1+lowpass(rng.uniform(-1,1,n),.08)*np.exp(-t*6)*.8
def shimmer(d=1.0):
    n=int(SR*d); t=np.arange(n)/SR; y=np.zeros(n)
    for k,f in enumerate([1568,1976,2349,2637,3136]):
        y+=np.sin(2*np.pi*f*t)*np.exp(-np.maximum(0,t-k*.06)*5)*(t>k*.06)
    return y*.12
def riser(d):
    n=int(SR*d); t=np.linspace(0,1,n); f=200+900*t**2
    return (np.sin(2*np.pi*np.cumsum(f)/SR)*.15+lowpass(rng.uniform(-1,1,n),.05+.3*t)*.5)*t**2
# --- groove drum + bass saja: 125 BPM; 1 ketuk = 0.48 s; 1 birama = 1.92 s ---
BPM=125; Q=60/BPM; S16=Q/4; BAR=4*Q
DRUM0=0.0; BREAK=(40.1,41.6); END=55.0
inb=lambda t: BREAK[0]<=t<BREAK[1]+.1
def kick808():
    n=int(SR*.35); t=np.arange(n)/SR; f=52+150*np.exp(-t*45)
    return np.tanh(2.4*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9))
def snare():
    n=int(SR*.22); t=np.arange(n)/SR
    tone=np.sin(2*np.pi*200*t)*np.exp(-t*32)
    nz=rng.uniform(-1,1,n); nz=nz-lowpass(nz,.25)
    return (tone*.6+nz*np.exp(-t*20)*.9)*.8
def clap2():
    n=int(SR*.25); t=np.arange(n)/SR; x=np.zeros(n)
    for d in (0,.011,.022): i=int(d*SR); x[i:]+=rng.uniform(-1,1,n-i)*np.exp(-(t[:n-i])*38)
    x=x-lowpass(x,.15); return x*.45
def hat2(open_=False):
    n=int(SR*(.25 if open_ else .045)); t=np.arange(n)/SR; x=rng.uniform(-1,1,n); x=x-lowpass(x,.5)
    return x*np.exp(-t*(14 if open_ else 95))*.35
def rim():
    n=int(SR*.05); t=np.arange(n)/SR; return (np.sin(2*np.pi*1700*t)+.5*np.sin(2*np.pi*820*t))*np.exp(-t*60)*.3
def bass(f,d):  # bas groove: sub + sedikit harmonik supaya terdengar di HP
    n=int(SR*d); t=np.arange(n)/SR; fr=f*(1+.2*np.exp(-t*40))
    ph=2*np.pi*np.cumsum(fr)/SR
    y=(np.sin(ph)+.35*np.sin(2*ph)+.12*np.sin(3*ph))*np.minimum(1,t/.004)*np.exp(-t*3.5)
    rel=np.minimum(1,(d-t)/.02); return np.tanh(1.6*y*rel)*.8
hz=lambda m:440*2**((m-69)/12)
ROOT=[38,35,31,33]   # D - B - G - A
# pola bas 16-an per birama: (langkah, interval semitone, panjang dalam 16-an)
BL=[(0,0,3),(3,12,1),(4,0,2),(6,7,1),(7,0,1),(10,0,2),(12,12,1),(13,10,1),(14,7,2)]
KICK={0,6,10}; SN={4,12}
nb=int(np.ceil(END/BAR))
for b in range(nb):
    t0=DRUM0+b*BAR; root=ROOT[(b//2)%4]
    intro=b<2   # dua birama awal: kick + bas saja, lalu drum penuh
    for st in range(16):
        t=t0+st*S16
        if t>=END or inb(t): continue
        sw=.018 if st%2 else 0.0
        if st in KICK or (b%2==1 and st==15): add(kick808(),t,.8)
        if intro: continue
        if st in SN: add(snare(),t,.55); add(clap2(),t+.006,.6)
        add(hat2(),t+sw,.6 if st%4==2 else .35,pan=.3)
        if st in (2,10) and b%4==3: add(hat2(True),t,.4,pan=.3)
        if st in (7,14) and b%2==0: add(rim(),t+sw,.55,pan=-.4)
    if b%4==3 and not intro:   # roll snare kecil tiap 4 birama
        for r in range(4):
            tr=t0+(12+r)*S16
            if tr<END and not inb(tr): add(snare(),tr,.25+.08*r)
    for st,iv,ln in BL:
        t=t0+st*S16
        if t<END and not inb(t): add(bass(hz(root+iv),ln*S16*.95),t,.75)
# --- efek suara sesuai animasi (digeser 3,6 dtk setelah pembuka) ---
_add=add
add(impact(),0.1,.9); add(shimmer(1.2),0.8,1.0); add(riser(2.4),0.6,.4); 
for t in [3.3,7.7,13.1,18.5,23.9,29.3,34.7,47.3]: add(whoosh(.7),t,.85)
for k in range(4): add(shimmer(.6),4.2+k*.3,.7,pan=-.4+k*.27)
add(riser(2.2),5.1,.35)
for a in [7.8,13.2,18.6,24.0]: add(impact(),a+.5,.55); add(shimmer(.9),a+1.5,.8)
add(whoosh(.5,False),31.4,.7,pan=-.6); add(whoosh(.5,False),31.7,.7,pan=.6)
for k in range(4): add(whoosh(.35,False),35.5+k*.3,.5,pan=-.5+k*.33)
add(shimmer(1.2),36.8,1.1)
add(riser(2.3),40.0,.9)
for k in range(12): add(hat(),42.2+k*.1,1.3)
add(impact(),43.35,1.3); add(shimmer(2.0),43.5,1.4)
add(shimmer(1.4),45.0,1.2)
add(impact(),47.9,.9); add(shimmer(1.6),48.3,1.0)
# master: fade out akhir, normalisasi
fade=np.ones(N); fo=int(SR*1.5); fade[-fo:]=np.linspace(1,0,fo)
st=np.stack([L,R],1)*fade[:,None]; st=np.tanh(st*1.2); st/=np.abs(st).max()/0.89
with wave.open('wilayah-groove125.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes())
print('ok')
