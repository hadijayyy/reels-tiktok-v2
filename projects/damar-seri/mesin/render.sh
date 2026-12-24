#!/bin/bash
# render semua potongan lalu gabung: bash mesin/render.sh ep03 [jumlah proses] [fps]
cd "$(dirname "$0")/.."; export EP=$1 FPS=${3:-60}; P=${2:-4}; J=30; B=build/$EP; mkdir -p $B/p; N=$(python3 -c "import json;print(round(json.load(open('$B/tl.json'))['dur']*$FPS))")
node mesin/run.mjs still 0 >/dev/null; export NOBUILD=1; C=$(( (N+J-1)/J ))
for i in $(seq 0 $((J-1))); do a=$((i*C)); b=$((a+C)); [ $b -gt $N ] && b=$N; f=$(printf $B/p/%02d.mp4 $i); [ $a -lt $N ] && [ ! -f $f ] && echo $a $b $f; done | xargs -P $P -L 1 node mesin/run.mjs render
ls $B/p/??.mp4 | sed "s#$B/p/#file '#;s#\$#'#" > $B/p/l.txt; ffmpeg -v error -y -f concat -safe 0 -i $B/p/l.txt -i $B/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart -shortest $B/final.mp4 && echo SELESAI $N
