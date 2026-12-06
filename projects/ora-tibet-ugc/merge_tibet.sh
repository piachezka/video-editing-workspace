#!/bin/bash
# usage: cat OUT in1 in2 [in3]  (re-encode, keep audio)
cat2(){ out=$1; shift; n=$#; args=""; f=""; i=0; for c in "$@"; do args="$args -i clips/$c.mp4"; f="$f[$i:v]fps=24,scale=1080:1920,setsar=1[v$i];"; i=$((i+1)); done
  cc=""; for k in $(seq 0 $((n-1))); do cc="$cc[v$k][$k:a]"; done
  ffmpeg -nostdin -v error -y $args -filter_complex "$f${cc}concat=n=$n:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k deliver/clips/$out.mp4; }
one(){ ffmpeg -nostdin -v error -y -i clips/$2.mp4 -vf fps=24,scale=1080:1920,setsar=1 -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k deliver/clips/$1.mp4; }
cat2 HOOK1 H1a H1b; cat2 HOOK2 H2a H2b; cat2 HOOK3 H3a H3b
cat2 C22 C22a C22b; cat2 C30-31 C30a C30b C31
for c in C01 C02 C03 C04 C05 C06 C07 C08 C09 C10 C11 C12A C12B C13 C14 C15 C16 C17 C18 C19 C20 C21 C23 C24 C25 C26 C27 C28 C29 C32 C33; do one $c $c; done
