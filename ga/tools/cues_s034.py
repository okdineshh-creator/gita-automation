#!/usr/bin/env python3
"""Sound design cue sheet for s034 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Fuse: shimmer/glint when lit (tick under the burning), breath_sigh when it dies; BIG MOMENT on "end": shimmer + bloom_pad
+ soft boom, with only the tanpura in the hold before it."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s034"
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
amb("fuse", "sadder", "amb_forest", 0.44)
amb("three days", "then", "amb_battlefield", 0.24)
amb("room quiet", "ends too", "amb_night", 0.40)
amb("krishna named", "wombs of pain", "amb_forest", 0.44)
amb("beginning", "the wise", "amb_cosmic", 0.40)
amb("a beginning", "every trip", "amb_battlefield", 0.24)
amb("my reading", "steady", "amb_palace", 0.40)
amb("card", "card", "amb_cosmic", 0.40); amb("loop", "loop", "amb_forest", 0.44)
c("fuse", 0.05, "tick", 0.2); c("fuse", rl("fuse", "l01", 4) - 0.25, "breath_sigh", 0.28)
c("sadder", 0.3, "heartbeat", 0.28)
c("three days", 0.1, "footstep_dirt", 0.26, -0.2, seed=1); c("three days", 0.7, "footstep_dirt", 0.24, seed=2); c("three days", 0.3, "glint", 0.24)
c("laughing", 0.2, "chime_cloud", 0.22)
c("then", rl("then", "l02", 8) - 0.2, "breath_sigh", 0.28)
c("room quiet", 0.0, "whoosh_deep", 0.26)
c("book", 0.5, "shimmer", 0.3); c("book", 0.55, "glint", 0.26)
c("ends too", rl("ends too", "l03", 9) - 0.15, "breath_sigh", 0.26)
c("krishna named", 0.1, "footstep_dirt", 0.24, 0.3, seed=3); c("krishna named", 0.6, "chime_cloud", 0.28)
for w in (2, 3): c("two things", rl("two things", "l04", w), "bell_soft", 0.26, 0.1 * (w - 2.5))
c("senses", 0.25, "shimmer", 0.28)
c("son of kunti", 0.2, "bell_soft", 0.22)
c("born of contact", rl("born of contact", "l05", 7) - 0.05, "glint", 0.32); c("born of contact", rl("born of contact", "l05", 7), "shimmer", 0.26)
c("wombs of pain", 0.1, "drum_low", 0.24)
# BIG MOMENT on "end" (hold before it = tanpura + ambience only)
c("beginning", 0.15, "shimmer", 0.3)
END = rl("beginning", "l06", 6)
c("beginning", END - 0.05, "shimmer", 0.5); c("beginning", END, "bloom_pad", 0.55); c("beginning", END, "boom_sub", 0.26); c("beginning", END + 0.3, "breath_sigh", 0.22)
c("the wise", 0.4, "chime_cloud", 0.28)
c("a beginning", rl("a beginning", "l07", 1) - 0.05, "glint", 0.3)
c("an end", rl("an end", "l07", 4), "breath_sigh", 0.24)
c("every trip", 0.1, "footstep_dirt", 0.26, seed=4); c("every trip", 0.7, "footstep_dirt", 0.24, seed=5); c("every trip", 0.3, "wind_gust", 0.18)
c("my reading", 0.3, "shimmer", 0.26)
c("enjoy them", 0.2, "bell_soft", 0.24)
c("open hand", rl("open hand", "l08", 12) + 0.2, "glint", 0.26)
c("steady", 0.2, "bloom_pad", 0.26)
c("card", 0.0, "boom_sub", 0.3); c("card", 0.1, "bloom_pad", 0.42); c("card", 0.5, "bell_soft", 0.36); c("card", 4.0, "chime_cloud", 0.24)
c("loop", 0.0, "swish_soft", 0.24); c("loop", 0.4, "tick", 0.2)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
