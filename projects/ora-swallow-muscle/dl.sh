#!/bin/bash
# usage: echo "n url" | ./dl.sh
cd "$(dirname "$0")"
while read n u; do [ -z "$n" ] && continue; echo -e "$n\t$u" >> clip_urls.txt; curl -sf -o clips/$(printf %02d $n).mp4 "$u" || echo "FAIL $n"; done
