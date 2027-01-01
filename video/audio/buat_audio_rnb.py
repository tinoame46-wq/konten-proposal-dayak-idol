# Musik R&B (100 BPM) + sape' + efek suara untuk TikTok "Wilayah Audisi" (59,6 detik, versi voice over).
import numpy as np, wave
SR=44100; DUR=59.6; N=int(SR*DUR); rng=np.random.default_rng(7)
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
# --- musik R&B: 100 BPM; 1 ketuk = 0.6 s; 1 birama = 2.4 s; progresi D: Dmaj9 - Bm9 - Gmaj9 - A13 ---
BPM=100; Q=60/BPM; S16=Q/4; BAR=4*Q
DRUM0=7.0; BREAK=(43.7,45.2); END=58.6
inb=lambda t: BREAK[0]<=t<BREAK[1]+.15
def kick808():
    n=int(SR*.45); t=np.arange(n)/SR; f=48+140*np.exp(-t*40)
    return np.tanh(2.2*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*7))
def snare():
    n=int(SR*.25); t=np.arange(n)/SR
    tone=np.sin(2*np.pi*190*t)*np.exp(-t*30)
    nz=rng.uniform(-1,1,n); nz=nz-lowpass(nz,.25)
    return (tone*.6+nz*np.exp(-t*18)*.9)*.8
def clap2():
    n=int(SR*.3); t=np.arange(n)/SR; x=np.zeros(n)
    for d in (0,.011,.022): i=int(d*SR); x[i:]+=rng.uniform(-1,1,n-i)*np.exp(-(t[:n-i])*35)
    x=x-lowpass(x,.15); return x*.45
def hat2(open_=False):
    n=int(SR*(.3 if open_ else .05)); t=np.arange(n)/SR; x=rng.uniform(-1,1,n); x=x-lowpass(x,.5)
    return x*np.exp(-t*(12 if open_ else 90))*.35
def rim():
    n=int(SR*.06); t=np.arange(n)/SR; return (np.sin(2*np.pi*1700*t)+.5*np.sin(2*np.pi*820*t))*np.exp(-t*60)*.3
def bass808(f,d):
    n=int(SR*d); t=np.arange(n)/SR; fr=f*(1+.35*np.exp(-t*25))
    y=np.sin(2*np.pi*np.cumsum(fr)/SR)*np.minimum(1,t/.005)*np.exp(-t*1.6)
    return np.tanh(1.8*y)*.9
def rhodes(fs,d):
    n=int(SR*d); t=np.arange(n)/SR; y=np.zeros(n)
    for k,f in enumerate(fs):
        for h,a in ((1,1),(2,.35),(3,.12)): y+=a*np.sin(2*np.pi*f*h*t+k)*np.exp(-t*(1.2+h*.8))
        y+=.5*np.sin(2*np.pi*f*1.003*t)*np.exp(-t*1.4)
    y*=1+.15*np.sin(2*np.pi*5*t)
    return y/len(fs)*np.minimum(1,t/.01)*.55
hz=lambda m:440*2**((m-69)/12)
CH=[([62,66,69,73,76],38),([59,62,66,69,73],35),([55,59,62,66,69],31),([57,61,64,67,71],33)]  # Dmaj9 Bm9 Gmaj9 A13 ; akar bas (MIDI)
# akor sepanjang lagu (pad intro lebih lembut)
nb=int(np.ceil(DUR/BAR))
for b in range(nb):
    t0=b*BAR
    if t0>=END or inb(t0): continue
    ch,root=CH[b%4]; g=.35 if t0<DRUM0 else .55
    add(rhodes([hz(m) for m in ch],BAR+.3),t0,g,pan=-.15)
    if t0>=DRUM0: add(rhodes([hz(m) for m in ch[1:4]],Q*1.2),t0+Q*2.5,g*.6,pan=.25)  # stab sinkop
# sape' (melodi pentatonik), tiap seperempat ketuk dengan variasi
notes={'D4':293.66,'E4':329.63,'F#4':369.99,'A4':440.0,'B4':493.88,'D5':587.33,'E5':659.25}
mel=['D5','B4','A4','F#4','A4','B4','D5','E5','D5','B4','A4','B4','A4','F#4','E4','D4']
k=0
for t in np.arange(0,END,Q/2):
    if inb(t): continue
    step=int(round(t/(Q/2)))%8
    if t<DRUM0 and step%2: continue
    if step in (3,7) and t>=DRUM0 and int(t/BAR)%2==0: continue
    add(sape(notes[mel[k%len(mel)]]),t,.42 if step%2==0 else .28,pan=-.35 if step%4 else .35); k+=1
# drum R&B mulai setelah sapaan
KICK={0,7,10}; SN={4,12}
for b in range(int((END-DRUM0)/BAR)+1):
    t0=DRUM0+b*BAR
    for st in range(16):
        t=t0+st*S16
        if t>=END or inb(t): continue
        sw=.028 if st%2 else 0.0
        if st in KICK or (b%2==1 and st==14): add(kick808(),t,.75)
        if st in SN: add(snare(),t,.55); add(clap2(),t+.008,.6)
        if st%2==0 or t>=47.0: add(hat2(),t+sw,.55 if st%4 else .75,pan=.35)
        if st==6 and b%2==0: add(hat2(True),t,.5,pan=.35)
        if st in (3,11): add(rim(),t+sw,.6,pan=-.4)
    if b%2==1:   # roll hi-hat triplet di akhir birama
        for r in range(6):
            tr=t0+14*S16+r*(2*S16/6)
            if tr<END and not inb(tr): add(hat2(),tr,.45,pan=.35)
    # bas 808 mengikuti akar akor
    _,root=CH[int(round(t0/BAR))%4]
    for st,d in ((0,Q*1.6),(7,Q*.7),(10,Q*1.4)):
        t=t0+st*S16
        if t<END and not inb(t): add(bass808(hz(root),d),t,.7)
# --- efek suara sesuai animasi (digeser 3,6 dtk setelah pembuka) ---
_add=add
def add(sig,t,gain=1.0,pan=0.0): _add(sig,t+3.6 if t>=3.3 else t,gain,pan)
add(impact(),0.1,.9); add(shimmer(1.2),0.8,1.0); add(riser(2.4),0.6,.4); _add(riser(2.6),4.3,.35)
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
with wave.open('wilayah-rnb-vo.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes())
print('ok')
