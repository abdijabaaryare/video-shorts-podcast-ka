#!/usr/bin/env bash
# Usage: ./build.sh input.mp4   ->  output/podcast_short_captions.mp4
set -euo pipefail
cd "$(dirname "$0")"; F=$1; mkdir -p output
ffmpeg -v error -y -i "$F" -ac 1 -ar 16000 asr/a16.wav
python3 prep.py
SEL=$(python3 -c "import json;print('+'.join(f'between(n,{a},{b-1})' for a,b in json.load(open('plan.json'))['keep']))")
N=$(python3 -c "import json;print(json.load(open('plan.json'))['total'])")
ffmpeg -v error -y -i "$F" -an -vf "select='$SEL',setpts=N/30/TB,scale=1080:1920:flags=lanczos,unsharp=5:5:0.35" -r 30 -c:v libx264 -preset ultrafast -crf 10 -g 30 cut.mp4
ffmpeg -v error -y -i "$F" -ar 48000 -ac 2 -c:a pcm_f32le full.wav
python3 audio.py
ffmpeg -v error -y -i voice.wav -i sfx.wav -filter_complex "[0]highpass=f=70,acompressor=threshold=-24dB:ratio=2.5:attack=8:release=120,loudnorm=I=-15:TP=-2:LRA=8,aresample=48000[v];[v][1]amix=2:normalize=0,alimiter=limit=0.84:level=0[a]" -map "[a]" -ar 48000 mix.wav
pids=(); : > l.txt
for k in 0 1 2 3; do
  python3 cap.py $((N*k/4)) $((N*(k+1)/4)) p$k.mp4 & pids+=($!); echo "file p$k.mp4" >> l.txt
done
for p in "${pids[@]}"; do wait "$p"; done
ffmpeg -v error -y -f concat -safe 0 -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart output/podcast_short_captions.mp4
