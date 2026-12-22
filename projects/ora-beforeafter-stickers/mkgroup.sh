#!/bin/bash
# usage: mkgroup.sh NAME A B  -> FINAL/NAME from clips/A.mp4 (+ clips/B.mp4), 1080x1920 30fps, 5s each
n=$1;a=$(printf %02d $2);b=$(printf %02d $3); [ -f FINAL/$n ] && exit 0
if [ "$a" = "$b" ]; then ffmpeg -nostdin -v error -y -i clips/$a.mp4 -vf "scale=1080:1920,fps=30" -c:v libx264 -crf 19 -pix_fmt yuv420p -an FINAL/$n
else ffmpeg -nostdin -v error -y -i clips/$a.mp4 -i clips/$b.mp4 -filter_complex "[0:v]scale=1080:1920,fps=30,trim=0:5,setpts=PTS-STARTPTS[x];[1:v]scale=1080:1920,fps=30,trim=0:5,setpts=PTS-STARTPTS[y];[x][y]concat=n=2:v=1[v]" -map "[v]" -c:v libx264 -crf 19 -pix_fmt yuv420p FINAL/$n; fi
