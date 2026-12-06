#!/bin/bash
# merge chained clip pairs into deliver/clips
cd "$(dirname "$0")"; mkdir -p deliver/clips; rm -f deliver/clips/*.mp4
m(){ ffmpeg -nostdin -v error -y -i clips/c$(printf %02d $2).mp4 -i clips/c$(printf %02d $3).mp4 -filter_complex "[0:v]fps=24,scale=1080:1920,setsar=1[a];[1:v]fps=24,scale=1080:1920,setsar=1[b];[a][b]concat=n=2:v=1[o]" -map "[o]" -c:v libx264 -crf 18 -pix_fmt yuv420p -an deliver/clips/$1.mp4; }
m HOOK1_H1-0_to_B00 0 1; m HOOK2_H2-0_to_B00 2 3; m HOOK3_H3-0_to_B00 4 5
n=1; for s in 10 12 14 16 18 20 22 24 26 28; do f=$((s-10)); printf -v name "BODY%02d_B%02d_to_B%02d" $n $f $((f+2)); m $name $s $((s+1)); n=$((n+1)); done
ls deliver/clips
