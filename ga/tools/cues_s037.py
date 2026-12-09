#!/usr/bin/env python3
"""Sound design cue sheet for s037 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Pulse-rings: heartbeat, fast in the hook, slowing with Krishna's phrases; three embers go out (soft ticks);
BIG MOMENT on "steady": shimmer + bloom_pad (+ soft boom), only the tanpura in the hold before it."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s037"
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
def beats(shot, per, gain, until=None):
    t = 0.05; end = (until if until is not None else ends[shot] - T[shot]) - 0.1
    i = 0
    while t < end: c(shot, t, "heartbeat", gain, seed=100 + int(T[shot]*10) + i); t += per; i += 1
cues.append(dict(t=0.0, sound="bed", gain=0.32, dur=round(D, 3), fade_in=0.4, fade_out=0.5))
amb("racing", "horizon", "amb_night", 0.44)
amb("weekend", "your chest", "amb_palace", 0.36)
amb("meeting", "meeting", "amb_battlefield", 0.26)
amb("krishna named", "fear is one", "amb_night", 0.40)
amb("one whose mind", "pleasures", "amb_palace", 0.36)
amb("free from", "free from", "amb_battlefield", 0.24)
amb("a sage", "steady mind", "amb_cosmic", 0.40)
amb("that verse", "a direction", "amb_night", 0.40)
amb("my reading", "tonight", "amb_palace", 0.34)
amb("hand on chest", "hand on chest", "amb_battlefield", 0.22)
amb("slow breath", "slow breath", "amb_night", 0.40)
amb("set down", "set down", "amb_battlefield", 0.22)
amb("card", "card", "amb_cosmic", 0.40); amb("loop", "loop", "amb_night", 0.44)
# hook: fast heartbeat under the jagged rings
for s in ("racing", "already", "horizon"): beats(s, 0.42, 0.34)
c("racing", 0.3, "cloth_rustle", 0.22); c("horizon", 0.2, "wind_gust", 0.2)
beats("weekend", 0.5, 0.28); c("weekend", 0.6, "breath_sigh", 0.26)
beats("your chest", 0.42, 0.36); beats("meeting", 0.42, 0.3); c("meeting", 0.1, "tick", 0.22)
c("krishna named", 0.1, "chime_cloud", 0.28); c("krishna named", 0.4, "cloth_rustle", 0.2, 0.3)
for i in range(3): c("three things", rl("three things", "l03", 2) + 0.25*i, "bell_soft", 0.24, -0.2 + 0.2*i)
beats("fear is one", 0.42, 0.34); c("fear is one", rl("fear is one", "l03", 11) + 0.1, "glint", 0.3)
beats("one whose mind", 0.6, 0.26); beats("amid pains", 0.75, 0.26)
c("not crave", 0.2, "shimmer", 0.22); beats("pleasures", 1.0, 0.24)
for w in (2, 3, 5): c("free from", rl("free from", "l05", w) + 0.15, "swish_soft", 0.22)
c("a sage", 0.0, "whoosh_deep", 0.26); c("a sage", 0.3, "chime_cloud", 0.26)
# BIG MOMENT: "steady"
ST = rl("steady mind", "l05", 11)
c("steady mind", ST - 0.05, "shimmer", 0.5); c("steady mind", ST, "bloom_pad", 0.55); c("steady mind", ST, "boom_sub", 0.26); c("steady mind", ST + 0.4, "chime_cloud", 0.3)
beats("that verse", 1.6, 0.2); c("that verse", 0.2, "footstep_dirt", 0.24, seed=7); c("that verse", 0.9, "footstep_dirt", 0.22, seed=8); c("that verse", 1.6, "footstep_dirt", 0.22, seed=9)
c("a direction", 0.3, "bell_soft", 0.22)
c("my reading", 0.3, "shimmer", 0.2); c("tonight", 0.4, "glint", 0.22)
c("hand on chest", 0.15, "cloth_rustle", 0.26); beats("hand on chest", 2.2, 0.2)
c("slow breath", 0.2, "breath_sigh", 0.3); c("slow breath", 0.3, "bloom_pad", 0.28)
c("set down", 0.4, "shimmer", 0.26)
c("card", 0.0, "boom_sub", 0.3); c("card", 0.1, "bloom_pad", 0.42); c("card", 0.5, "bell_soft", 0.36); c("card", 4.0, "chime_cloud", 0.24)
c("loop", 0.0, "swish_soft", 0.24); beats("loop", 0.42, 0.3)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
