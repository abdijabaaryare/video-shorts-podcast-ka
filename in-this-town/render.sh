#!/bin/bash
# render.sh DIR FPS SEGFRAMES [JOBS]   env: K CRF PS EP(=midnight/)   -> DIR/all.mp4 (resumable: finished segments are kept)
cd "$(dirname "$0")"; D=$1 F=$2 G=$3 J=${4:-4}; mkdir -p $D
N=$(python3 -c "import json,math;print(math.ceil((json.load(open('${EP:-}timing.json'))['dur']+.55)*$F))")
one(){ o=$(printf '%s/s%04d' $1 $3); [ -s $o.mp4 ] && exit 0; for try in 1 2; do node serve.js render $2 $3 $4 $o.tmp.mp4 && mv $o.tmp.mp4 $o.mp4 && exit 0; done; echo "FAILED $o"; exit 1; }
export -f one
for((a=0;a<N;a+=G));do b=$((a+G));[ $b -gt $N ]&&b=$N;echo $D $F $a $b;done | xargs -P$J -L1 bash -c 'one $0 $1 $2 $3' || exit 1
(cd $D; ls s????.mp4 | sed "s/.*/file '&'/" > l.txt; ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy all.mp4); echo "DONE $N frames"; ffprobe -v error -count_packets -show_entries stream=nb_read_packets,duration,width,height -of csv $D/all.mp4
