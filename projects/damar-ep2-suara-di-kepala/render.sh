#!/bin/bash
# render semua potongan lalu gabung: bash render.sh [jumlah proses] [fps]
P=${1:-4}; export FPS=${2:-30}; J=30; mkdir -p build/p; N=$(python3 -c "import json;print(round(json.load(open('build/www/tl.json'))['dur']*$FPS))")
node run.mjs still 0 >/dev/null; export NOBUILD=1; C=$(( (N+J-1)/J ))
for i in $(seq 0 $((J-1))); do a=$((i*C)); b=$((a+C)); [ $b -gt $N ] && b=$N; [ $a -lt $N ] && f=$(printf build/p/%02d.mp4 $i) && [ ! -f $f ] && echo $a $b $f; done | xargs -P $P -L 1 node run.mjs render
ls build/p/??.mp4 | sed "s#build/p/#file '#;s#\$#'#" > build/p/l.txt; ffmpeg -v error -y -f concat -safe 0 -i build/p/l.txt -i build/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart -shortest build/final.mp4 && echo SELESAI $N
