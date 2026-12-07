#!/usr/bin/env python3
"""Sound design cue sheet for s015 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Every cue is tied to a shot start."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s015"
ga_env.setup(EP, 60, 1.0)
import render3
film, _ = render3.load_film(EP)
T = {s.name: s.t0 for s in film.shots}; D = film.duration; ends = {s.name: s.t1 for s in film.shots}
cues = []
def c(shot, dt, sound, gain=0.5, pan=0.0, **k): cues.append(dict(t=round(T[shot] + dt, 3), sound=sound, gain=gain, pan=pan, **k))
def amb(first, last, sound, gain, **k):
    t0 = T[first]; t1 = ends[last]
    cues.append(dict(t=round(max(0, t0 - 0.12), 3), sound=sound, gain=gain, dur=round(t1 - t0 + 0.3, 3), fade=0.25, **k))
def steps(shot, t0, dur, n, pan0=-0.3, pan1=0.3, gain=0.4, seed=0, sound="footstep_dirt"):
    for k in range(n): c(shot, t0 + dur * (k + 0.5) / n, sound, gain, pan0 + (pan1 - pan0) * k / max(1, n - 1), seed=seed + k)
cues.append(dict(t=0.0, sound="bed", gain=0.32, dur=round(D, 3), fade_in=0.4, fade_out=0.5))
amb("slump", "walks late", "amb_battlefield", 0.36)
amb("krishna said", "krishna said", "amb_palace", 0.42)
amb("feet follow", "rest copy", "amb_battlefield", 0.36)
amb("listens", "watching", "amb_night", 0.46)
amb("ten late", "ten late", "amb_palace", 0.42)
amb("twenty late", "eyes", "amb_battlefield", 0.36)
amb("told him", "told him", "amb_palace", 0.42)
amb("great one", "great one", "amb_cosmic", 0.42)
amb("others do", "others do", "amb_battlefield", 0.34)
amb("standard", "standard", "amb_night", 0.44)
amb("world walks", "world walks", "amb_battlefield", 0.36)
amb("rules", "by doing", "amb_palace", 0.42)
amb("first in", "say nothing", "amb_night", 0.46)
amb("then watch", "then watch", "amb_battlefield", 0.36)
amb("card a", "card b", "amb_cosmic", 0.42)
amb("loop", "loop", "amb_battlefield", 0.34)
# hook: slump, copied slump
c("slump", 0.0, "swish_soft", 0.3, pan_from=-0.3, pan_to=0.2); c("slump", 0.15, "breath_sigh", 0.45, 0.2); c("slump", 0.2, "glint", 0.4, 0.2)
c("slump", 0.8, "breath_sigh", 0.4, -0.2); c("slump", 0.8, "glint", 0.38, -0.2)
c("on time", 0.05, "cloth_rustle", 0.35); c("on time", 0.2, "tick", 0.4, 0.1); c("on time", 0.6, "tick", 0.35, 0.1)
steps("walks late", 0.0, 1.7, 4, -0.4, 0.0, 0.42, 3); c("walks late", 0.9, "drum_low", 0.3)
c("krishna said", 0.0, "whoosh_deep", 0.4, pan_from=-0.4, pan_to=0.2); c("krishna said", 0.3, "bloom_pad", 0.4); c("krishna said", 0.6, "shimmer", 0.38, 0.2)
steps("feet follow", 0.0, 1.3, 3, -0.2, 0.2, 0.48, 7); steps("feet follow", 0.45, 1.3, 3, -0.4, 0.0, 0.42, 11); c("feet follow", 0.6, "glint", 0.36)
steps("rest copy", 0.0, 1.5, 3, 0.0, 0.3, 0.38, 15); steps("rest copy", 0.3, 1.5, 4, -0.4, 0.0, 0.34, 19)
# they watch
c("listens", 0.2, "cloth_rustle", 0.35, -0.2); c("listens", 1.4, "cloth_rustle", 0.3, -0.2); c("listens", 2.2, "breath_sigh", 0.35, -0.2)
c("no team", 0.2, "heartbeat", 0.4); c("no team", 0.8, "heartbeat", 0.36)
c("watching", 0.2, "cloth_rustle", 0.3, -0.3); c("watching", 0.8, "cloth_rustle", 0.3, 0.1); c("watching", 1.4, "cloth_rustle", 0.3, 0.3)
c("watching", 0.0, "riser", 0.22, dur=1.6)
# late, later
steps("ten late", 0.0, 1.8, 4, -0.3, 0.1, 0.42, 23, "footstep_stone"); c("ten late", 1.85, "breath_sigh", 0.35); c("ten late", 0.3, "tick", 0.3, 0.3)
steps("twenty late", 0.1, 2.0, 5, -0.4, 0.0, 0.36, 27); c("twenty late", 1.0, "tick", 0.32, 0.3); c("twenty late", 1.5, "tick", 0.32, 0.3)
# front, eyes, Krishna
c("front", 0.0, "drum_low", 0.4); c("front", 0.1, "swish_long", 0.32, pan_from=-0.3, pan_to=0.3); c("front", 0.5, "wind_gust", 0.26, 0.2)
c("eyes", 0.2, "heartbeat", 0.38); c("eyes", 0.6, "glint", 0.3, -0.2)
c("told him", 0.2, "cloth_rustle", 0.35, 0.2); c("told him", 0.5, "bell_soft", 0.3)
c("great one", 0.0, "boom_sub", 0.32); c("great one", 0.2, "bloom_pad", 0.42)
for k, dt in enumerate((0.375, 0.725, 1.075, 1.425)): c("great one", dt, "glint", 0.32, -0.4 + 0.2 * k)
for k, dt in enumerate((0.3, 0.7, 1.05, 1.4)): c("others do", dt, "chime_cloud" if k == 0 else "glint", 0.36, -0.4 + 0.25 * k)
c("standard", 0.1, "swish_soft", 0.32); c("standard", 0.5, "bloom_pad", 0.5); c("standard", 0.55, "shimmer", 0.42, 0.2)
steps("world walks", 0.0, 1.8, 5, -0.2, 0.3, 0.42, 31); steps("world walks", 0.3, 1.8, 5, -0.4, 0.1, 0.34, 37); c("world walks", 0.2, "riser", 0.24, dur=1.4)
# meaning: by doing
c("rules", 0.0, "cloth_rustle", 0.35); c("rules", 0.55, "breath_sigh", 0.3)
steps("by doing", 0.1, 1.3, 3, -0.1, 0.2, 0.46, 43, "footstep_stone"); steps("by doing", 0.8, 1.3, 3, -0.3, 0.0, 0.4, 47, "footstep_stone")
c("by doing", 1.0, "glint", 0.4); c("by doing", 2.2, "bell_soft", 0.3)
steps("first in", 0.0, 1.4, 4, -0.3, 0.1, 0.42, 51, "footstep_stone"); c("first in", 1.5, "chime_cloud", 0.32)
c("say nothing", 0.3, "bell_soft", 0.28); c("say nothing", 1.2, "glint", 0.32, 0.2)
steps("then watch", 0.0, 1.6, 4, -0.4, 0.0, 0.4, 55); steps("then watch", 0.6, 1.6, 4, -0.5, -0.1, 0.32, 61); c("then watch", 1.4, "shimmer", 0.34, 0.3)
# card + loop
c("card a", 0.0, "boom_sub", 0.32); c("card a", 0.1, "bloom_pad", 0.45); c("card a", 0.5, "bell_soft", 0.36)
c("card b", 0.1, "swish_soft", 0.28); c("card b", 0.8, "chime_cloud", 0.28)
c("loop", 0.0, "swish_soft", 0.28); c("loop", 0.15, "breath_sigh", 0.35, 0.2)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
