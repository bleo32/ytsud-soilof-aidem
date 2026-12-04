#!/bin/bash
# uso: dl.sh <cartella post> <url1> ... <url5>  -> slide-02..06.jpg
d=/home/claude/ytsud-soilof-aidem/posts/$1; shift; i=2
for u in "$@"; do curl -s -o "$d/slide-0$i.jpg" "$u"; i=$((i+1)); done
file $d/slide-0[2-6].jpg | grep -c "1080x1350"
