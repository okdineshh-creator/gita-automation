#!/usr/bin/env python3
"""Sound design cue sheet for s028 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Light, 13:00 slot. Gusts = whoosh/wind with a glint on the lure. Every cue is tied to a shot start."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s028"
ga_env.setup(EP, 60, 1.0)
import render3
film, _ = render3.load_film(EP)
T = {s.name: s.t0 for s in film.shots}; D = film.duration; ends = {s.name: s.t1 for s in film.shots}
cues = []
def c(shot, dt, sound, gain=0.5, pan=0.0, **k): cues.append(dict(t=round(T[shot] + dt, 3), sound=sound, gain=gain, pan=pan, **k))
def amb(first, last, sound, gain, **k):
    t0 = T[first]; t1 = ends[last]
    cues.append(dict(t=round(max(0, t0 - 0.12), 3), sound=sound, gain=gain, dur=round(t1 - t0 + 0.3, 3), fade=0.25, **k))
def gust(shot, dt=0.0, g=0.34, pf=-0.5, pt=0.5):
    c(shot, dt, "swish_long", g, pan_from=pf, pan_to=pt); c(shot, dt + 0.05, "wind_gust", g * 0.8, (pf + pt) / 2); c(shot, dt + 0.2, "glint", g * 0.9, pt)
cues.append(dict(t=0.0, sound="bed", gain=0.30, dur=round(D, 3), fade_in=0.4, fade_out=0.5))
SETAMB = {"seaside_army":("amb_battlefield",0.22), "dwaraka":("amb_palace",0.36), "palace_night":("amb_night",0.40), "cosmic":("amb_cosmic",0.42)}
SETS = {s["name"]: s.get("set", "seaside_army") for s in json.loads((EP/"shots.json").read_text(encoding="utf-8"))["shots"]}
for n in T: amb(n, n, *SETAMB[SETS.get(n, "seaside_army")])
# hook: walking, a gust with a lure sweeps past, he swings after it
for k, dt in enumerate((0.1, 0.6, 1.1, 1.6, 2.1)): c("gust hook", dt, "footstep_dirt", 0.22, -0.1 + 0.05 * k, seed=k + 1)
gust("gust hook", 0.0, 0.36, -0.6, 0.4); c("gust hook", 1.1, "cloth_rustle", 0.28)
c("five thousand", 0.0, "phone_ping", 0.34, 0.2); c("five thousand", 0.4, "phone_ping", 0.28, 0.2); c("five thousand", 0.9, "phone_buzz", 0.26, 0.2); c("five thousand", 1.2, "breath_sigh", 0.26)
c("krishna compared", 0.0, "swish_soft", 0.28); c("krishna compared", 0.2, "bloom_pad", 0.36); gust("krishna compared", 0.1, 0.26)
gust("gale", 0.2, 0.42, 0.6, -0.6); c("gale", 0.4, "cloth_rustle", 0.3)
c("sale", 0.1, "glint", 0.34, -0.3); c("sale", 0.9, "glint", 0.34, 0.3); c("sale", 0.4, "chime_cloud", 0.26)
c("today only", 0.1, "phone_ping", 0.3); c("today only", 0.3, "heartbeat", 0.3)
gust("one glimpse", 0.15, 0.34)
gust("mind runs", 0.0, 0.3); 
for k, dt in enumerate((0.1, 0.5, 0.9, 1.3, 1.7)): c("mind runs", dt, "footstep_stone", 0.22, -0.3 + 0.15 * k, seed=k + 6)
c("told arjuna", 0.0, "swish_soft", 0.26); c("told arjuna", 0.4, "bell_soft", 0.3)
c("roving senses", 0.2, "shimmer", 0.3); 
for k in range(5): c("roving senses", 0.3 + 0.2 * k, "glint", 0.22, -0.4 + 0.2 * k)
gust("mind follows", 0.2, 0.3); c("mind follows", 0.9, "footstep_stone", 0.2, seed=12)
c("carries away", 0.1, "bell_soft", 0.28); gust("carries away", 0.1, 0.2)
gust("understanding", 0.0, 0.4, 0.5, -0.6); c("understanding", 0.3, "cloth_rustle", 0.3)
c("like gale", 0.0, "boom_sub", 0.24); gust("like gale", 0.1, 0.46); c("like gale", 0.2, "bloom_pad", 0.32)
c("boat water", 0.1, "chime_cloud", 0.28); gust("boat water", 0.0, 0.24, 0.5, -0.3)
c("honest", 0.2, "bell_soft", 0.26); c("honest", 0.4, "shimmer", 0.22)
c("senses", 0.1, "glint", 0.26)
c("my example", 0.4, "phone_buzz", 0.24, 0.2); c("my example", 1.1, "breath_sigh", 0.2)
gust("wind same", 0.1, 0.4, 0.6, -0.6)
c("tempted", 0.0, "shimmer", 0.3, 0.4); c("tempted", 0.6, "heartbeat", 0.28)
c("stop breath", 0.1, "breath_sigh", 0.36); c("stop breath", 1.4, "bell_soft", 0.26)
for k, dt in enumerate((0.3, 0.8, 1.3)): c("leave cart", dt, "footstep_stone", 0.22, 0.2 - 0.2 * k, seed=k + 20)
gust("wind comes", 0.1, 0.4, 0.6, -0.6)
for k, dt in enumerate((0.1, 0.6, 1.1)): c("wind comes", dt, "footstep_dirt", 0.22, -0.2 + 0.1 * k, seed=k + 30)
for k, dt in enumerate((0.1, 0.6, 1.1, 1.6)): c("straight", dt, "footstep_dirt", 0.24, 0.0, seed=k + 40)
gust("straight", 0.3, 0.22, 0.5, -0.5); c("straight", 0.6, "chime_cloud", 0.26)
c("card", 0.0, "boom_sub", 0.24); c("card", 0.1, "bloom_pad", 0.38); c("card", 0.6, "bell_soft", 0.32); c("card", 2.0, "shimmer", 0.22, 0.2)
c("loop", 0.0, "swish_soft", 0.24); gust("loop", 0.0, 0.3, -0.6, 0.4)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues), "amb", sum(q["sound"].startswith("amb_") for q in cues))
