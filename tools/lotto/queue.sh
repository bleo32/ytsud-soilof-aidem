#!/bin/bash
cd /home/claude/ytsud-soilof-aidem/tools/reel
run(){ for n in "$@"; do python3 reel_engine.py cfg_$n.json /home/claude/reel/r$n > /home/claude/reel/r$n.log 2>&1; done; }
run 017 019 021 023 025 &
run 018 020 022 024 026 &
wait
echo ALLDONE > /home/claude/reel/queue.done
