#!/usr/bin/env bash
# midnight/script.txt -> output/midnight_4k.mp4 (2160x3840, 60 fps) + output/midnight_cover.png
set -euo pipefail
cd "$(dirname "$0")/.."; T=$PWD; export EP=midnight/
[ -d node_modules ] || npm i
W=$T/midnight/work; mkdir -p "$W" output; ln -sfn "$T/models" "$W/models"; cd "$W"
for k in 0 1 2; do python3 "$T/midnight/voice.py" $k/3 & done; wait     # v/ID.wav
python3 "$T/midnight/align.py"; cp timing.json "$T/midnight/"            # narr.wav + word times
(cd "$T"; K=.0833 node serve.js info) > shots.json
python3 "$T/midnight/audio.py"; "$T/midnight/mix.sh"                     # mix.wav
cd "$T"; ./render.sh seg-midnight "${FPS:-60}" 180                       # resumable; for a fresh start: rm -rf seg-midnight
ffmpeg -v error -y -i seg-midnight/all.mp4 -i "$W/mix.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart output/midnight_4k.mp4
node serve.js cover output/midnight_cover.png
