#!/bin/bash
# usage: dlc.sh < "n url" lines -> clips/NN.mp4, appends clip_urls.txt
while read n u; do [ -z "$n" ] && continue; echo -e "$n\t$u" >> clip_urls.txt; curl -sf -o clips/$(printf %02d $n).mp4 "$u" || echo "FAIL $n"; done
