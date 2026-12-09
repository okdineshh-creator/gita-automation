#!/usr/bin/env python3
"""Sound design cue sheet for s031 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Soft, 22:00 slot. Window-lights switching off = soft ticks. Every cue is tied to a shot start."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s031"
ga_env.setup(EP, 60, 1.0)
import render3
film, _ = render3.load_film(EP)
T = {s.name: s.t0 for s in film.shots}; D = film.duration; ends = {s.name: s.t1 for s in film.shots}
cues = []
def c(shot, dt, sound, gain=0.5, pan=0.0, **k): cues.append(dict(t=round(T[shot] + dt, 3), sound=sound, gain=gain, pan=pan, **k))
def amb(first, last, sound, gain, **k):
    t0 = T[first]; t1 = ends[last]
    cues.append(dict(t=round(max(0, t0 - 0.12), 3), sound=sound, gain=gain, dur=round(t1 - t0 + 0.3, 3), fade=0.25, **k))
cues.append(dict(t=0.0, sound="bed", gain=0.30, dur=round(D, 3), fade_in=0.4, fade_out=0.5))
NIGHT = {"lights out","never out","one by one","beside","learns","tonight","loop"}
PAL = {"no one","empty","and he","not mean","tomorrow"}
COSM = {"way of seeing","everywhere","in me","card"}
for s in film.shots:
    n = s.name
    snd, g = ("amb_night", 0.42) if n in NIGHT else ("amb_palace", 0.36) if n in PAL else ("amb_cosmic", 0.40) if n in COSM else ("amb_battlefield", 0.20)
    amb(n, n, snd, g)
def offs(shot, ts, pan0=-0.4):
    for k, dt in enumerate(ts): c(shot, dt, "tick", 0.26, pan0 + 0.2 * k, seed=k + 1)
# hook: lights go out one by one behind him
c("lights out", 0.0, "bed_creak", 0.36, 0.2); c("lights out", 0.2, "glint", 0.3, -0.1); offs("lights out", (0.7, 1.4, 2.1, 2.8))
c("lights out", 1.0, "breath_sigh", 0.28, 0.2)
c("no one", 0.2, "heartbeat", 0.32); c("no one", 0.8, "breath_sigh", 0.26)
c("krishna said", 0.0, "swish_soft", 0.28); c("krishna said", 0.3, "shimmer", 0.3, 0.2)
c("way of seeing", 0.0, "bloom_pad", 0.4); c("way of seeing", 0.4, "chime_cloud", 0.3)
c("never out", 0.1, "glint", 0.34, -0.1)
offs("one by one", (0.6, 0.9, 1.3, 1.9))
c("beside", 0.2, "cloth_rustle", 0.28); c("beside", 0.6, "bed_creak", 0.26); c("beside", 1.0, "glint", 0.26, 0.3)
c("empty", 0.0, "swish_soft", 0.22); c("empty", 0.2, "footstep_stone", 0.22, -0.2, seed=3); c("empty", 0.9, "footstep_stone", 0.2, 0.0, seed=4)
c("told arjuna", 0.0, "swish_long", 0.26, pan_from=-0.3, pan_to=0.3); c("told arjuna", 0.5, "bell_soft", 0.3)
# Krishna 6.30
c("sees me", 0.2, "chime_cloud", 0.3); c("sees me", 0.5, "shimmer", 0.3, -0.1)
c("everywhere", 0.0, "bloom_pad", 0.4); c("everywhere", 0.2, "swish_long", 0.22, pan_from=-0.5, pan_to=0.5)
c("in me", 0.1, "bell_soft", 0.32); c("in me", 0.3, "shimmer", 0.28)
c("for him", 0.2, "heartbeat", 0.3); c("for him", 0.4, "glint", 0.3, -0.2)
c("never lost", 0.2, "chime_cloud", 0.3)
c("and he", 0.1, "glint", 0.32, 0.2); c("and he", 0.3, "cloth_rustle", 0.22)
c("my sight", 0.0, "swish_soft", 0.24); c("my sight", 0.2, "bloom_pad", 0.36)
# honesty, people, the promise
for k, dt in enumerate((0.1, 0.6, 1.1, 1.6)): c("not mean", dt, "footstep_stone", 0.2, 0.3 - 0.2 * k, seed=k + 5)
for k, dt in enumerate((0.1, 0.6, 1.1, 1.6)): c("people", dt, "footstep_dirt", 0.2, -0.3 + 0.2 * k, seed=k + 9)
c("people", 0.4, "bell_soft", 0.26)
c("promise", 0.1, "shimmer", 0.3); c("promise", 0.3, "chime_cloud", 0.28)
c("learns", 0.2, "breath_sigh", 0.26); c("learns", 0.5, "glint", 0.32, -0.2)
# tonight / tomorrow
c("tonight", 0.1, "glint", 0.34, -0.2); c("tonight", 0.4, "bloom_pad", 0.34)
c("tomorrow", 0.1, "swish_soft", 0.22); c("tomorrow", 0.3, "bell_soft", 0.28)
for k, dt in enumerate((0.1, 0.5, 0.9)): c("one friend", dt, "footstep_dirt", 0.22, -0.3 + 0.2 * k, seed=k + 13)
c("one friend", 1.3, "chime_cloud", 0.32)
# card + loop
c("card", 0.0, "boom_sub", 0.24); c("card", 0.1, "bloom_pad", 0.4); c("card", 0.6, "bell_soft", 0.32); c("card", 2.0, "shimmer", 0.24, 0.2)
c("loop", 0.0, "swish_soft", 0.24); c("loop", 0.1, "bed_creak", 0.32, 0.2); offs("loop", (0.3, 0.6, 0.9, 1.2))
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
