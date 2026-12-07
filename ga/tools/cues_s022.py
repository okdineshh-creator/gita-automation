#!/usr/bin/env python3
"""Sound design cue sheet for s022 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Every cue is tied to a shot start."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s022"
ga_env.setup(EP, 60, 1.0)
import render3
film, _ = render3.load_film(EP)
T = {s.name: s.t0 for s in film.shots}; D = film.duration; ends = {s.name: s.t1 for s in film.shots}
cues = []
def c(shot, dt, sound, gain=0.5, pan=0.0, **k): cues.append(dict(t=round(T[shot] + dt, 3), sound=sound, gain=gain, pan=pan, **k))
def amb(first, last, sound, gain, **k):
    t0 = T[first]; t1 = ends[last]
    cues.append(dict(t=round(max(0, t0 - 0.12), 3), sound=sound, gain=gain, dur=round(t1 - t0 + 0.3, 3), fade=0.25, **k))
cues.append(dict(t=0.0, sound="bed", gain=0.32, dur=round(D, 3), fade_in=0.4, fade_out=0.5))
amb("flare", "twenty times", "amb_palace", 0.45)
amb("arjuna asked", "steady mind", "amb_battlefield", 0.26)
amb("someone looks", "goes out", "amb_palace", 0.45)
amb("ask wide", "sit walk", "amb_forest", 0.45)
amb("people see", "himself", "amb_battlefield", 0.26)
amb("partha", "partha", "amb_cosmic", 0.42)
amb("gives up", "content", "amb_forest", 0.45)
amb("called steady", "called steady", "amb_battlefield", 0.26)
amb("no applause", "no applause", "amb_palace", 0.45)
amb("burns inside", "burns inside", "amb_battlefield", 0.26)
amb("looks or not", "looks or not", "amb_forest", 0.45)
amb("card", "card", "amb_cosmic", 0.42)
amb("loop", "loop", "amb_palace", 0.45)
# hook: flare when looked at, gutter when he turns away
c("flare", 0.0, "phone_ping", 0.4, 0.2); c("flare", 0.05, "shimmer", 0.38, -0.2)
for k, dt in enumerate((0.95, 1.35, 1.75)): c("flare", dt, "footstep_stone", 0.36, 0.2 + 0.1 * k, seed=k + 3)
c("flare", 1.2, "breath_sigh", 0.35)
c("ten minutes", 0.2, "tick", 0.35); c("ten minutes", 0.7, "tick", 0.33); c("ten minutes", 1.2, "phone_buzz", 0.4, 0.3)
c("twenty times", 0.0, "swish_soft", 0.3, pan_from=0.4, pan_to=-0.2)
for k, dt in enumerate((0.1, 0.5, 0.9, 1.3)): c("twenty times", dt, "footstep_stone", 0.34, 0.4 - 0.1 * k, seed=k + 7)
c("twenty times", 0.9, "phone_ping", 0.4, -0.2); c("twenty times", 2.0, "breath_sigh", 0.3)
c("arjuna asked", 0.0, "whoosh_deep", 0.36, pan_from=-0.4, pan_to=0.2); c("arjuna asked", 0.6, "glint", 0.38, 0.2)
c("steady mind", 0.2, "bell_soft", 0.32); c("steady mind", 0.5, "bloom_pad", 0.36)
# someone looks / looks away
for k, dt in enumerate((0.05, 0.45, 0.85)): c("someone looks", dt, "footstep_stone", 0.34, -0.3 + 0.1 * k, seed=k + 11)
c("someone looks", 0.8, "phone_ping", 0.42, 0.2)
c("lights up", 0.3, "shimmer", 0.45); c("lights up", 0.6, "glint", 0.4)
for k, dt in enumerate((0.1, 0.5, 0.9, 1.3)): c("look away", dt, "footstep_stone", 0.32, -0.1 * k, seed=k + 15)
c("look away", 0.35, "wind_gust", 0.22, 0.2, dur=1.0)
c("goes out", 0.2, "breath_sigh", 0.45); c("goes out", 0.6, "heartbeat", 0.4)
# Arjuna asks
c("ask wide", 0.0, "drum_low", 0.36); c("ask wide", 0.3, "cloth_rustle", 0.3, -0.2)
c("ask medium", 0.4, "cloth_rustle", 0.3)
c("krishna listens", 0.5, "glint", 0.36, 0.2); c("krishna listens", 1.6, "shimmer", 0.34, 0.2)
c("sit walk", 0.3, "cloth_rustle", 0.25)
# narrator: he did not ask how people see him
c("people see", 0.0, "swish_long", 0.34, pan_from=-0.3, pan_to=0.3); c("people see", 0.6, "phone_ping", 0.34)
c("himself", 0.3, "cloth_rustle", 0.3); c("himself", 0.9, "bloom_pad", 0.42); c("himself", 1.0, "shimmer", 0.36)
# Krishna 2.55
c("partha", 0.0, "boom_sub", 0.32); c("partha", 0.3, "shimmer", 0.34, 0.2)
c("gives up", 0.15, "swish_soft", 0.3); c("gives up", 0.7, "glint", 0.4, 0.2)
c("by the self", 0.2, "bell_soft", 0.3)
for k, dt in enumerate((0.95, 1.35, 1.75)): c("by the self", dt, "footstep_dirt", 0.3, 0.2 + 0.1 * k, seed=k + 21)
c("content", 0.3, "bloom_pad", 0.38)
c("called steady", 0.25, "glint", 0.38, 0.2); c("called steady", 0.4, "chime_cloud", 0.3)
# not lit by applause
for k, dt in enumerate((0.1, 0.5, 0.9, 1.3, 1.7)): c("no applause", dt, "footstep_stone", 0.3, -0.4 + 0.1 * k, seed=k + 25)
c("burns inside", 0.4, "bloom_pad", 0.42); c("burns inside", 0.5, "shimmer", 0.34)
c("looks or not", 0.6, "footstep_dirt", 0.3, 0.3, seed=31); c("looks or not", 1.0, "footstep_dirt", 0.3, 0.4, seed=32); c("looks or not", 1.3, "bell_soft", 0.26)
# card + loop
c("card", 0.0, "boom_sub", 0.3); c("card", 0.1, "bloom_pad", 0.45); c("card", 0.5, "bell_soft", 0.36)
c("loop", 0.0, "swish_soft", 0.28)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
