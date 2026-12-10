#!/usr/bin/env python3
"""Sound design cue sheet for s042 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Rain of light: soft glint/chime patter under every fall (denser on the other man's); "same" = bell + shimmer; BIG MOMENT on
"in them": shimmer + bloom_pad + soft boom after a still hold (tanpura + ambience only). Structure from cues_s039.py."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s042"
ga_env.setup(EP, 60, 1.0)
import render3
film, _ = render3.load_film(EP)
T = {s.name: s.t0 for s in film.shots}; D = film.duration; ends = {s.name: s.t1 for s in film.shots}
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
cues = []
def c(shot, dt, sound, gain=0.5, pan=0.0, **k): cues.append(dict(t=round(T[shot] + dt, 3), sound=sound, gain=gain, pan=pan, **k))
def amb(first, last, sound, gain, **k):
    t0 = T[first]; t1 = ends[last]
    cues.append(dict(t=round(max(0, t0 - 0.12), 3), sound=sound, gain=gain, dur=round(t1 - t0 + 0.3, 3), fade=0.25, **k))
rl = lambda shot, line, w: W[line][w] - T[shot]
cues.append(dict(t=0.0, sound="bed", gain=0.32, dur=round(D, 3), fade_in=0.4, fade_out=0.5))
amb("two falls", "house job luck", "amb_night", 0.42)
amb("picked side", "sentence", "amb_forest", 0.34); amb("i am", "i am", "amb_forest", 0.34)
amb("same", "same", "amb_night", 0.40)
amb("no one hateful", "no one dear", "amb_battlefield", 0.24)
amb("worship", "devotion", "amb_forest", 0.30)
amb("in them", "nobody", "amb_cosmic", 0.40)
amb("door", "door", "amb_palace", 0.40)
amb("not easy", "easy life", "amb_battlefield", 0.24)
amb("turn", "in you", "amb_night", 0.40)
amb("card", "card", "amb_cosmic", 0.40); amb("loop", "loop", "amb_night", 0.42)
c("two falls", 0.05, "shimmer", 0.26, 0.4); c("two falls", 0.4, "glint", 0.18, -0.4); c("two falls", 1.2, "breath_sigh", 0.2, -0.3)
c("him", 0.1, "shimmer", 0.3, 0.3); c("him", 0.5, "chime_cloud", 0.2, 0.3)
c("never you", 0.3, "heartbeat", 0.28)
c("easy", 0.1, "glint", 0.3, 0.2); c("easy", 0.5, "shimmer", 0.22, 0.2)
c("test", 0.2, "tick", 0.22); c("test", 0.5, "breath_sigh", 0.2)
c("house job luck", 0.05, "glint", 0.26); c("house job luck", rl("house job luck", "l03", 2), "glint", 0.3)
c("house job luck", rl("house job luck", "l03", 4), "shimmer", 0.32)
c("picked side", 0.0, "whoosh_deep", 0.22); c("picked side", 0.2, "footstep_dirt", 0.24, seed=1); c("picked side", 0.8, "footstep_dirt", 0.24, seed=2)
c("picked", 0.2, "drum_low", 0.24)
c("krishna", 0.1, "footstep_dirt", 0.22, 0.3, seed=3); c("krishna", 0.5, "chime_cloud", 0.28)
c("sentence", 0.2, "cloth_rustle", 0.2)
c("i am", 0.2, "shimmer", 0.22)
c("same", rl("same", "l06", 3), "bell_soft", 0.36); c("same", rl("same", "l06", 3) + 0.05, "shimmer", 0.34)
c("no one hateful", 0.3, "glint", 0.22); c("no one dear", 0.2, "cloth_rustle", 0.22, 0.3)
c("worship", 0.3, "cloth_rustle", 0.24); c("worship", 1.1, "shimmer", 0.24)
c("devotion", 0.2, "glint", 0.26)
# BIG MOMENT: "in them" (the hold before it = tanpura + ambience only)
c("in them", rl("in them", "l09", 5), "shimmer", 0.5); c("in them", rl("in them", "l09", 5) + 0.05, "bloom_pad", 0.55)
c("in them", rl("in them", "l09", 5) + 0.05, "boom_sub", 0.26); c("in them", rl("in them", "l09", 5) + 0.5, "chime_cloud", 0.3)
c("nobody", 0.3, "shimmer", 0.22)
c("door", 0.3, "glint", 0.28)
c("not easy", 0.1, "footstep_dirt", 0.24, seed=4); c("not easy", 0.7, "footstep_dirt", 0.24, seed=5); c("not easy", 1.3, "footstep_dirt", 0.22, seed=6)
c("easy life", 0.3, "heartbeat", 0.2)
c("turn", 0.3, "cloth_rustle", 0.22); c("turn", 0.8, "shimmer", 0.26)
c("in you", 0.3, "chime_cloud", 0.24)
c("card", 0.0, "boom_sub", 0.3); c("card", 0.1, "bloom_pad", 0.42); c("card", 0.5, "bell_soft", 0.36); c("card", 4.0, "chime_cloud", 0.24)
c("loop", 0.0, "swish_soft", 0.24); c("loop", 0.4, "shimmer", 0.26)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
