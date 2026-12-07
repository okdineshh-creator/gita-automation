#!/bin/bash
# Renders episodes in order as soon as each is READY; a run that hangs > 75 min is killed and retried once.
cd "$(dirname "$0")/.."
run() { timeout -k 30 4500 tools/finish_ep.sh $1; local r=$?; pkill -f "render2.py episodes/$1"; return $r; }
for E in "$@"; do
  while [ ! -f episodes/$E/READY ]; do sleep 30; done
  [ -f episodes/$E/DONE ] && continue
  echo "$(date +%H:%M) start $E" >> render_queue.log
  if run $E || run $E; then echo "$(date +%H:%M) done $E" >> render_queue.log; else echo "$(date +%H:%M) FAILED $E" >> render_queue.log; fi
done
