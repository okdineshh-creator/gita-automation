#!/usr/bin/env python3
"""After render2: vertically flip every segment whose shot name starts with FLIP (the upside-down man), then re-join picture3.mp4.
usage: flip_s901.py episodes/s901 [fps] [scale]"""
import json, sys, subprocess
from pathlib import Path
ep = Path(sys.argv[1]); fps = sys.argv[2] if len(sys.argv) > 2 else "60"; sc = sys.argv[3] if len(sys.argv) > 3 else "1"
seg = ep / f"shots2_{fps}_{sc}"; names = [s["name"] for s in json.loads((ep/"shots.json").read_text())["shots"]]
files = [l.split("'")[1] for l in (seg/"list.txt").read_text().splitlines() if l.strip()]
out = []
for i, f in enumerate(files):
    if names[i].startswith("FLIP"):
        dst = seg / ("FLIPPED_" + f)
        if not dst.exists():
            subprocess.run(["ffmpeg","-y","-v","error","-i",str(seg/f),"-vf","vflip","-c:v","libx264","-preset","veryfast","-crf","14","-pix_fmt","yuv420p",str(dst)], check=True)
        out.append(dst.name)
    else: out.append(f)
(seg/"list_flip.txt").write_text("".join(f"file '{o}'\n" for o in out))
subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",str(seg/"list_flip.txt"),"-c","copy",str(ep/"picture3.mp4")], check=True)
print("flipped", sum(n.startswith("FLIP") for n in names), "shots ->", ep/"picture3.mp4")
