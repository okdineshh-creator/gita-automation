#!/bin/bash
# render.sh sNNN : cues, sfx, picture, finish, loudness check
set -e; cd "$(dirname "$0")/.."; S=$1; E=episodes/$S
.venv/bin/python tools/build_$S.py $E --cues
D=$(python3 -c "import json;print(json.load(open('$E/timeline.json'))['duration'])")
.venv/bin/python tools/sfx.py $E/sfx_cues.json $E/sfx_master.wav --duration $D
.venv/bin/python tools/build_$S.py $E --fps 30 --jobs 2 --out $E/picture.mp4
.venv/bin/python tools/finish25.py $E --pic picture.mp4 --voice voice.wav --name $S.mp4
ls -la $E/out/
ffmpeg -hide_banner -i $E/out/$S.mp4 -af volumedetect -f null - 2>&1 | grep -E "mean_volume|max_volume"
ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate:format=duration -of compact $E/out/$S.mp4
echo DONE $S
