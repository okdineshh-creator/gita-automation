#!/usr/bin/env python3
"""Final check of a finished story Short. Exit 1 = hold it. usage: qc_story.py episodes/sNNN"""
import difflib, json, re, subprocess, sys
from pathlib import Path
ep = Path(sys.argv[1]); mp4 = ep / "out" / f"{ep.name}_post.mp4"; bad = []
D = json.loads((ep / "timeline.json").read_text())["duration"]
p = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(mp4)], capture_output=True, text=True).stdout or "{}")
v = next((s for s in p.get("streams", []) if s["codec_type"] == "video"), {}); dur = float(p.get("format", {}).get("duration", 0))
if (v.get("width"), v.get("height")) != (1080, 1920): bad.append(f"size {v.get('width')}x{v.get('height')}")
if abs(dur - D) > 1: bad.append(f"length {dur:.1f}s, expected {D:.1f}s")
if dur > 60: bad.append("longer than 60 s")
def ff(*a): return subprocess.run(["ffmpeg", "-hide_banner", "-i", *a, "-f", "null", "-"], capture_output=True, text=True).stderr
m = re.search(r"mean_volume: (-?[\d.]+)", ff(str(ep / "voice.wav"), "-af", "volumedetect"))
if not m or float(m[1]) < -35: bad.append("voice is silent")
black = sum(float(x) for x in re.findall(r"black_duration:([\d.]+)", ff(str(mp4), "-vf", "blackdetect=d=0.6:pix_th=0.03", "-an")))
if black > 1.5: bad.append(f"{black:.1f}s of black picture")
from faster_whisper import WhisperModel
norm = lambda s: re.sub(r"[^a-z ]", " ", s.lower()).split()
said = " ".join(s.text for s in WhisperModel("base.en", device="cpu", compute_type="int8").transcribe(str(mp4), language="en")[0])
want = " ".join(l["text"] for l in json.loads((ep / "script.json").read_text(encoding="utf-8"))["lines"])
r = difflib.SequenceMatcher(None, norm(want), norm(said)).ratio()
if r < 0.75: bad.append(f"only {r:.0%} of the words are heard in the finished video")
print(ep.name, f"words heard {r:.0%}", "| QC", "PASS" if not bad else "FAIL: " + "; ".join(bad)); sys.exit(1 if bad else 0)
