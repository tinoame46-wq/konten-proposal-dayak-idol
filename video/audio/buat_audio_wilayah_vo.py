# Musik latar + efek suara sintetis untuk TikTok "Wilayah Audisi" (59,6 detik, 120 BPM, versi voice over).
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
# --- musik: 120 BPM, 1 ketuk = 0.5 s; pentatonik D (D E F# A B) ---
B=0.5; notes={'D4':293.66,'E4':329.63,'F#4':369.99,'A4':440.0,'B4':493.88,'D5':587.33,'E5':659.25,'A3':220.0,'D3':146.83}
mel=['D5','B4','A4','F#4','A4','B4','D5','E5','D5','B4','A4','B4','A4','F#4','E4','D4']
BREAK=(43.7,45.2)   # jeda menjelang klimaks
inb=lambda t: BREAK[0]<=t<BREAK[1]+.6
for bar in range(30):
    for j in range(8):
        t=bar*2+j*.25
        if t>=58.8 or inb(t): continue
        nm=mel[(bar*8+j)%len(mel)] if j%2==0 or bar>=4 else None
        if nm: add(sape(notes[nm]),t,.55 if j%2==0 else .35,pan=-.3 if j%4 else .3)
for t in np.arange(0,58.6,2):
    if not inb(t): add(sape(notes['D3'],2.2),t,.45); add(sape(notes['A3'],2.0),t+1,.25)
for t in np.arange(7.0,59.1,B):
    if inb(t): continue
    add(kick(),t,.55); add(hat(),t+.25,.8,pan=.4)
    if t>=47.0: add(hat(),t+.125,.5,pan=-.4); add(hat(),t+.375,.5,pan=-.4)
    if int(round((t-7.0)/B))%2==1: add(clap(),t,.4)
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
with wave.open('wilayah-audio-vo.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes())
print('ok')
