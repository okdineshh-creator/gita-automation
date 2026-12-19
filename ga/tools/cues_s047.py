#!/usr/bin/env python3
"""Sound design cue sheet for s047 (a gold mote (the pleasant) and a red burr (the unpleasant)) -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Ambience follows the set of each shot; a soft swish on every set change; the idea-object sound (glint for gold, low drum for red) on each shot that
shows it; the BIG MOMENT on "unpleasant": shimmer + bloom_pad + soft boom, with only tanpura + ambience in the hold before it.
Structure from cues_s045.py."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s047"
ga_env.setup(EP, 60, 1.0)
import render3
film, _ = render3.load_film(EP)
T = {s.name: s.t0 for s in film.shots}; D = film.duration; ends = {s.name: s.t1 for s in film.shots}
SH = json.loads((EP/"shots.json").read_text(encoding="utf-8"))["shots"]
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
AMB = {"split":("amb_palace",0.36),"battlefield":("amb_battlefield",0.28),"dwaraka":("amb_palace",0.40),"bedchamber":("amb_night",0.40),
       "palace_night":("amb_night",0.40),"gold_army":("amb_battlefield",0.28),"seaside_army":("amb_battlefield",0.26),
       "cosmic":("amb_cosmic",0.40),"forest_clearing":("amb_forest",0.36),"forest_ashram":("amb_forest",0.36)}
cues = []
def c(shot, dt, sound, gain=0.5, pan=0.0, **k): cues.append(dict(t=round(T[shot] + dt, 3), sound=sound, gain=gain, pan=pan, **k))
rl = lambda shot, line, w: W[line][w] - T[shot]
cues.append(dict(t=0.0, sound="bed", gain=0.32, dur=round(D, 3), fade_in=0.4, fade_out=0.5))
names = [s["name"] for s in SH]; sets = {s["name"]: s.get("set") for s in SH}; sets["loop"] = SH[0]["set"]
i = 0
while i < len(names):                                   # one ambience run per block of shots on the same set
    j = i
    while j + 1 < len(names) and sets[names[j + 1]] == sets[names[i]]: j += 1
    snd, g = AMB[sets[names[i]]]; t0 = T[names[i]]; t1 = ends[names[j]]
    cues.append(dict(t=round(max(0, t0 - 0.12), 3), sound=snd, gain=g, dur=round(t1 - t0 + 0.3, 3), fade=0.25))
    if i: c(names[i], 0.0, "swish_soft", 0.22)
    i = j + 1
OBJ = {"*":("glint",0.22),"still fuming":("heartbeat",0.3),"fuming face":("breath_sigh",0.24),"firm and undeluded":("chime_cloud",0.26),"knower of brahman":("chime_cloud",0.22)}
for n in names:
    if n in ("card", "loop"): continue
    snd = OBJ.get(n, OBJ.get("*"))
    if snd: c(n, 0.12, snd[0], snd[1])
c("walks in", 0.1, "footstep_stone", 0.24, seed=1); c("walks in", 0.6, "footstep_stone", 0.22, seed=2)
c("walks in", rl("walks in", "l02", 3), "drum_low", 0.3); c("wifi dropped", rl("wifi dropped", "l02", 7), "drum_low", 0.28)
c("cut the queue", 0.2, "footstep_dirt", 0.22, 0.4, seed=3); c("cut the queue", rl("cut the queue", "l03", 2), "drum_low", 0.3)
c("lifts you", rl("lifts you", "l04", 6), "chime_cloud", 0.32)
c("neither jumps", rl("neither jumps", "l05", 6), "drum_low", 0.22)
c("the pleasant", rl("the pleasant", "l08", 6), "chime_cloud", 0.26)
up = rl("the unpleasant", "l09", 7)
c("the unpleasant", 0.35, "drum_low", 0.22); c("the unpleasant", up, "shimmer", 0.5); c("the unpleasant", up, "bloom_pad", 0.5); c("the unpleasant", up + 0.02, "boom_sub", 0.26)
c("one breath", rl("one breath", "l13", 4), "breath_sigh", 0.3)

c("card", 0.0, "boom_sub", 0.3); c("card", 0.1, "bloom_pad", 0.42); c("card", 0.5, "bell_soft", 0.36); c("card", 4.0, "chime_cloud", 0.24)
c("loop", 0.0, "swish_soft", 0.24); c("loop", 0.4, "glint", 0.3)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
