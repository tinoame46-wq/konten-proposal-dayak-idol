# Membuat suara (Edge TTS), waktu, HTML, musik & mix audio untuk 6 cerita.
import json, os, subprocess, sys, hashlib, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cerita_data import STORIES, CHARS, NARR, END

D = os.path.dirname(os.path.abspath(__file__))
TMP = '/tmp/claude-0/s/642572721113/scratchpad/cerita'
os.makedirs(TMP + '/tts', exist_ok=True)
SR = 48000
INTRO = 2.8
GEM = os.environ.get('VOICE') == 'gem'
import musik_riang
if GEM: import gemvoice

def tts(text, voice):
    v, r, p = voice
    h = hashlib.md5((text + v + r + p).encode()).hexdigest()[:12]
    mp3 = f'{TMP}/tts/{h}.mp3'; wav = f'{TMP}/tts/{h}.wav'
    if not os.path.exists(wav):
        for _ in range(4):
            if subprocess.run(['python3', TMP + '/tts.py', '--voice', v, '--rate=' + r, '--pitch=' + p, '--text', text, '--write-media', mp3],
                              capture_output=True).returncode == 0 and os.path.getsize(mp3) > 0: break
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', mp3, '-af',
                        'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse',
                        '-ar', str(SR), '-ac', '1', wav], check=True)
    with wave.open(wav) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return a

def music(T, key, mood, endAt, seed):
    rng = np.random.default_rng(seed)
    BPM = {'happy': 104, 'rock': 116, 'tender': 84}[mood]; B = 60 / BPM; BAR = 4 * B
    N = int(SR * T); L = np.zeros(N); R = np.zeros(N)
    mf = lambda m: 440 * 2 ** ((m + key - 69) / 12)
    def put(s, t, g=1, pan=0):
        i = int(t * SR)
        if i >= N or i < 0: return
        n = min(len(s), N - i); L[i:i+n] += s[:n] * g * (1 - max(pan, 0)); R[i:i+n] += s[:n] * g * (1 + min(pan, 0))
    def pluck(m, d=.5, br=1.4):
        n = int(d * SR); t = np.arange(n) / SR; f = mf(m)
        s = np.sin(2*np.pi*f*t + br*np.sin(2*np.pi*f*t)*np.exp(-t*10)); return s*np.exp(-t*5)*np.minimum(1, t/.002)*.16
    def pad(ms, d):
        n = int(d * SR); t = np.arange(n) / SR; s = np.zeros(n)
        for m in ms:
            for det in (-.07, .07): s += np.sin(2*np.pi*mf(m)*2**(det/12)*t)
        env = np.minimum(1, t/.6) * np.minimum(1, (d - t)/.5); return s*env*.025
    def bass(m, d):
        n = int(d * SR); t = np.arange(n) / SR
        return np.tanh(1.8*np.sin(2*np.pi*mf(m)*t))*np.exp(-t*3)*np.minimum(1, t/.005)*.22
    def kick():
        n = int(.3*SR); t = np.arange(n)/SR; f = 120*np.exp(-t*30)+46
        return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*10)*.6
    def hat():
        n = int(.05*SR); t = np.arange(n)/SR; x = rng.standard_normal(n); x -= np.convolve(x, np.ones(3)/3, 'same')
        return x*np.exp(-t*70)*.05
    def clap():
        n = int(.2*SR); t = np.arange(n)/SR; x = rng.standard_normal(n); x -= np.convolve(x, np.ones(6)/6, 'same')
        return x*np.exp(-t*22)*.16
    PR = {'happy': [[60,64,67],[55,59,62],[57,60,64],[53,57,60]],
          'rock':  [[57,60,64],[53,57,60],[48,52,55],[55,59,62]],
          'tender':[[57,60,64],[53,57,60],[60,64,67],[55,59,62]]}[mood]
    nb = int(T / BAR) + 1
    for b in range(nb):
        t0 = b * BAR; ch = PR[b % 4]; big = t0 >= endAt - .2
        put(pad(ch, BAR + .3), t0, 1.4 if big else 1)
        put(bass(ch[0] - 24, BAR * .9), t0, 1.0); put(bass(ch[0] - 24, B * .9), t0 + 2.5*B, .8)
        arp = [ch[0], ch[1], ch[2], ch[1] + 12 if mood != 'rock' else ch[2], ch[0] + 12, ch[2], ch[1], ch[2]]
        for i, m in enumerate(arp):
            put(pluck(m + 12, .45), t0 + i * B / 2, .9 if i % 2 == 0 else .6, pan=(-.3 if i % 2 else .3))
        if b >= 1 or big:
            for q in range(4):
                if mood != 'tender' or q in (0, 2) or big: put(kick(), t0 + q*B, .8 if not big else 1)
                put(hat(), t0 + q*B + B/2, 1)
                if (mood == 'rock' or big) and q in (1, 3): put(clap(), t0 + q*B, 1)
    m = np.stack([L, R], 1); m /= np.max(np.abs(m)) + 1e-9
    fade = np.minimum(1, np.arange(N) / (SR * .5)); fo = np.minimum(1, (N - np.arange(N)) / (SR * 1.2))
    return m * (fade * fo)[:, None] * .5

def sfx_whoosh(d=.5, seed=1):
    rng = np.random.default_rng(seed); n = int(d*SR); t = np.arange(n)/SR; x = rng.standard_normal(n)
    out = np.zeros(n); y = 0; k = np.linspace(.02, .35, n) * np.sin(np.pi*t/d)
    for i in range(n): y += k[i]*(x[i]-y); out[i] = y
    return out*np.sin(np.pi*t/d)**2*.5
def sfx_ding(f=1568, d=.7):
    t = np.arange(int(d*SR))/SR
    return (np.sin(2*np.pi*f*t) + .4*np.sin(2*np.pi*f*2.01*t))*np.exp(-t*6)*.22
def sfx_sparkle(seed=3):
    rng = np.random.default_rng(seed); out = np.zeros(int(1.2*SR))
    for i in range(7):
        s = sfx_ding(2000 + rng.random()*1800, .4)*.5; o = int(i*.09*SR); out[o:o+len(s)] += s[:len(out)-o]
    return out
WH = sfx_whoosh()

def build(st):
    lines = []; t = INTRO + .35; prev = None
    for ln in st['lines']:
        who, sc, text, act = ln[:4]; nosub = len(ln) > 4
        if GEM:
            a = gemvoice.line(who, sc, text, act)
            if prev is not None and sc != prev: t += .35
            if sc == END: t += .3
            d = len(a) / SR
            lines.append(dict(who=who, s=sc, text=text.replace('daftar dot dayakidol dot com', 'daftar.dayakidol.com'),
                              act=act, t0=round(t, 3), t1=round(t + d, 3), nosub=bool(nosub), _a=a))
            t += d + .42; prev = sc
            continue
        voice = NARR if who == 'narr' else CHARS[who]['voice']
        if sc == END: voice = (NARR[0], '+4%', NARR[2])
        a = tts(text, voice)
        if prev is not None and sc != prev: t += .35
        if sc == END: t += .3
        d = len(a) / SR
        lines.append(dict(who=who, s=sc, text=text.replace('daftar dot dayakidol dot com', 'daftar.dayakidol.com'),
                          act=act, t0=round(t, 3), t1=round(t + d, 3), nosub=bool(nosub), _a=a))
        t += d + .42; prev = sc
    endAt = next(l['t0'] for l in lines if l['s'] == END) - .45
    T = round(max(lines[-1]['t1'] + 2.6, endAt + 7.5), 2)
    used = {l['who'] for l in lines} | {p['c'] for s in st['scenes'].values() for p in s.get('place', [])}
    chars = {k: {kk: vv for kk, vv in CHARS[k].items() if kk != 'voice'} for k in used if k != 'narr'}
    S = dict(ep=st['ep'], title=st['title'], sub=st['sub'], T=T, intro=INTRO, endAt=endAt, seed=st['ep']*7 + 3,
             chars=chars, scenes=st['scenes'], socialName=st.get('social'),
             lines=[{k: v for k, v in l.items() if k != '_a'} for l in lines])
    html = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Anton&family=Kaushan+Script&family=Plus+Jakarta+Sans:ital,wght@0,600;0,700;0,800;1,600&display=swap" rel="stylesheet"><link rel="stylesheet" href="cerita.css"></head>
<body><div id="v"></div><script>window.STORY={json.dumps(S, ensure_ascii=False)};</script><script src="engine.js"></script></body></html>'''
    open(f"{D}/cerita-{st['slug']}.html", 'w').write(html)
    # audio
    N = int(SR * T); vo = np.zeros(N)
    for l in lines:
        i = int(l['t0'] * SR); a = l['_a']; vo[i:i+len(a)] += a[:N-i] * (1.0 if l['who'] == 'narr' else 1.08)
    mus = musik_riang.music(T, st['key'], st['moods'], endAt, st['ep'])
    act = np.zeros(N)
    for l in lines: act[int((l['t0']-.15)*SR):int((l['t1']+.2)*SR)] = 1
    k = int(.25*SR); act = np.convolve(act, np.ones(k)/k, 'same')
    mus *= (1 - .6*act)[:, None]
    sfx = np.zeros(N)
    def put(s, t, g=1):
        i = int(t*SR)
        if 0 <= i < N: n = min(len(s), N-i); sfx[i:i+n] += s[:n]*g
    put(sfx_ding(1046, 1.0), .2, .9); put(sfx_sparkle(), .5, .6)
    prev = None
    for l in lines:
        if prev is not None and l['s'] != prev: put(WH, l['t0'] - .7, .7)
        prev = l['s']
        for a in l['act']:
            if a.startswith('phone'): put(sfx_ding(1318, .5), l['t0'] + .1, .7)
            if a == 'sparkle': put(sfx_sparkle(), l['t0'] + .2, .45)
    put(sfx_sparkle(5), endAt + .2, .8); put(sfx_ding(784, 1.2), endAt + .25, .7)
    mix = mus + (vo[:, None] + sfx[:, None]) * .9
    mix = np.clip(mix / max(1, np.max(np.abs(mix)) / .95), -1, 1)
    wav = f"{TMP}/{st['slug']}.wav"
    with wave.open(wav, 'w') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
    return dict(slug=st['slug'], T=T, endAt=endAt, wav=wav, lines=[(l['who'], l['text'], l['t0'], l['t1']) for l in lines])

if __name__ == '__main__':
    only = sys.argv[1:]
    meta = []
    for st in STORIES:
        if only and str(st['ep']) not in only: continue
        m = build(st); meta.append(m); print(m['slug'], m['T'], m['endAt'])
    json.dump(meta, open(f'{TMP}/meta.json', 'w'), ensure_ascii=False, indent=1)
