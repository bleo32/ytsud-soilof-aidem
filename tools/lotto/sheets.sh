#!/bin/bash
# sheets.sh 017 018 ... -> /home/claude/reel/s<num>.jpg
for n in "$@"; do
  ts=$(python3 - "$n" <<'PY'
import re,sys
n=sys.argv[1]; ts=[]
for l in open(f'/home/claude/reel/r{n}.log'):
    m=re.match(r'\s*(\w+)\s+([\d.]+)-\s*([\d.]+)s',l)
    if m:
        a,b=float(m.group(2)),float(m.group(3)); ts+= [round(a+0.5,2), round((a+b)/2,2), round(b-0.25,2)]
print(' '.join(map(str,ts)))
PY
)
  python3 /home/claude/ytsud-soilof-aidem/tools/lotto/sheet.py /home/claude/reel/r$n.mp4 /home/claude/reel/s$n.jpg $ts
done
