#!/bin/bash
# Pakai: bash gabung-video.sh <video-peserta> <bingkai.png> <hasil.mp4>
# Video landscape diperkecil pas ke jendela 1008x567 (+1 px tertutup bingkai) (posisi 36,700), bingkai PNG ditaruh di atasnya.
# Video yang bukan 16:9 diberi latar hitam, tidak terpotong. Suara asli tetap dipakai.
set -e
VID="$1"; FRAME="$2"; OUT="${3:-hasil.mp4}"
ffmpeg -y -i "$VID" -loop 1 -i "$FRAME" -filter_complex \
"color=c=black:s=1080x1920:r=30[bg];\
[0:v]scale=1008:568:force_original_aspect_ratio=decrease:force_divisible_by=2,pad=1008:568:(ow-iw)/2:(oh-ih)/2:color=black,setsar=1,fps=30[v];\
[bg][v]overlay=36:700:shortest=1[b];[b][1:v]overlay=0:0:shortest=1,format=yuv420p[out]" \
-map "[out]" -map 0:a? -c:v libx264 -crf 20 -preset medium -c:a aac -b:a 192k -movflags +faststart "$OUT"
