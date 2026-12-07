#!/usr/bin/env python3
"""TEST ONLY: beeps at the draft word times so the mix/caption stage can be checked before the real voice exists."""
import json, sys, numpy as np, soundfile as sf
from pathlib import Path
ep=Path(sys.argv[1]); tl=json.loads((ep/"timeline.json").read_text(encoding="utf-8")); SR=48000
v=np.zeros(int(round(tl["duration"]*SR)),dtype=np.float32)
for l in tl["lines"]:
    f0={"N":150,"arjuna":190,"krishna":120}.get(l["who"],150)
    for w in l["words"]:
        a,b=int(w["start"]*SR),int(w["end"]*SR); t=np.arange(b-a)/SR
        v[a:b]+=(0.2*np.sin(2*np.pi*f0*t)*np.hanning(b-a)).astype(np.float32)
sf.write(str(ep/"voice_placeholder.wav"),v,SR,subtype="PCM_16"); print("placeholder voice written (NOT for release)")
