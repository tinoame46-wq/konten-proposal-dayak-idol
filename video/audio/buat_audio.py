# Musik latar + efek suara sintetis untuk Reels "Scan & Daftar" (15 detik, 120 BPM).
import numpy as np, wave
SR=44100; DUR=15.0; N=int(SR*DUR); rng=np.random.default_rng(7)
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
def sape(freq,dur=1.6):  # Karplus-Strong petikan dawai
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
for bar in range(8):
    for j in range(8):  # seperdelapan
        t=bar*2+j*.25
        if t>=14.6: break
        nm=mel[(bar*8+j)%len(mel)] if j%2==0 or bar>=3 else None
        if nm and t>=0.0: add(sape(notes[nm]),t,.6 if j%2==0 else .4,pan=-.3 if j%4 else .3)
# drone bas sape
for t in np.arange(0,15,2): add(sape(notes['D3'],2.2),t,.45); add(sape(notes['A3'],2.0),t+1,.25)
# beat mulai detik 2.6
for t in np.arange(2.5,15,B):
    add(kick(),t,.55)
    add(hat(),t+.25,.8,pan=.4)
    if int(round((t-2.5)/B))%2==1: add(clap(),t,.4)
# --- efek suara sesuai animasi ---
add(impact(),0.1,.9); add(shimmer(1.2),0.8,1.0)
for t in [2.45,5.25,8.25,11.05]: add(whoosh(.7),t,.9)
add(riser(2.4),0.2,.5)
add(impact(),3.35,.8)
add(whoosh(.5,False),5.9,.7,pan=-.6); add(whoosh(.5,False),6.3,.7,pan=.6)
add(shimmer(1.0),8.95,1.0); add(shimmer(1.0),9.35,1.0)
add(impact(),11.7,1.0); add(shimmer(1.6),12.2,1.2)
# master: fade out akhir, normalisasi
fade=np.ones(N); fo=int(SR*1.0); fade[-fo:]=np.linspace(1,0,fo)
st=np.stack([L,R],1)*fade[:,None]; st=np.tanh(st*1.2); st/=np.abs(st).max()/0.89
with wave.open('reels-audio.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes())
print('ok')
