#!/usr/bin/env bash
# script.txt -> output/map_story_4k.mp4 (2160x3840, 30 fps). Eeg README.md.
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p v seg output
[ -d node_modules ] || npm i
VOICE=${VOICE:-16}                       # Kokoro am_michael
for k in 0 1 2 3; do python3 say.py $k $VOICE & done; wait
python3 count.py                         # tirinta "Three. Two. One." oo gaabis ah
python3 align.py                         # narr.wav + timing.json
K=.25 node serve.js info > shots.json
python3 audio.py                         # voice48.wav + bed.wav
ffmpeg -v error -y -i voice48.wav -af "highpass=f=75,equalizer=f=3200:t=q:w=1:g=2.5,acompressor=threshold=-22dB:ratio=3:attack=6:release=110,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000,pan=stereo|c0=c0|c1=c0" v2.wav
ffmpeg -v error -y -i v2.wav -i bed.wav -filter_complex "[0][1]amix=2:normalize=0:duration=first,alimiter=limit=0.86:level=0[a]" -map "[a]" -ar 48000 mix.wav
N=$(python3 -c "import json;print(int(json.load(open('timing.json'))['dur']*30))"); rm -f seg/*
for ((i=0;i<N;i+=180)); do e=$((i+180)); [ $e -gt $N ] && e=$N; echo $i $e; done |
  xargs -P4 -L1 bash -c 'node serve.js render 30 $0 $1 $(printf seg/%05d.mp4 $0)'
for f in seg/*.mp4; do echo "file $f"; done > l.txt
ffmpeg -v error -y -f concat -safe 0 -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart output/map_story_4k.mp4
