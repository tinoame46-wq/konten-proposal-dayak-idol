# Membuat suara Gemini per tokoh dalam satu permintaan (hemat kuota), lalu memotong per kalimat.
import os, sys, json, hashlib, subprocess, wave, re
import numpy as np
from collections import OrderedDict
TMP = '/tmp/claude-0/s/642572721113/scratchpad/cerita'
sys.path.insert(0, TMP)
import gem
from stt import stt
from gemvoice import VOICE, spoken, tag_for
from cerita_data import STORIES
MODELS = sys.argv[1].split(',') if len(sys.argv) > 1 else ['gemini-3.1-flash-tts-preview', 'gemini-3.8-flash-lite-tts']
groups = OrderedDict()
for st in STORIES:
    for ln in st['lines']:
        who, sc, text, act = ln[:4]
        say = spoken(text); v = VOICE[who]; tag = tag_for(who, sc, text, act)
        h = hashlib.md5((say + v + tag).encode()).hexdigest()[:12]
        if os.path.exists(f'{TMP}/gemtts/{h}.wav'): continue
        groups.setdefault(v, []).append(dict(h=h, say=say, tag=tag, who=who))
jobs = []
for v, items in groups.items():
    for i in range(0, len(items), 9): jobs.append((v, items[i:i+9]))
print('permintaan yang dibutuhkan:', len(jobs), [(v, len(it)) for v, it in jobs], flush=True)

def load(p):
    with wave.open(p) as w: return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768, w.getframerate()

def split(a, sr, items):
    n = len(items); fr = int(sr * .02)
    e = np.array([np.sqrt(np.mean(a[i:i+fr]**2)) for i in range(0, len(a) - fr, fr)])
    sil = e < max(.01, np.percentile(e, 60) * .12)
    runs = []; i = 0
    while i < len(sil):
        if sil[i]:
            j = i
            while j < len(sil) and sil[j]: j += 1
            runs.append((i, j)); i = j
        else: i += 1
    voiced = np.where(~sil)[0]; s0, s1 = voiced[0], voiced[-1]
    inner = [(i, j) for i, j in runs if i > s0 and j < s1 and j - i >= 10]
    w = np.array([len(x['say']) for x in items], float); cum = np.cumsum(w)[:-1] / w.sum()
    exp = s0 + cum * (s1 - s0)
    # DP: pilih n-1 jeda berurutan, skor = panjang jeda - penalti jarak dari posisi perkiraan
    m = len(inner)
    if m < n - 1: return None
    NEG = -1e9; S = np.full((n, m), NEG); P = np.zeros((n, m), int)
    for k in range(1, n):
        for c in range(m):
            mid = (inner[c][0] + inner[c][1]) / 2
            sc = (inner[c][1] - inner[c][0]) - .08 * abs(mid - exp[k-1])
            if k == 1: S[k, c] = sc
            else:
                best = NEG
                for pc in range(c):
                    if S[k-1, pc] + sc > best: best = S[k-1, pc] + sc; P[k, c] = pc
                S[k, c] = best
    c = int(np.argmax(S[n-1])); cuts = []
    for k in range(n-1, 0, -1): cuts.append(inner[c]); c = P[k, c]
    cuts = cuts[::-1]
    bounds = [s0] + [x for cc in cuts for x in cc] + [s1 + 1]
    return [(bounds[2*k] * fr, bounds[2*k+1] * fr) for k in range(n)]

for v, items in jobs:
    prompt = '\n\n'.join(f"[{it['tag']}] {it['say']}" for it in items)
    raw = f'{TMP}/gemtts/batch-{v}-{items[0]["h"]}.wav'
    ok = os.path.exists(raw)
    for m in ([] if ok else MODELS):
        if gem.tts(prompt, v, raw, model=m): ok = True; print(v, 'model', m, flush=True); break
    if not ok: print('GAGAL (kuota habis?)', v, flush=True); continue
    a, sr = load(raw); segs = split(a, sr, items)
    if segs is None: print('  tidak bisa dipotong', v); continue
    for it, (s, e) in zip(items, segs):
        seg = f'{TMP}/gemtts/{it["h"]}-seg.wav'
        with wave.open(seg, 'w') as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a[max(0, s - int(sr*.03)):e + int(sr*.05)] * 32767).astype(np.int16).tobytes())
        heard = ''
        print(f'  {it["who"]:7s} {(e-s)/sr:4.1f}s chars={len(it["say"])} | {it["say"][:60]}', flush=True)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', seg, '-af', 'loudnorm=I=-18:TP=-2', '-ar', '48000', '-ac', '1',
                        f'{TMP}/gemtts/{it["h"]}.wav'], check=True)
        open(f'{TMP}/gemtts/{it["h"]}.wav.heard', 'w').write(heard)
