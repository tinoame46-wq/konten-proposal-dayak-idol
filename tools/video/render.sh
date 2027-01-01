#!/bin/bash
# render satu cerita: $1 = slug
S=/tmp/claude-0/s/642572721113/scratchpad; D=/home/user/planner-dayak-idol/video/cerita
T=$(python3 -c "import json;m=[x for x in json.load(open('$S/cerita/meta.json')) if x['slug']=='$1'][0];print(m['T'])")
node $S/rec.js $D/cerita-$1.html $S/cerita/v-$1.mp4 30 $T && \
ffmpeg -y -loglevel error -i $S/cerita/v-$1.mp4 -i $S/cerita/$1.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart $D/hasil/cerita-$1.mp4 && echo DONE $1
