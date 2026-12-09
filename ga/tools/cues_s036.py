#!/usr/bin/env python3
"""Sound design cue sheet for s036 -> sfx_cues.json + sfx_master.wav. Eyes of light snap open: glint; BIG MOMENT on \"dear\": shimmer + bloom_pad."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s036"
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
amb("step", "hundred eyes", "amb_night", 0.42)
amb("krishna", "the one", "amb_forest", 0.48)
amb("world", "from world", "amb_battlefield", 0.26)
amb("free", "dear", "amb_cosmic", 0.40)
amb("both halves", "live so", "amb_battlefield", 0.26)
amb("reading", "gentle", "amb_forest", 0.44)
amb("take step", "take step", "amb_night", 0.40)
amb("card", "card", "amb_cosmic", 0.40); amb("loop", "loop", "amb_night", 0.42)
# hook: footstep, eyes snap open on "killed", he halts
EO = rl("step", "l01", 2)
c("step", 0.05, "footstep_stone", 0.3, seed=1); c("step", 0.4, "glint", 0.26, -0.3)
c("step", EO, "glint", 0.4, -0.3); c("step", EO + 0.1, "glint", 0.36, 0.3); c("step", EO + 0.2, "heartbeat", 0.32); c("step", EO + 0.15, "cloth_rustle", 0.24)
c("people talk", 0.15, "glint", 0.3, 0.2); c("people talk", 0.4, "breath_sigh", 0.26)
c("job", 0.1, "footstep_stone", 0.26, seed=2); c("job", 0.9, "glint", 0.32, 0.3); c("job", 1.0, "glint", 0.3, 0.1)
c("words", 0.3, "glint", 0.3); c("not say", 0.2, "breath_sigh", 0.24)
c("clothes", 0.1, "cloth_rustle", 0.28, 0.2); c("clothes", 0.3, "footstep_stone", 0.24, -0.2, seed=3); c("clothes", 0.9, "footstep_stone", 0.22, -0.4, seed=4)
c("stepped", 0.2, "footstep_stone", 0.28, seed=5); c("stepped", 0.8, "footstep_stone", 0.26, seed=6)
for i in range(12): c("hundred eyes", rl("hundred eyes", "l03", 5) + 0.05 + i*0.14, "glint", 0.22 + 0.01*i, (-1)**i * 0.4)
c("hundred eyes", rl("hundred eyes", "l03", 5), "heartbeat", 0.34)
c("krishna", 0.0, "whoosh_deep", 0.28); c("krishna", 0.1, "footstep_dirt", 0.24, 0.3, seed=7); c("krishna", 0.6, "chime_cloud", 0.3)
c("both sides", 0.1, "glint", 0.26, -0.5); c("both sides", 0.3, "glint", 0.26, 0.5)
c("the one", 0.2, "cloth_rustle", 0.22, 0.2)
c("world", 0.1, "shimmer", 0.22); c("and who", 0.5, "breath_sigh", 0.22)
c("from world", 0.1, "footstep_dirt", 0.26, seed=8); c("from world", 0.7, "footstep_dirt", 0.24, seed=9)
c("free", 0.0, "swish_long", 0.26, pan_from=-0.3, pan_to=0.2); c("free", 1.6, "shimmer", 0.26)
for w in (5, 6, 8): c("joy anger fear", rl("joy anger fear", "l06", w), "bell_soft", 0.24, 0.2)
DR = rl("dear", "l06", 12)
c("dear", DR - 0.05, "shimmer", 0.5); c("dear", DR, "bloom_pad", 0.55); c("dear", DR, "boom_sub", 0.26); c("dear", DR + 0.4, "chime_cloud", 0.3)
c("both halves", 0.3, "bell_soft", 0.24)
c("live so", 0.3, "cloth_rustle", 0.22); c("live so", 0.6, "bell_soft", 0.22)
c("reading", 0.4, "shimmer", 0.22); c("gentle", 0.2, "cloth_rustle", 0.22)
TS = rl("take step", "l08", 9)
c("take step", TS - 0.1, "footstep_stone", 0.3, seed=10); c("take step", TS + 0.4, "footstep_stone", 0.3, seed=11); c("take step", TS + 0.3, "bloom_pad", 0.3); c("take step", TS + 0.3, "swish_soft", 0.22)
c("card", 0.0, "boom_sub", 0.3); c("card", 0.1, "bloom_pad", 0.42); c("card", 0.5, "bell_soft", 0.36); c("card", 4.0, "chime_cloud", 0.24)
c("loop", 0.0, "swish_soft", 0.24); c("loop", 0.6, "glint", 0.3)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
