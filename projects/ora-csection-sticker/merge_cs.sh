#!/bin/bash
# Merge 66 Kling clips into 33 deliverable files (3 hooks + 30 body pairs)
cd "$(dirname "$0")"; mkdir -p deliver/clips
m(){ out=$1; shift; args=(); f=""; n=0; for c in "$@"; do args+=(-i clips/c$c.mp4); f+="[$n:v]"; n=$((n+1)); done
  ffmpeg -v error -y "${args[@]}" -filter_complex "${f}concat=n=$n:v=1:a=0[v]" -map "[v]" -c:v libx264 -crf 17 -preset fast -pix_fmt yuv420p -an "deliver/clips/$out.mp4"; }
m HOOK1_H1-0_to_B00 00 01
m HOOK2_H2-0_to_B00 02 03
m HOOK3_H3-0_to_B00 04 05
for j in $(seq 0 29); do a=$((6+2*j)); b=$((a+1)); s=$(printf %02d $((2*j))); e=$(printf %02d $((2*j+2)))
  m "BODY$(printf %02d $((j+1)))_B${s}_to_B${e}" $(printf %02d $a) $(printf %02d $b); done
ls deliver/clips | wc -l
