#!/bin/bash
# reads "n url" lines on stdin
while read n u; do [ -z "$n" ] && continue; echo -e "$n\t$u" >> frame_urls_v2.txt; curl -s -o frames_v2/$(printf %02d $n).png "$u"; done
