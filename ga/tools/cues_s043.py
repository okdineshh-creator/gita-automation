#!/usr/bin/env python3
"""Sound design cue sheet for s043 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Threads of light: a phone_ping per ping light in the hook (each tugs his head); in the verse each thread drawing back is a
swish_soft + glint, its ping falling quiet; BIG MOMENT on "steady": shimmer + bloom_pad (+ soft boom), only tanpura and
ambience in the hold before it. Structure from cues_s039.py."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s043"
ga_env.setup(EP, 60, 1.0)
import render3
film, _ = render3.load_film(EP)
T = {s.name: s.t0 for s in film.shots}; D = film.duration; ends = {s.name: s.t1 for s in film.shots}
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
cues = []
def c(shot, dt, sound, gain=0.5, pan=0.0, **k): cues.append(dict(t=round(T[shot] + dt, 3), sound=sound, gain=gain, pan=pan, **k))
def ca(t, sound, gain=0.5, pan=0.0, **k): cues.append(dict(t=round(t, 3), sound=sound, gain=gain, pan=pan, **k))
def amb(first, last, sound, gain, **k):
    t0 = T[first]; t1 = ends[last]
    cues.append(dict(t=round(max(0, t0 - 0.12), 3), sound=sound, gain=gain, dur=round(t1 - t0 + 0.3, 3), fade=0.25, **k))
cues.append(dict(t=0.0, sound="bed", gain=0.32, dur=round(D, 3), fade_in=0.4, fade_out=0.5))
amb("pings", "every ping", "amb_night", 0.42)
amb("pulls head", "pulls head", "amb_palace", 0.36)
amb("krishna picture", "every side", "amb_battlefield", 0.24)
amb("withdraws", "withdraws", "amb_palace", 0.36)
amb("senses", "objects", "amb_night", 0.40)
amb("then his", "verse about", "amb_cosmic", 0.40)
amb("my example", "my example", "amb_night", 0.40)
amb("nobody", "your job", "amb_battlefield", 0.24)
amb("work done", "work done", "amb_night", 0.40)
amb("limbs in", "limbs in", "amb_palace", 0.36)
amb("mute", "come home", "amb_night", 0.40)
amb("card", "card", "amb_cosmic", 0.40); amb("loop", "loop", "amb_night", 0.42)
# hook: five pings, each tugs his head
for i, t in enumerate((0.3, 0.9, 1.5, 2.1, 2.7)):
    c("pings", t - 0.05, "phone_ping", 0.26, (-0.4, -0.2, 0.0, 0.2, 0.4)[i])
c("pings", 2.9, "breath_sigh", 0.2)
c("boss", 0.15, "phone_buzz", 0.26, -0.2)
c("lights off", 0.05, "bed_creak", 0.26); c("lights off", 1.15, "phone_ping", 0.2, -0.3); c("lights off", 1.85, "phone_ping", 0.2, 0.3)
for i, t in enumerate((0.15, 0.55, 0.95, 1.35, 1.75)):
    c("five chats", t - 0.03, "phone_ping", 0.22, (-0.3, 0.3, -0.1, 0.2, 0.0)[i])
c("every ping", 0.1, "footstep_stone", 0.22, seed=1); c("every ping", 0.45, "phone_ping", 0.24); c("every ping", 0.85, "phone_buzz", 0.22)
c("pulls head", 0.2, "heartbeat", 0.28); c("pulls head", 0.65, "phone_ping", 0.2)
c("krishna picture", 0.0, "whoosh_deep", 0.22); c("krishna picture", 0.1, "footstep_dirt", 0.22, 0.3, seed=2)
c("tortoise", 0.2, "chime_cloud", 0.3)
# the verse: each thread draws back (swish + glint)
for i, (ln, w) in enumerate((("l05", 4), ("l05", 10), ("l06", 3), ("l06", 6), ("l07", 2))):
    ca(W[ln][w], "swish_soft", 0.26, (-0.3, 0.3, -0.2, 0.2, 0.0)[i]); ca(W[ln][w] + 0.45, "glint", 0.24)
c("withdraws", 0.2, "shimmer", 0.2)
# BIG MOMENT "steady"
c("steady", 0.0, "shimmer", 0.5); c("steady", 0.05, "bloom_pad", 0.55); c("steady", 0.05, "boom_sub", 0.26); c("steady", 0.45, "chime_cloud", 0.3)
c("verse about", 0.3, "cloth_rustle", 0.22)
c("my example", 0.2, "bed_creak", 0.2)
c("nobody", 0.2, "footstep_dirt", 0.22, seed=3); c("nobody", 0.8, "footstep_dirt", 0.22, seed=4); c("nobody", 1.4, "footstep_dirt", 0.22, seed=5)
c("your job", 0.3, "bell_soft", 0.24)
c("work done", 0.1, "footstep_stone", 0.22, seed=6); c("work done", 0.6, "footstep_stone", 0.22, seed=7); c("work done", 0.4, "phone_ping", 0.18, 0.3)
for i, w in enumerate((5, 7, 9, 10, 11)):
    ca(W["l10"][w], "swish_soft", 0.2, (-0.3, 0.3, -0.2, 0.2, 0.0)[i])
c("limbs in", 2.3, "shimmer", 0.26)
c("mute", 0.2, "tick", 0.26); c("mute", 0.5, "glint", 0.22)
c("come home", 0.5, "breath_sigh", 0.2); c("come home", 0.9, "bell_soft", 0.22)
c("card", 0.0, "boom_sub", 0.3); c("card", 0.1, "bloom_pad", 0.42); c("card", 0.5, "bell_soft", 0.36); c("card", 4.0, "chime_cloud", 0.24)
c("loop", 0.0, "swish_soft", 0.24); c("loop", 0.4, "phone_ping", 0.24)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
