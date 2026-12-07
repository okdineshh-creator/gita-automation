#!/bin/bash
# Full render + finish + post encode for one episode. usage: tools/finish_ep.sh sNNN
set -e
cd "$(dirname "$0")/.."; E=$1; EP=episodes/$E; PY=.venv/bin/python
[ -f tools/build_$E.py ] && $PY tools/build_$E.py && $PY tools/card_fix.py $E
$PY tools/render2.py $EP >> $EP/render_full.log 2>&1
$PY tools/check_picture.py $EP > $EP/check.txt 2>&1 || true
$PY tools/cues_$E.py > $EP/cues.log 2>&1
$PY tools/finish2.py $EP --voice voice.wav > $EP/finish.log 2>&1
F=$EP/out/${E}_FINAL.mp4
ffmpeg -y -v error -i $F -c:v libx264 -preset medium -crf 19 -maxrate 10M -bufsize 20M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart $EP/out/${E}_post.mp4
ffmpeg -y -v error -i $F -vf "fps=1/4.5,scale=270:480,tile=7x2" -frames:v 1 $EP/out/${E}_sheet.jpg
ffprobe -v error -show_entries format=duration,size -of csv=p=0 $EP/out/${E}_post.mp4 > $EP/out/post_probe.txt
ffmpeg -v info -i $F -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2 > $EP/out/loudness.txt
touch $EP/DONE
