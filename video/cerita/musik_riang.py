# Musik latar riang & semangat (pop ceria ~124 BPM) untuk video cerita.
import numpy as np
SR = 48000
def music(T, key, mood, endAt, seed):
    rng = np.random.default_rng(seed)
    BPM = 124; B = 60 / BPM; BAR = 4 * B
    N = int(SR * T); L = np.zeros(N); R = np.zeros(N)
    mf = lambda m: 440 * 2 ** ((m + key - 69) / 12)
    def put(s, t, g=1, pan=0):
        i = int(t * SR)
        if i >= N or i < 0: return
        n = min(len(s), N - i); L[i:i+n] += s[:n]*g*(1-max(pan, 0)); R[i:i+n] += s[:n]*g*(1+min(pan, 0))
    def env(n, a=.003, dec=8): t = np.arange(n)/SR; return np.minimum(1, t/a)*np.exp(-t*dec), t
    def pluck(m, d=.3):
        n = int(d*SR); e, t = env(n, .002, 9); f = mf(m)
        return np.sin(2*np.pi*f*t + 1.2*np.sin(2*np.pi*2*f*t)*np.exp(-t*14))*e*.2
    def bell(m, d=.5):
        n = int(d*SR); e, t = env(n, .002, 6); f = mf(m)
        return (np.sin(2*np.pi*f*t) + .3*np.sin(2*np.pi*3.01*f*t)*np.exp(-t*10))*e*.16
    def stab(ms, d=.18):
        n = int(d*SR); e, t = env(n, .004, 12); s = np.zeros(n)
        for m in ms:
            for det in (-.1, .1): s += 2*((mf(m)*2**(det/12)*t) % 1) - 1
        s = np.convolve(s, np.ones(6)/6, 'same'); return s*e*.035
    def bass(m, d):
        n = int(d*SR); e, t = env(n, .004, 5)
        return np.tanh(2*np.sin(2*np.pi*mf(m)*t))*e*.26
    def kick():
        n = int(.28*SR); t = np.arange(n)/SR; f = 140*np.exp(-t*32)+48
        return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*11)*.75
    def clap():
        n = int(.2*SR); t = np.arange(n)/SR; x = rng.standard_normal(n); x -= np.convolve(x, np.ones(6)/6, 'same')
        e = np.exp(-t*20)
        for dd in (0, .011, .022): e += np.exp(-np.maximum(t-dd, 0)*120)*(t >= dd)*.5
        return x*e*.15
    def hat(o=False):
        n = int((.12 if o else .04)*SR); t = np.arange(n)/SR; x = rng.standard_normal(n); x -= np.convolve(x, np.ones(3)/3, 'same')
        return x*np.exp(-t*(25 if o else 80))*.055
    def shaker():
        n = int(.06*SR); t = np.arange(n)/SR; x = rng.standard_normal(n); x -= np.convolve(x, np.ones(2)/2, 'same')
        return x*np.sin(np.pi*t/.06)*.03
    def riser(d):
        n = int(d*SR); t = np.arange(n)/SR; x = rng.standard_normal(n); x -= np.convolve(x, np.ones(4)/4, 'same')
        return x*(t/d)**2*.09
    PROG = [[60,64,67],[67,71,74],[69,72,76],[65,69,72]]   # I V vi IV
    # melodi hook ceria per bar: (ketukan setengah, nada)
    HOOK = [[(0,76),(1,79),(2,81),(3,79),(4,76),(6,74)],[(0,74),(1,76),(2,79),(4,79),(5,81),(6,79)],
            [(0,81),(1,79),(2,76),(3,79),(4,81),(6,84)],[(0,81),(2,79),(3,77),(4,76),(6,74),(7,72)]]
    nb = int(T / BAR) + 1
    for b in range(nb):
        t0 = b*BAR; ch = PROG[b % 4]; big = t0 >= endAt - .3; intro = b == 0
        root = ch[0] - 24
        for e8 in range(8):                       # bass memantul 1/8
            if e8 in (0, 3, 4, 6) or big: put(bass(root + (12 if e8 in (3, 7) else 0), B*.45), t0 + e8*B/2, .9)
        for q in range(4):
            if not intro or q >= 2: put(kick(), t0 + q*B, 1 if big else .85)
            if q in (1, 3) and not intro: put(clap(), t0 + q*B, 1.1 if big else .9)
            put(hat(), t0 + q*B + B/2, 1); put(hat(), t0 + q*B, .4)
            put(stab(ch + [ch[0] + 12]), t0 + q*B + B/2, 1.15 if big else .9, pan=.2)
            for s16 in range(4): put(shaker(), t0 + q*B + s16*B/4, .5 + .5*(s16 % 2), pan=-.3)
        for i, m in enumerate([ch[0], ch[1], ch[2], ch[1]+12, ch[2], ch[1], ch[0]+12, ch[2]]):
            put(pluck(m + 12, .25), t0 + i*B/2, .55, pan=(-.35 if i % 2 else .35))
        if b % 2 == 1 or big:                     # hook bel di bar genap/akhir
            for s, m in HOOK[b % 4]: put(bell(m), t0 + s*B/2, 1.0 if big else .75, pan=.1)
        if b % 8 == 7: put(riser(BAR), t0, 1); put(hat(True), t0 + BAR - B/2, 1.4)
    # cadangan: riser menuju kartu akhir
    put(riser(BAR), max(0, endAt - BAR - .3), 1.2)
    m = np.stack([L, R], 1); m /= np.max(np.abs(m)) + 1e-9
    fade = np.minimum(1, np.arange(N)/(SR*.3)); fo = np.minimum(1, (N - np.arange(N))/(SR*1.5))
    return m*(fade*fo)[:, None]*.55
