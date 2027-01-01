import sys,wave,json,numpy as np
sys.path.insert(0,'/tmp/claude-0/s/642572721113/scratchpad/cerita')
import gem
P=["[excited, energetic host] Klasemen sementara voting Dayak Idol Season dua! Sudah seribu dua ratus enam puluh sembilan vote masuk!",
"[excited, energetic host] Kategori Umum! Fhedro dari Sintang memimpin dengan tiga ratus delapan belas vote, disusul ketat Deri dari Sanggau dengan dua ratus delapan puluh satu vote. Tomi dari Sintang di posisi ketiga.",
"[excited, energetic host] Kategori Junior! Israel dari Sekadau di puncak dengan tiga ratus delapan vote, disusul Aurea dan Andini dari Sintang.",
"[excited, energetic host] Posisi masih bisa berubah! Cukup lima ribu rupiah per vote, dan voting dibuka sampai sebelas Februari.",
"[excited, energetic host] Dukung idolamu sekarang di dayakidol titik com!"]
ok=False
for m in ['gemini-3.8-flash-tts','gemini-3.1-flash-tts-preview','gemini-3.8-flash-lite-tts']:
    if gem.tts('\n\n'.join(P),'Zephyr','vo-raw.wav',model=m): print('model',m); ok=True; break
print(ok)
