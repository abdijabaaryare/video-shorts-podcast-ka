#!/bin/bash
# voice48.wav + bed.wav (cwd) -> mix.wav
VC="highpass=f=90,equalizer=f=200:t=q:w=1:g=-2,treble=g=3.5:f=1500,treble=g=-4:f=6500,acompressor=threshold=-22dB:ratio=3:attack=6:release=110,loudnorm=I=-14:TP=-2:LRA=7,aresample=48000,pan=stereo|c0=c0|c1=c0"
ffmpeg -v error -nostdin -y -i voice48.wav -i bed.wav -filter_complex "[0]$VC[v];[1]equalizer=f=2600:t=q:w=1.2:g=-3[b];[v][b]amix=inputs=2:normalize=0,alimiter=limit=0.86:level=0[o]" -map '[o]' -ar 48000 mix.wav
ffmpeg -hide_banner -nostdin -i mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:|LRA:" | tail -4
