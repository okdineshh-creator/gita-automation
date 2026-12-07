#!/usr/bin/env python3
"""Independent check of a finished picture: black frames, frozen frames, and jumps that are not at a planned cut."""
import json, subprocess, sys, numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
ep=Path(sys.argv[1]).resolve(); vid=Path(sys.argv[2]) if len(sys.argv)>2 else ep/"picture3.mp4"; fps=int(sys.argv[3]) if len(sys.argv)>3 else 60
ga_env.setup(ep,fps,1.0); import render3
film,_=render3.load_film(ep); cuts={int(round(s.t0*fps)) for s in film.shots}
W,H=135,240
raw=subprocess.run(["ffmpeg","-v","error","-i",str(vid),"-vf",f"scale={W}:{H}","-f","rawvideo","-pix_fmt","gray","-"],capture_output=True,check=True).stdout
f=np.frombuffer(raw,np.uint8).reshape(-1,H,W).astype(np.int16); n=len(f)
d=np.abs(f[1:]-f[:-1]).mean((1,2)); lum=f.mean((1,2))
black=[int(i) for i in np.where(lum<3)[0]]
med=np.median(d)+1e-6
pops=[(int(i+1), round(float(d[i]),2)) for i in np.where((d>10*med)&(d>4.0))[0] if (i+1) not in cuts]
frozen=[int(i+1) for i in np.where(d<1e-6)[0]]
weak_cuts=[c for c in sorted(cuts) if 0<c<n and d[c-1]<3.0]
exp=int(round(film.duration*fps))
loop=float(np.abs(f[-1]-f[0]).mean())
res=dict(frames=n, expected=exp, black=black[:10], pops=pops[:10], frozen=len(frozen), weak_cuts=weak_cuts, loop_diff=round(loop,2), shots=len(film.shots))
print(json.dumps(res)); (ep/"check_picture.json").write_text(json.dumps(res,indent=1))
