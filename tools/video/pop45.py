import numpy as np, wave
SR=48000; BPM=128; B=60/BPM; BAR=4*B; T=45.0; N=int(SR*T)
L=np.zeros(N); R=np.zeros(N); rng=np.random.default_rng(11)
mf=lambda m:440*2**((m-69)/12)
def put(s,t,g=1,pan=0):
    i=int(t*SR)
    if i>=N or i<0: return
    n=min(len(s),N-i); L[i:i+n]+=s[:n]*g*(1-max(pan,0)); R[i:i+n]+=s[:n]*g*(1+min(pan,0))
def saw(f,t): return 2*((f*t)%1)-1
def stab(ms,d=.22):
    n=int(d*SR); t=np.arange(n)/SR; s=np.zeros(n)
    for m in ms:
        for det in (-.12,.12): s+=saw(mf(m)*2**(det/12),t)
    s=np.convolve(s,np.ones(5)/5,'same'); return s*np.exp(-t*9)*np.minimum(1,t/.003)*.05
def pluck(m,d=.35):
    n=int(d*SR); t=np.arange(n)/SR; f=mf(m)
    s=np.sin(2*np.pi*f*t+1.5*np.sin(2*np.pi*f*2*t)*np.exp(-t*12)); return s*np.exp(-t*8)*np.minimum(1,t/.002)*.22
def bass(m,d=.2):
    n=int(d*SR); t=np.arange(n)/SR; f=mf(m)
    s=np.tanh(2.2*np.sin(2*np.pi*f*t)); return s*np.exp(-t*7)*np.minimum(1,t/.004)*.35
def kick():
    n=int(.3*SR); t=np.arange(n)/SR; f=130*np.exp(-t*30)+48
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*10)*.8
def clap():
    n=int(.2*SR); t=np.arange(n)/SR; x=rng.standard_normal(n); x-=np.convolve(x,np.ones(6)/6,'same')
    e=np.exp(-t*22)
    for dd in (0,.01,.02): e+=np.exp(-np.maximum(t-dd,0)*130)*(t>=dd)*.6
    return x*e*.2
def hat(o=False):
    n=int((.18 if o else .05)*SR); t=np.arange(n)/SR; x=rng.standard_normal(n); x-=np.convolve(x,np.ones(3)/3,'same')
    return x*np.exp(-t*(18 if o else 70))*.07
def riser(d):
    n=int(d*SR); t=np.arange(n)/SR; x=rng.standard_normal(n); x-=np.convolve(x,np.ones(4)/4,'same')
    return x*(t/d)**2*.12
CH={'G':[67,71,74],'D':[66,69,74],'Em':[67,71,76],'C':[67,72,76]}
BS={'G':43,'D':38,'Em':40,'C':36}
PROG=['G','D','Em','C']
MEL=[[(0,79),(2,79),(3,81),(4,83),(6,81)],[(0,78),(2,78),(3,79),(4,81),(6,78)],[(0,79),(2,83),(3,86),(4,83),(6,79)],[(0,79),(1,76),(2,79),(4,84),(6,83)]]
for b in range(24):
    t0=b*BAR; c=PROG[b%4]
    if b==0:
        for e in range(8): put(stab(CH[c],.15),t0+e*B/2,.5)
        put(riser(BAR),t0,1); continue
    if b==23:
        put(kick(),t0); put(clap(),t0); put(stab(CH['G']+[79],1.2),t0,1.6); put(bass(31,1.2),t0,1.3)
        for k,m in enumerate([79,83,86,91]): put(pluck(m,.8),t0+k*.08,.9,.2)
        continue
    for q in range(4):
        put(kick(),t0+q*B)
        if q%2: put(clap(),t0+q*B,1,.1)
        put(hat(True),t0+q*B+B/2,1,.35)
        for s16 in range(4): put(hat(),t0+q*B+s16*B/4,.6,-.35)
    for e in range(8):
        put(bass(BS[c]+(12 if e%2 else 0)),t0+e*B/2)
        if e in (1,3,4,6): put(stab(CH[c]),t0+e*B/2,1,-.2)
    if b>=2 and b<22:
        for e,m in MEL[b%4]: put(pluck(m),t0+e*B/2,1,.25)
    if b in (7,15): put(riser(BAR),t0,.8)
mx=np.stack([L,R],1); mx/=np.abs(mx).max()*1.1
fn=int(1.0*SR); mx[-fn:]*=np.linspace(1,0,fn)[:,None]
w=wave.open('musik-semangat-45.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mx*32767).astype('<i2').tobytes()); w.close()
print('bar',BAR)
