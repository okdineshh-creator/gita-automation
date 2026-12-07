#!/usr/bin/env python3
"""Finish an episode made with render2.py.
  finish2.py <ep> --preview            picture + captions + verse card + SFX/bed, NO voice (for Dinesh's picture review)
  finish2.py <ep> --voice voice.wav    final: voice on top, SFX ducked under every word, master -14 LUFS / -1 dBTP
The engine's finish3 burns the captions and the verse card; the audio is then replaced with our own mix."""
import argparse, json, os, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
ap = argparse.ArgumentParser(); ap.add_argument("ep"); ap.add_argument("--preview", action="store_true"); ap.add_argument("--voice", default="")
ap.add_argument("--reuse-ass", action="store_true"); ap.add_argument("--fps", type=int, default=60); ap.add_argument("--scale", type=float, default=1.0); ap.add_argument("--name", default="")
a = ap.parse_args(); ep = Path(a.ep).resolve(); out = ep / "out"; out.mkdir(exist_ok=True)
CAP_Y = os.environ.get("GA_CAP_Y", "1500")
env = dict(os.environ, R3_FPS=str(a.fps), R3_SCALE=f"{a.scale:g}", P01_TL=str(ep / "timeline.json"), GA_CAP_Y=CAP_Y, PYTHONPATH=str(ga_env.ENGINE / "engine3")); env.pop("R3_LEGACY", None)
def run(*cmd, **k):
    r = subprocess.run(list(map(str, cmd)), capture_output=True, text=True, **k)
    if r.returncode: print((r.stdout + r.stderr)[-2500:]); sys.exit(r.returncode)
    return r.stdout + r.stderr
if not (a.reuse_ass and (out / "captions3.ass").exists()):
    voice = a.voice or "voice_placeholder.wav"
    if not a.voice: run(ga_env.PY, Path(__file__).parent / "placeholder_voice.py", ep)
    run(ga_env.PY, "engine3/sound3.py", ep, "timeline.json", cwd=ga_env.ENGINE, env=env)
    print(run(ga_env.PY, "engine3/finish3.py", ep, "--tl=timeline.json", f"--voice={voice}", "--captions=captions.json", f"--out-dir={out}",
              "--clean-voice", "--shot-card", "--pic=picture3.mp4", cwd=ga_env.ENGINE, env=env)[-400:])
sfx = ep / "sfx_master.wav"
# our own single-pass burn: engine's caption file (+ optional extra lines) straight onto picture3.mp4 (one encode fewer than finish3's file)
ass = out / "captions_final.ass"; txt = (out / "captions3.ass").read_text(encoding="utf-8")
extra = ep / "captions_extra.ass"
if extra.exists(): txt = txt.rstrip("\n") + "\n" + extra.read_text(encoding="utf-8")
ass.write_text(txt, encoding="utf-8")
vid = ep / "picture3.mp4"
VF = f"ass={ass}:fontsdir={ga_env.ENGINE / 'fonts'}:shaping=complex"   # complex shaping is REQUIRED for the Sanskrit conjuncts (the subtitles= filter breaks them)
VENC = ["-vf", VF, "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p"]
name = a.name or (f"{ep.name}_PREVIEW_picture_sfx_no_voice.mp4" if not a.voice else f"{ep.name}_FINAL.mp4")
dst = out / name
if not a.voice:   # preview: SFX + bed only, lifted to a comfortable listening level
    af = "loudnorm=I=-19:TP=-2:LRA=14"
    run("ffmpeg", "-y", "-v", "error", "-i", vid, "-i", sfx, "-map", "0:v", "-map", "1:a", *VENC, "-af", af, "-ar", "48000", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", dst)
else:             # final: gentle voice chain, SFX ducked by the voice, then master
    vchain = "highpass=f=60"   # the voice file is already processed by the voice script (soft close-mic chain)
    fc = (f"[1:a]{vchain},asplit=2[v][vk];[2:a]volume=1.0[s];[s][vk]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=280[sd];"
          f"[v][sd]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1:LRA=11[m]")
    run("ffmpeg", "-y", "-v", "error", "-i", vid, "-i", ep / a.voice, "-i", sfx, "-filter_complex", fc, "-map", "0:v", "-map", "[m]", *VENC,
        "-ar", "48000", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", dst)
print("->", dst, round(dst.stat().st_size / 1e6, 1), "MB")
