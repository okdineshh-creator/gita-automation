#!/usr/bin/env python3
"""Sound design cue sheet for s046 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
The fire: each light dropped = glint + a soft wind_gust as it catches; the BIG MOMENT on "satisfied" = shimmer + bloom_pad
+ soft boom + whoosh (only the tanpura and ambience in the breath shot before it); counting-down ticks, a hand_clench on
"close your hand", then the fire sinking back is a quiet breath. Every cue hangs on a shot start or a real word time."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s046"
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
# ambience per location (contiguous groups)
for a_, b_ in (("drop","six"), ("just one more","just one more"), ("never watch","never watch"), ("next counts down","close your hand"), ("sinks back","small steady"), ("loop","loop")):
    amb(a_, b_, "amb_forest", 0.46)
for a_, b_ in (("with lunch","lunch cold"), ("form of desire","form of desire"), ("my reading","makes it taller")):
    amb(a_, b_, "amb_palace", 0.42)
for a_, b_ in (("and then","wanting fire"), ("is never","is never"), ("feed nothing","feed nothing")):
    amb(a_, b_, "amb_night", 0.42)
for a_, b_ in (("kaunteya","enemy of the wise"), ("like fire","like fire"), ("satisfied","satisfied"), ("wanting itself","wanting itself"), ("card","card")):
    amb(a_, b_, "amb_cosmic", 0.40)
# hook: the light in his hand glints, drops, the fire catches; the next light glints
c("drop", 0.05, "glint", 0.32, 0.1); c("drop", 0.95, "shimmer", 0.28); c("drop", 1.15, "wind_gust", 0.26); c("drop", 1.4, "glint", 0.3, 0.2)
c("six", 0.1, "swish_soft", 0.24); c("six", 0.4, "heartbeat", 0.28); c("six", 1.3, "glint", 0.26, 0.3)
c("with lunch", 0.0, "swish_soft", 0.24); c("with lunch", 1.05, "shimmer", 0.26); c("with lunch", 1.25, "wind_gust", 0.22)
c("three oclock", 0.1, "bed_creak", 0.22, -0.2); c("three oclock", 1.0, "breath_sigh", 0.28); c("three oclock", 1.9, "tick", 0.2)
c("lunch cold", 0.0, "swish_soft", 0.24); c("lunch cold", 0.95, "shimmer", 0.28); c("lunch cold", 1.1, "wind_gust", 0.24); c("lunch cold", 1.3, "glint", 0.3, 0.3)
c("just one more", 0.0, "whoosh_deep", 0.24); c("just one more", 0.2, "footstep_dirt", 0.26, 0.2, seed=1); c("just one more", 0.8, "footstep_dirt", 0.24, 0.3, seed=2)
c("and then", 0.0, "swish_soft", 0.24); c("and then", 0.75, "shimmer", 0.28); c("and then", 0.95, "wind_gust", 0.24); c("and then", 1.3, "glint", 0.3, 0.3)
c("krishna compared", 0.0, "whoosh_deep", 0.26); c("krishna compared", 0.4, "chime_cloud", 0.26)
c("wanting fire", 0.0, "swish_long", 0.26, pan_from=-0.3, pan_to=0.3); c("wanting fire", 0.8, "wind_gust", 0.26)
c("kaunteya", 0.0, "whoosh_deep", 0.26); c("kaunteya", 0.2, "bell_soft", 0.28, 0.2)
c("enemy of the wise", 0.0, "swish_soft", 0.22); c("enemy of the wise", 0.6, "heartbeat", 0.26)
c("form of desire", 0.0, "swish_soft", 0.24); c("form of desire", 0.5, "heartbeat", 0.3); c("form of desire", 1.0, "wind_gust", 0.22)
c("like fire", 0.0, "swish_soft", 0.22); c("like fire", 0.3, "bell_soft", 0.26, -0.2)
c("is never", 0.0, "swish_soft", 0.16)            # breath shot: tanpura + ambience only, apart from this faint swish
# BIG MOMENT: "satisfied"
c("satisfied", -0.02, "shimmer", 0.5); c("satisfied", 0.05, "bloom_pad", 0.55); c("satisfied", 0.05, "boom_sub", 0.28); c("satisfied", 0.1, "whoosh_deep", 0.3)
c("satisfied", 0.5, "chime_cloud", 0.3)
c("never watch", 0.0, "swish_soft", 0.22); c("never watch", 0.15, "footstep_dirt", 0.24, 0.2, seed=3); c("never watch", 0.8, "footstep_dirt", 0.22, 0.3, seed=4)
c("wanting itself", 0.0, "whoosh_deep", 0.24); c("wanting itself", 0.6, "heartbeat", 0.26)
c("my reading", 0.0, "swish_soft", 0.24); c("my reading", 0.5, "glint", 0.26, -0.2)
c("each yes", 0.0, "swish_soft", 0.2); c("each yes", 0.55, "shimmer", 0.28); c("each yes", 0.8, "wind_gust", 0.28); c("each yes", 0.85, "glint", 0.3)
c("makes it taller", 0.0, "whoosh_deep", 0.26); c("makes it taller", 0.2, "footstep_stone", 0.24, -0.3, seed=5); c("makes it taller", 1.0, "wind_gust", 0.26)
c("next counts down", 0.0, "swish_soft", 0.22)
for tt in (0.3, 0.95, 1.6): c("next counts down", tt, "tick", 0.3)
c("close your hand", 0.0, "swish_soft", 0.22); c("close your hand", 0.35, "hand_clench", 0.36); c("close your hand", 0.9, "breath_sigh", 0.26)
c("feed nothing", 0.0, "swish_soft", 0.2); c("feed nothing", 0.5, "breath_sigh", 0.26); c("feed nothing", 1.2, "bell_soft", 0.22)
c("sinks back", 0.0, "whoosh_deep", 0.2); c("sinks back", 0.2, "bloom_pad", 0.26); c("sinks back", 0.9, "glint", 0.24)
c("small steady", 0.0, "swish_soft", 0.2); c("small steady", 0.4, "bell_soft", 0.22)
c("card", 0.0, "boom_sub", 0.3); c("card", 0.1, "bloom_pad", 0.42); c("card", 0.5, "bell_soft", 0.36); c("card", 4.0, "chime_cloud", 0.24)
c("loop", 0.0, "swish_soft", 0.24); c("loop", 0.5, "glint", 0.3)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
