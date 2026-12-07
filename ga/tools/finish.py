#!/usr/bin/env python3
"""Sound bed + cues, captions, verse card, mix and master via the recovered engine. usage: finish.py <ep> [--voice voice.wav] [--fps 60] [--scale 1]"""
import argparse, os, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
ap=argparse.ArgumentParser(); ap.add_argument("ep"); ap.add_argument("--voice",default="voice.wav"); ap.add_argument("--fps",type=int,default=60); ap.add_argument("--scale",type=float,default=1.0); ap.add_argument("--out",default="out")
a=ap.parse_args(); ep=Path(a.ep).resolve(); out=ep/a.out; out.mkdir(exist_ok=True)
env=dict(os.environ, R3_FPS=str(a.fps), R3_SCALE=f"{a.scale:g}", P01_TL=str(ep/"timeline.json"), GA_CAP_Y=str(ga_env.CAP_Y), PYTHONPATH=str(ga_env.ENGINE/"engine3")); env.pop("R3_LEGACY",None)
def run(*cmd):
    print("$"," ".join(map(str,cmd)),flush=True); r=subprocess.run([ga_env.PY,*map(str,cmd)],cwd=ga_env.ENGINE,env=env,capture_output=True,text=True)
    print((r.stdout+r.stderr)[-1800:]); 
    if r.returncode: sys.exit(r.returncode)
run("engine3/sound3.py", ep, "timeline.json")
run("engine3/finish3.py", ep, "--tl=timeline.json", f"--voice={a.voice}", "--captions=captions.json", f"--out-dir={out}", "--clean-voice", "--shot-card", "--pic=picture3.mp4")
print(sorted(p.name for p in out.iterdir()))
