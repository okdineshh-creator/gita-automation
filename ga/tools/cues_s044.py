#!/usr/bin/env python3
"""Sound design cue sheet for s044 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Hedge of sparks crackles (glint/tick); BIG MOMENT "keep going": footsteps through it, shimmer + bloom_pad + soft boom."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s044"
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
amb("day three", "you quit", "amb_battlefield", 0.30)
amb("aches", "it hurts", "amb_night", 0.40)
amb("stopped going", "stopped going", "amb_battlefield", 0.30)
amb("described", "quoted", "amb_battlefield", 0.34)
amb("one who gives up", "one who gives up", "amb_cosmic", 0.40)
amb("painful", "bodily suffering", "amb_battlefield", 0.32)
amb("of passion", "of passion", "amb_night", 0.40)
amb("not gain", "not gain", "amb_battlefield", 0.30)
amb("the fruit", "the fruit", "amb_cosmic", 0.40)
amb("notice", "notice", "amb_battlefield", 0.28)
amb("same words", "same words", "amb_night", 0.38)
amb("just sore", "keep going", "amb_battlefield", 0.26)
amb("real injury", "rest", "amb_night", 0.38)
amb("tomorrow", "walk through", "amb_battlefield", 0.28)
amb("card", "card", "amb_cosmic", 0.40); amb("loop", "loop", "amb_battlefield", 0.30)
# the hedge crackles (tick + glint), his steps, his flinch (breath + cloth)
c("day three", 0.05, "footstep_dirt", 0.28, seed=1); c("day three", 0.5, "footstep_dirt", 0.28, seed=2); c("day three", 0.95, "glint", 0.32, 0.3); c("day three", 1.0, "breath_sigh", 0.24)
c("you quit", 0.1, "heartbeat", 0.30)
c("aches", 0.1, "swish_soft", 0.22); c("aches", 0.5, "breath_sigh", 0.22)
c("it hurts", 0.15, "hand_clench", 0.30); c("it hurts", 0.2, "glint", 0.30)
for i in range(4): c("stopped going", 0.15 + 0.4*i, "footstep_dirt", 0.24, -0.1*i, seed=3+i)
c("described", 0.0, "whoosh_deep", 0.24); c("described", 0.4, "chime_cloud", 0.26)
c("exact quitting", 0.2, "tick", 0.20, -0.2)
c("quoted", 0.3, "bell_soft", 0.22)
c("one who gives up", 0.0, "boom_sub", 0.22); c("one who gives up", 0.2, "shimmer", 0.26)
c("painful", 0.1, "glint", 0.40); c("painful", 0.15, "cloth_rustle", 0.26); c("painful", 0.2, "breath_sigh", 0.22)
for i in range(3): c("out of fear", 0.25 + 0.4*i, "footstep_dirt", 0.24, seed=10+i)
c("bodily suffering", 0.4, "glint", 0.34); c("bodily suffering", 0.4, "tick", 0.20)
c("of passion", 0.2, "drum_low", 0.24)
c("not gain", 0.2, "bell_soft", 0.22, 0.3)
c("the fruit", 0.0, "shimmer", 0.30, 0.4); c("the fruit", rl("the fruit", "l08", 6) + 0.8, "swish_soft", 0.20)
c("notice", 0.3, "glint", 0.30)
c("same words", 0.3, "chime_cloud", 0.22)
c("just sore", 0.2, "wind_gust", 0.22)
# BIG MOMENT: "keep going" -- he walks through, red -> gold (breath before it is tanpura + ambience only)
KG = rl("keep going", "l10", 9)
for i in range(4): c("keep going", KG - 0.5 + 0.42*i, "footstep_dirt", 0.28, seed=20+i)
c("keep going", KG - 0.05, "shimmer", 0.5); c("keep going", KG, "bloom_pad", 0.55); c("keep going", KG, "boom_sub", 0.26); c("keep going", KG + 0.4, "chime_cloud", 0.3)
c("real injury", 0.4, "bell_soft", 0.20)
c("rest", 0.4, "breath_sigh", 0.20)
c("tomorrow", 0.3, "drum_low", 0.22)
for i in range(4): c("walk through", 0.15 + 0.5*i, "footstep_dirt", 0.24, seed=30+i)
c("walk through", 1.0, "shimmer", 0.24)
c("card", 0.0, "boom_sub", 0.3); c("card", 0.1, "bloom_pad", 0.42); c("card", 0.5, "bell_soft", 0.36); c("card", 4.0, "chime_cloud", 0.24)
c("loop", 0.0, "swish_soft", 0.24); c("loop", 0.4, "glint", 0.28, 0.3)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
