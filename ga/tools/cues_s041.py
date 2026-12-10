#!/usr/bin/env python3
"""Sound design cue sheet for s041 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Closed bud of light: a dull tick on every fault the pointing hand lands on; the bud hums softly (glint/shimmer);
BIG MOMENT on "Wisdom": shimmer + bloom_pad + soft boom, after a still hold of tanpura + ambience only. Structure from cues_s039.py."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s041"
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
amb("complaints", "lunch", "amb_battlefield", 0.26)
amb("traffic", "family", "amb_night", 0.40)
amb("nothing right", "nothing right", "amb_battlefield", 0.26)
amb("deepest secret", "ready to tell", "amb_night", 0.38)
amb("but first", "one quality", "amb_forest", 0.36)
amb("to you", "declare", "amb_battlefield", 0.24)
amb("secret thing", "secret thing", "amb_night", 0.36)
amb("wisdom", "knowledge", "amb_cosmic", 0.40)
amb("knowing it", "freed", "amb_night", 0.38)
amb("notice", "notice", "amb_battlefield", 0.24); amb("fault-finding", "fault-finding", "amb_night", 0.36)
amb("my reading", "my reading", "amb_battlefield", 0.24)
amb("before", "good thing", "amb_forest", 0.36); amb("beside you", "beside you", "amb_night", 0.36)
amb("ride home", "ride home", "amb_forest", 0.36)
amb("card", "card", "amb_cosmic", 0.40); amb("loop", "loop", "amb_battlefield", 0.26)
# hook: a dull tick on each fault; the bud glints once
for i in range(5): c("complaints", 0.35 + i * 0.55, "tick", 0.3, 0.3)
c("complaints", 0.2, "glint", 0.26, -0.3); c("lunch", 0.2, "swish_soft", 0.22, 0.3); c("lunch", 1.6, "breath_sigh", 0.24)
c("traffic", 0.1, "footstep_stone", 0.24, seed=1); c("traffic", 0.6, "footstep_stone", 0.24, seed=2)
for i in range(3): c("traffic", 0.9 + i * 0.6, "tick", 0.28, -0.3)
for i in range(4): c("food", 0.1 + i * 0.55, "tick", 0.28, -0.2)
c("family", 0.3, "phone_buzz", 0.18, -0.2); c("family", 1.4, "breath_sigh", 0.26)
c("nothing right", 0.2, "tick", 0.26, -0.4); c("nothing right", 0.8, "tick", 0.26, -0.4); c("nothing right", 0.5, "glint", 0.22, 0.3)
c("deepest secret", 0.2, "shimmer", 0.26); c("ready to tell", 0.3, "glint", 0.26)
c("but first", 0.1, "footstep_dirt", 0.22, seed=3); c("but first", 0.3, "tick", 0.24, -0.4); c("but first", 0.9, "tick", 0.24, -0.4)
c("one quality", 0.6, "cloth_rustle", 0.22)
c("to you", 0.3, "shimmer", 0.24)
c("find fault", 0.25, "swish_soft", 0.3); c("find fault", 0.6, "cloth_rustle", 0.22)
c("declare", 0.3, "chime_cloud", 0.22)
c("secret thing", 0.1, "riser", 0.22)
# BIG MOMENT: "Wisdom" (hold before it = tanpura + ambience only)
c("wisdom", 0.0, "shimmer", 0.5); c("wisdom", 0.08, "bloom_pad", 0.55); c("wisdom", 0.08, "boom_sub", 0.26); c("wisdom", 0.5, "chime_cloud", 0.3)
c("knowledge", 0.2, "shimmer", 0.22)
c("knowing it", 0.3, "bell_soft", 0.24)
c("freed", rl("freed", "l09", 5), "chime_cloud", 0.3); c("freed", rl("freed", "l09", 5) + 0.05, "bloom_pad", 0.3)
c("notice", 0.2, "footstep_dirt", 0.22, seed=4); c("notice", 0.8, "footstep_dirt", 0.22, seed=5)
for i in range(3): c("fault-finding", 0.3 + i * 0.5, "tick", 0.24, -0.3)
c("my reading", 0.5, "shimmer", 0.2)
c("before", 0.9, "cloth_rustle", 0.22); c("before", 1.6, "glint", 0.3)
c("good thing", 0.5, "shimmer", 0.3); c("good thing", 0.55, "bell_soft", 0.26)
c("beside you", 0.3, "chime_cloud", 0.22)
c("ride home", 0.1, "footstep_dirt", 0.24, seed=6); c("ride home", 0.7, "footstep_dirt", 0.24, seed=7)
c("card", 0.0, "boom_sub", 0.3); c("card", 0.1, "bloom_pad", 0.42); c("card", 0.5, "bell_soft", 0.36); c("card", 4.0, "chime_cloud", 0.24)
c("loop", 0.0, "swish_soft", 0.24); c("loop", 0.5, "tick", 0.28, 0.3)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
