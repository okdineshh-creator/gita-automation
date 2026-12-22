#!/bin/bash
# fetch.sh status            -> newest render job and how many slices are done
# fetch.sh OUT.mp4 [RUN_ID]  -> downloads the finished slices and joins them (artifacts live 3 days)
R=okdineshh-creator/gita-automation; ID=${2:-$(gh api "repos/$R/actions/runs?branch=render-3d&per_page=1" -q '.workflow_runs[0].id')}
gh api "repos/$R/actions/runs/$ID/jobs?per_page=100" -q '[.jobs[]|(.status+"/"+(.conclusion//"-"))]|group_by(.)|map({(.[0]):length})|add' | sed "s/^/run $ID /"
[ "$1" = status ] && exit 0
set -e; D=$(mktemp -d); gh api "repos/$R/actions/runs/$ID/artifacts?per_page=100" -q '.artifacts[]|[.name,.id]|@tsv' | while read -r n i; do gh api "repos/$R/actions/artifacts/$i/zip" > "$D/$n.zip"; unzip -qo "$D/$n.zip" -d "$D"; done
ls "$D"/s*.mp4 | sort | sed "s/^/file '/;s/$/'/" > "$D/list.txt"; ffmpeg -v error -y -f concat -safe 0 -i "$D/list.txt" -c copy "$1"; ffprobe -v error -count_packets -show_entries stream=width,height,nb_read_packets -of csv=p=0 "$1"; rm -rf "$D"
