#!/bin/bash
# cek akhir: bash cek.sh video.mp4 lembar.jpg
f=$1; ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration -of csv=p=0 "$f"
(ffmpeg -hide_banner -i "$f" -vf "scale=270:-1,blackdetect=d=0.1:pix_th=0.08,freezedetect=n=0.0005:d=0.5" -an -f null - 2>&1 | grep -E "black_start|freeze_(start|dur)" | cut -c1-120) &
(ffmpeg -hide_banner -i "$f" -vn -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E "I:|Peak:") &
(ffmpeg -v error -y -i "$f" -vf "fps=1/2,scale=200:-1,tile=10x4:padding=3" -frames:v 1 "$2") & wait
