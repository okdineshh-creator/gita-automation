#!/bin/bash
# render.sh EPISODE W H SAMPLES RANGES SLICES : renders on GitHub (free, public repo). Example: s3d/render.sh moon 1080 1920 8 0-1440 40
# RANGES are frame numbers at 30 fps, e.g. 0-525,705-840. Pushes the current files to branch render-3d; that push starts the job. Posts nothing.
set -e; cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"; T=$(mktemp -d); git worktree add -q --detach "$T" HEAD; mkdir -p "$T/s3d"; cp -r s3d/engine s3d/"$1" s3d/requirements-render.txt "$T/s3d/"; mkdir -p "$T/.github/workflows"; cp .github/workflows/render3d.yml "$T/.github/workflows/"; rm -rf "$T"/s3d/*/__pycache__ "$T"/s3d/engine/*.so "$T/s3d/$1"/*.wav
echo "$1 $2 $3 $4 $5 $6" > "$T/s3d/job.txt"; cd "$T"; git add -A s3d .github; git commit -qm "render3d $*" --allow-empty; git push -qf origin HEAD:render-3d; H=$(git rev-parse --short HEAD); cd - >/dev/null; git worktree remove --force "$T"; echo "pushed $H; watch: s3d/fetch.sh status"
