# Konten & Proposal Dayak Idol Season 2

Semua materi Dayak Idol Season 2: planner, proposal & RAB sponsor, flyer, konten edukasi, kertas lirik, template audisi, logo, dan video TikTok/Reels.

| Folder | Isi |
|---|---|
| `index.html`, `galeri.html` | Planner & galeri konten |
| `proposal/`, `RAB-*.xlsx` | Proposal dan rencana anggaran untuk sponsor |
| `flyer/`, `flyer-jpg/` | Sumber HTML flyer dan hasil PNG/JPG, plus caption |
| `kertas-lirik/`, `template-audisi/`, `logo-wa/` | Kertas lirik A4, bingkai audisi online, logo WhatsApp |
| `video/` | Sumber HTML animasi, naskah VO, caption, dan video final (mp4) |
| `video/cerita/` | 6 video cerita animasi (`build.py` + `engine.js`) |
| `video/klasemen-voting/` | Video klasemen voting |
| `tools/` | Skrip render (Playwright + ffmpeg) dan pembuat suara Gemini TTS |
| `arsip-*` | Versi lama flyer |

Catatan:
- ZIP, audio mix sementara (`*.wav`), draf video, dan video versi lama tidak disimpan di repo.
- Skrip di `tools/` dulu dijalankan dari folder sementara, jadi beberapa path di dalamnya perlu disesuaikan.
- Suara Gemini memakai API key yang disimpan di pengaturan lingkungan (Network secrets), bukan di repo.
