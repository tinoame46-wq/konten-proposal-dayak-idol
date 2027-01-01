import numpy as np, wave, json, sys
SR=48000; T=float(sys.argv[2]) if len(sys.argv)>2 else 45.0; out=np.zeros(int(SR*T)); rng=np.random.default_rng(5)
TM={"ST":3.4,"S2":5.2,"S3":8.6,"S4":12.4,"LB":13.9,"S5":15.55,"R":15.6,"S6":22.4,"H":[.96,2.14,3.08],"S7":28.6,"K":[2.0,2.4,4.6,6.6],"S8":38.8,"E":2.2}
if len(sys.argv)>1: TM.update(json.loads(sys.argv[1]))
def add(s,t,g=1.0):
    i=int(t*SR)
    if i<0 or i>=len(out): return
    n=min(len(s),len(out)-i); out[i:i+n]+=s[:n]*g
def tone(f0,f1,d,dec):
    n=int(d*SR); t=np.arange(n)/SR; f=np.linspace(f0,f1,n); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*dec)*np.minimum(1,t/.003)
def whoosh(d=.45):
    n=int(d*SR); x=np.convolve(rng.standard_normal(n),np.ones(10)/10,'same'); t=np.linspace(0,1,n); return x*np.sin(np.pi*t)**2*.4
def impact():
    n=int(1.0*SR); t=np.arange(n)/SR; f=60*np.exp(-t*3)+35
    return (np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*4)+np.convolve(rng.standard_normal(n),np.ones(25)/25,'same')*np.exp(-t*10))*.7
def pop(): return tone(1000,350,.12,28)*.3
def sparkle():
    s=np.zeros(int(1.2*SR))
    for k,f in enumerate([2093,2637,3136,4186]):
        x=tone(f,f,.8,6)*.08; i=int(k*.07*SR); s[i:i+len(x)]+=x
    return s
def stamp():
    n=int(.5*SR); t=np.arange(n)/SR; x=np.convolve(rng.standard_normal(n),np.ones(8)/8,'same')*np.exp(-t*25)
    return (x*.9+np.sin(2*np.pi*80*t)*np.exp(-t*12)*.8)
add(whoosh(),.2); add(pop(),.2); add(whoosh(),TM['ST']-.45); add(stamp(),TM['ST']); add(impact(),TM['ST'],.7)
for k in ['S2','S3','S4','S5','S6','S7','S8']: add(whoosh(),TM[k]-.25); add(impact(),TM[k],.45)
add(sparkle(),TM['S2']+1.0); add(pop(),TM['S2']+2.2); add(pop(),TM['S2']+2.6)
for i in range(14): add(pop(),TM['S3']+.3+i*.14,.55)
for i in range(8): add(pop(),TM['S4']+.3+i*.16,.7)
add(pop(),TM['LB'],.9); add(sparkle(),TM['S5']+.3)
for i in range(10): add(pop(),TM['R']+i*.56,.6)
for h in TM['H']: add(pop(),TM['S6']+h)
add(pop(),TM['S7']+.05); add(sparkle(),TM['S7']+TM['K'][1]); add(pop(),TM['S7']+TM['K'][2]); add(pop(),TM['S7']+TM['K'][3])
add(sparkle(),TM['S8']+TM['E'])
d=(np.stack([out,out],1)*32767*.9).clip(-32767,32767).astype('<i2')
w=wave.open('sfx45.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes()); w.close()
