#!/bin/bash
# Renders episodes in order as soon as each one is READY. usage: tools/render_queue.sh s003 s004 ...
cd "$(dirname "$0")/.."
for E in "$@"; do
  while [ ! -f episodes/$E/READY ]; do sleep 30; done
  [ -f episodes/$E/DONE ] && continue
  echo "$(date +%H:%M) start $E" >> render_queue.log
  if tools/finish_ep.sh $E; then echo "$(date +%H:%M) done $E" >> render_queue.log; else echo "$(date +%H:%M) FAILED $E" >> render_queue.log; fi
done
