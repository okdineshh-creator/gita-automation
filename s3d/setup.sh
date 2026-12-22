#!/bin/bash
# One-time setup in a fresh cloud workspace (about 2 minutes): venv with Blender as a Python module, sculpting code, fonts are in the repo
set -e; cd "$(dirname "$0")"; command -v ffmpeg >/dev/null || (sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg)
P=$(command -v python3.13 || true); if [ -n "$P" ]; then $P -m venv .v; else pip install -q uv --break-system-packages 2>/dev/null || true; uv venv -q --python 3.13 .v; fi
if [ -x .v/bin/pip ]; then .v/bin/pip install -q -r requirements-render.txt -r requirements-finish.txt; else uv pip install -q --python .v/bin/python -r requirements-render.txt -r requirements-finish.txt; fi
gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC engine/sdf.c -o engine/sdf.so -lm; .v/bin/python -c "import bpy;print('ready, Blender',bpy.app.version_string)"
