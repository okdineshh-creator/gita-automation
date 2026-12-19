#!/usr/bin/env python3
"""Sound design cue sheet for s050 (a grey-white fog-ball of doubt at the chest and a blade-streak of light that cuts it) -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Ambience follows the set of each shot; a soft swish on every set change; the idea-object sound (a soft glint on the fog / blade) on each shot that
shows it; the BIG MOMENT on "doubt" (cut this doubt): shimmer + bloom_pad + soft boom, with only tanpura + ambience in the hold before it.
Structure from cues_s045.py."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s050"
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
OBJ = {"*":("glint",0.18),"havent started":("breath_sigh",0.22)}
for n in names:
    if n in ("card", "loop"): continue
    snd = OBJ.get(n, OBJ.get("*"))
    if snd: c(n, 0.12, snd[0], snd[1])
sw = rl("step forward", "l01", 2)
c("step forward", 0.15, "footstep_stone", 0.22, seed=1); c("step forward", sw, "heartbeat", 0.3); c("step forward", sw + 0.55, "footstep_stone", 0.2, seed=2)
c("on submit", 0.5, "tick", 0.24); c("who are you", rl("who are you", "l03", 5), "heartbeat", 0.3)
c("close the tab", rl("close the tab", "l04", 3), "tick", 0.3); c("without a fight", 0.4, "breath_sigh", 0.26)
c("where doubt sits", 0.6, "swish_long", 0.3); c("sword of knowledge", rl("sword of knowledge", "l07", 4), "swish_long", 0.32)
db = rl("cut this doubt", "l08", 2)
c("cut this doubt", 0.15, "cloth_rustle", 0.24); c("cut this doubt", db - 0.45, "swish_long", 0.4); c("cut this doubt", db, "shimmer", 0.5)
c("cut this doubt", db, "bloom_pad", 0.55); c("cut this doubt", db + 0.02, "boom_sub", 0.3)
c("name the doubt", rl("name the doubt", "l14", 6) - 0.2, "swish_long", 0.3)
ps = rl("press submit", "l15", 2)
c("press submit", 0.1, "footstep_dirt", 0.22, seed=3); c("press submit", ps, "phone_ping", 0.34); c("press submit", ps + 0.1, "chime_cloud", 0.3)

c("card", 0.0, "boom_sub", 0.3); c("card", 0.1, "bloom_pad", 0.42); c("card", 0.5, "bell_soft", 0.36); c("card", 4.0, "chime_cloud", 0.24)
c("loop", 0.0, "swish_soft", 0.24); c("loop", 0.4, "glint", 0.3)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
