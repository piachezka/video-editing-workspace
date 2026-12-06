#!/bin/bash
# usage: sheet.sh out.jpg dir n1 n2 ... (up to 12, 6 per row)
out=$1; dir=$2; shift 2; args=(); f=""; i=0; for n in "$@"; do args+=(-i $dir/$(printf %02d $n).png); f+="[$i:v]scale=360:640:force_original_aspect_ratio=increase,crop=360:640,drawbox=x=0:y=0:w=80:h=56:color=black@0.8:t=fill,drawtext=text='$(printf %02d $n)':fontcolor=yellow:fontsize=44:x=12:y=6[v$i];"; i=$((i+1)); done
while [ $i -lt 12 ]; do args+=(-f lavfi -i color=black:s=360x640:d=1); f+="[$i:v]null[v$i];"; i=$((i+1)); done
ffmpeg -v error -y "${args[@]}" -filter_complex "${f}[v0][v1][v2][v3][v4][v5]hstack=6[r1];[v6][v7][v8][v9][v10][v11]hstack=6[r2];[r1][r2]vstack=2" -frames:v 1 -q:v 3 $out
