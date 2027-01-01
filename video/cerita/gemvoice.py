# Suara Gemini TTS (mesin yang sama dengan Google AI Studio) untuk tiap baris cerita.
import os, sys, re, hashlib, subprocess, difflib, wave
import numpy as np
TMP = '/tmp/claude-0/s/642572721113/scratchpad/cerita'
sys.path.insert(0, TMP)
from gem import tts as gem_tts
from stt import stt
os.makedirs(TMP + '/gemtts', exist_ok=True)
SR = 48000
VOICE = {'narr': 'Charon', 'dio': 'Puck', 'kevin': 'Puck', 'beni': 'Puck', 'aris': 'Achird', 'yogi': 'Orus', 'roni': 'Fenrir',
         'rina': 'Kore', 'sinta': 'Zephyr', 'maya': 'Aoede', 'ibu': 'Sulafat', 'lala': 'Leda', 'om': 'Algenib', 'herman': 'Algenib',
         'nenek': 'Vindemiatrix'}
TAG = {'narr': 'warm, gentle storyteller', 'lala': 'cheerful little girl voice, playful', 'nenek': 'elderly woman, slow, warm and gentle',
       'om': 'older man, deep and friendly', 'herman': 'older man, deep and friendly', 'ibu': 'gentle, loving mother',
       'rina': 'excited young woman', 'sinta': 'excited young woman', 'maya': 'expressive young woman'}
R = [('Season 2', 'Season dua'), ('Gelombang 2', 'Gelombang dua'), ('3 Januari 2027', 'tiga Januari dua ribu dua puluh tujuh'),
     ('17 sampai 35', 'tujuh belas sampai tiga puluh lima'), ('7 sampai 16', 'tujuh sampai enam belas'),
     ('daftar dot dayakidol dot com', 'daftar titik dayakidol titik com'), ('HP', 'ha pe')]
def spoken(t):
    for a, b in R: t = t.replace(a, b)
    return t
def tag_for(who, sc, text, act):
    if sc == 'end': return 'excited, energetic and warm announcer'
    if 'q' in act: return 'hesitant and unsure'
    if text.startswith('Hei, anak-anak'): return 'annoyed scolding, older man'
    if 'lupa liriknya' in text: return 'panicked, nervous'
    if 'tidak cocok' in text: return 'sad, quiet, discouraged'
    return TAG.get(who, 'cheerful, natural young man')
norm = lambda s: re.sub(r'[^a-z ]', '', s.lower().replace('-', ' ')).split()
def line(who, sc, text, act):
    say = spoken(text); v = VOICE[who]; tag = tag_for(who, sc, text, act)
    h = hashlib.md5((say + v + tag).encode()).hexdigest()[:12]
    wav = f'{TMP}/gemtts/{h}.wav'
    if not os.path.exists(wav):
        best = None
        for attempt in range(3):
            raw = f'{TMP}/gemtts/{h}-raw{attempt}.wav'
            if not gem_tts(f'[{tag}] {say}', v, raw): continue
            heard = stt(raw)
            score = max(difflib.SequenceMatcher(None, norm(x), norm(heard)).ratio() for x in (say, text.replace('dot', '.'), text))
            score = max(score, difflib.SequenceMatcher(None, norm(say), norm(spoken(heard.replace('17', 'tujuh belas').replace('35', 'tiga puluh lima').replace('16', 'enam belas').replace(' 7 ', ' tujuh ').replace('2027', 'dua ribu dua puluh tujuh').replace(' 3 ', ' tiga ').replace(' 2', ' dua')))).ratio())
            print(f'  {who:7s} {score:.2f} | {heard[:90]}', flush=True)
            if best is None or score > best[0]: best = (score, raw)
            if score >= .8: break
        if best is None: raise SystemExit('Gagal membuat suara: ' + text)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', best[1], '-af',
                        'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-18:TP=-2',
                        '-ar', str(SR), '-ac', '1', wav], check=True)
        open(wav + '.score', 'w').write(f'{best[0]:.2f}')
    with wave.open(wav) as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
