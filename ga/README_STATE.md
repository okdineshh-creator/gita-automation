# Gita Automation — working state, 7 Dec 2026 ~16:30 IST (v2 pipeline)
- engine/  = recovered PREVIEW4 engine (compiled; needs Python 3.12, skia-python, numpy, pillow, soundfile, scipy, pyloudnorm, opencv-python-headless, ffmpeg)
- tools/   = v2 pipeline: build_s001.py (shot plan -> shots.json + fx.json), fx.py (premium finish pass), render2.py (shot-by-shot, cached),
             captions_s001.py, sfx.py + cues_s001.py (sound), finish2.py (preview or final mix), quick.py (test stills). Old v1 files kept (render_shots.py, finish.py, build_s001_v1.py).
- episodes/s001/ = Short #1 v2 (overthinking, Gita 6.35): script.json, timeline.json (DRAFT timing), shots.json, fx.json, captions.json, sfx_cues.json
- docs/SHORT_RECIPE_V2.md = how every Short is made from now on (read this first). docs/ENGINE_NOTES.md = engine cheat sheet.
Run order: build_sNNN.py -> render2.py --stills (check) -> render2.py -> check_picture.py -> captions_sNNN.py -> cues_sNNN.py -> finish2.py --preview | --voice voice.wav
Rebuild: uv venv --python 3.12 .venv; uv pip install skia-python numpy pillow soundfile scipy pyloudnorm opencv-python-headless
