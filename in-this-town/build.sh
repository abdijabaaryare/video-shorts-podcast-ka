#!/usr/bin/env bash
# script.txt -> output/in_this_town_4k.mp4 (2160x3840, 60 fps). Eeg README.md.
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p v v2x seg output
[ -d node_modules ] || npm i
VOICE=${VOICE:-14} FPS=${FPS:-60}        # Kokoro am_fenrir
python3 -c "import tts;tts.check()"
for k in 0 1 2 3; do python3 say.py $k $VOICE & done; wait
python3 align.py                         # narr.wav + timing.json
# codka "2x": si gaabis ah u duub, kaddib PITCH jeer u dedeji. Dhererka khad kasta isma beddelo.
export PITCH=${PITCH:-1.62}
for k in 0 1 2 3; do python3 voice2x.py $PITCH v2x $k/4 & done; wait
ffmpeg -v error -y -i v/L31.wav -af "rubberband=pitch=$PITCH:formant=shifted:pitchq=quality:transients=crisp" -ar 48000 v2x/L31.wav
python3 carrier.py                       # khadadka gaagaaban ee mugdiga ah
python3 swap.py v2x narr2x.wav           # narr2x.wav + hubinta waqtiga erayada
K=.1 node serve.js info > shots.json
NARR=narr2x.wav python3 audio.py                         # voice48.wav + bed.wav
ffmpeg -v error -y -i voice48.wav -af "highpass=f=110,equalizer=f=260:t=q:w=1:g=1.5,equalizer=f=3600:t=q:w=1:g=1,acompressor=threshold=-22dB:ratio=3:attack=6:release=110,loudnorm=I=-14:TP=-2:LRA=7,aresample=48000,pan=stereo|c0=c0|c1=c0" v2.wav
ffmpeg -v error -y -i v2.wav -i bed.wav -filter_complex "[1]equalizer=f=2600:t=q:w=1.2:g=-3[b];[0][b]amix=2:normalize=0:duration=longest,alimiter=limit=0.86:level=0[a]" -map "[a]" -ar 48000 mix.wav
./render.sh seg $FPS 240                 # qaybihii dhammaaday lama soo celiyo; bilow cusub: rm -rf seg
ffmpeg -v error -y -i seg/all.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart output/in_this_town_4k.mp4
node serve.js cover output/cover.png
