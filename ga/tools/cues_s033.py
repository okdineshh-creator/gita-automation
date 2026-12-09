#!/usr/bin/env python3
"""Sound design cue sheet for s033 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Leaf of light: glint/shimmer; fist closing: hand_clench; the BIG MOMENT on "accept": shimmer + bloom_pad (+ soft boom),
with only the tanpura in the 1 s hold before it."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s033"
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
amb("palm", "hide it", "amb_palace", 0.42)
amb("now hear", "fruit water", "amb_forest", 0.48)
amb("that offering", "that offering", "amb_cosmic", 0.40)
amb("water", "walk in", "amb_battlefield", 0.26)
amb("card", "card", "amb_cosmic", 0.40); amb("loop", "loop", "amb_palace", 0.42)
# hook: the leaf glints, the fingers close on "envelope"
FC1 = rl("palm", "l01", 6) + 0.3
c("palm", 0.05, "glint", 0.32, 0.1); c("palm", FC1, "hand_clench", 0.36); c("palm", FC1 + 0.1, "breath_sigh", 0.26)
c("skipped", 0.3, "heartbeat", 0.3)
c("cousins", 0.0, "swish_soft", 0.24); c("cousins", 0.1, "footstep_stone", 0.28, 0.2, seed=1); c("cousins", 0.6, "footstep_stone", 0.26, 0.3, seed=2)
c("mixer grinder", 0.2, "bell_soft", 0.24, 0.3); c("silver set", 0.2, "glint", 0.26, 0.2)
c("one hand", 0.1, "shimmer", 0.24); c("one hand", rl("one hand", "l02", 14), "hand_clench", 0.34)
c("hide it", 0.0, "cloth_rustle", 0.3, -0.2); c("hide it", 0.2, "footstep_stone", 0.28, -0.3, seed=3); c("hide it", 0.8, "footstep_stone", 0.26, -0.5, seed=4)
c("now hear", 0.0, "whoosh_deep", 0.28); c("now hear", 0.4, "wind_gust", 0.2)
c("krishna himself", 0.1, "footstep_dirt", 0.26, 0.3, seed=5); c("krishna himself", 0.6, "chime_cloud", 0.3)
c("whoever offers", 0.2, "cloth_rustle", 0.24, 0.3)
c("with devotion", rl("with devotion", "l04", 4) + 0.2, "shimmer", 0.3)
for w in (6, 8): c("leaf flower", rl("leaf flower", "l04", w), "bell_soft", 0.26, 0.1 * (w - 7))
for w in (10, 12): c("fruit water", rl("fruit water", "l04", w), "bell_soft", 0.26, -0.1 * (w - 11))
c("that offering", 0.0, "swish_long", 0.28, pan_from=-0.3, pan_to=0.2); c("that offering", 0.3, "footstep_dirt", 0.22, seed=6)
# BIG MOMENT: "accept" (hold before it = tanpura + ambience only)
AC = rl("i accept", "l05", 10)
c("i accept", AC - 0.05, "shimmer", 0.5); c("i accept", AC, "bloom_pad", 0.55); c("i accept", AC, "boom_sub", 0.26); c("i accept", AC + 0.4, "chime_cloud", 0.3)
c("water", 0.1, "glint", 0.3); c("no price", 0.0, "swish_soft", 0.22, pan_from=-0.3, pan_to=0.3)
c("only devotion", 0.3, "shimmer", 0.28)
c("that verse", 0.3, "bell_soft", 0.24)
c("carry it", 0.1, "footstep_dirt", 0.26, seed=7); c("carry it", 0.7, "footstep_dirt", 0.24, seed=8); c("carry it", 1.3, "footstep_dirt", 0.24, seed=9)
c("both hands", 0.3, "glint", 0.28)
c("walk in", 0.1, "footstep_dirt", 0.28, seed=10); c("walk in", 0.6, "footstep_dirt", 0.28, seed=11); c("walk in", 0.4, "bloom_pad", 0.3)
c("card", 0.0, "boom_sub", 0.3); c("card", 0.1, "bloom_pad", 0.42); c("card", 0.5, "bell_soft", 0.36); c("card", 4.0, "chime_cloud", 0.24)
c("loop", 0.0, "swish_soft", 0.24); c("loop", 0.5, "glint", 0.3)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
