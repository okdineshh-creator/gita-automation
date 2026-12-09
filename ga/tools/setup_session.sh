#!/bin/bash
# Fresh cloud session setup: run from the repo root (gita-automation). Needs the ElevenLabs key at ga/tools/elevenlabs.key
# (download it from Drive borrowedlight41 GitaChannel/reports/elevenlabs.key with Composio; NEVER commit it).
set -e; cd ga
command -v uv >/dev/null || pip install --break-system-packages -q uv
uv venv --python 3.12 .venv -q && uv pip install --python .venv/bin/python -q skia-python numpy pillow soundfile scipy pyloudnorm opencv-python-headless faster-whisper "av<16"
.venv/bin/python -c "import skia, numpy, cv2; print('engine deps ok')"
command -v ffmpeg >/dev/null && echo "ffmpeg ok" || echo "NEED ffmpeg (apt-get install -y ffmpeg or a static build)"
