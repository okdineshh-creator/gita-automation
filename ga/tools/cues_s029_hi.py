#!/usr/bin/env python3
"""Sound design cue sheet for s029 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Every cue is tied to a shot start. The brow-star rings a glint/shimmer each time it appears; a snap for 'hey you'."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s029"
ga_env.setup(EP, 60, 1.0)
import render3
film, _ = render3.load_film(EP)
T = {s.name: s.t0 for s in film.shots}; D = film.duration; ends = {s.name: s.t1 for s in film.shots}
cues = []
def c(shot, dt, sound, gain=0.5, pan=0.0, **k): cues.append(dict(t=round(T[shot] + dt, 3), sound=sound, gain=gain, pan=pan, **k))
def amb(first, last, sound, gain, **k):
    t0 = T[first]; t1 = ends[last]
    cues.append(dict(t=round(max(0, t0 - 0.12), 3), sound=sound, gain=gain, dur=round(t1 - t0 + 0.3, 3), fade=0.25, **k))
cues.append(dict(t=0.0, sound="bed", gain=0.3, dur=round(D, 3), fade_in=0.4, fade_out=0.5))
amb("yes sir", "hey you", "amb_palace", 0.4)
amb("krishna said", "krishna said", "amb_night", 0.36)
amb("how they look", "how they look", "amb_forest", 0.36)
amb("big title", "no glance", "amb_palace", 0.4)
amb("never named", "only told", "amb_night", 0.36)
amb("how the wise see", "how the wise see", "amb_forest", 0.36)
amb("the wise", "brahmana", "amb_cosmic", 0.42)
amb("cow elephant", "cow elephant", "amb_forest", 0.36)
amb("a dog", "counted lowest", "amb_palace", 0.4)
amb("same eyes", "same eyes", "amb_night", 0.36)
amb("the chair", "all three", "amb_palace", 0.42)
amb("card", "card", "amb_cosmic", 0.42)
amb("loop", "loop", "amb_palace", 0.4)
# hook: bow to the star, snap at the attendant
c("yes sir", 0.0, "shimmer", 0.4); c("yes sir", 0.2, "cloth_rustle", 0.32); c("yes sir", 0.6, "glint", 0.34, 0.3)
c("hey you", 0.2, "hand_clench", 0.4, 0.2); c("hey you", 0.5, "tick", 0.32, -0.2); c("hey you", 0.9, "breath_sigh", 0.26, -0.3)
c("krishna said", 0.1, "bell_soft", 0.28); c("krishna said", 0.6, "cloth_rustle", 0.26, 0.3)
c("how they look", 0.1, "chime_cloud", 0.28); c("how they look", 0.6, "glint", 0.28)
# the head bows to the title; the attendant gets no glance
c("big title", 0.0, "swish_long", 0.28, pan_from=-0.4, pan_to=0.4); c("big title", 0.4, "cloth_rustle", 0.32); c("big title", 0.5, "shimmer", 0.34, 0.3)
c("head bows", 0.1, "breath_sigh", 0.3); c("head bows", 0.3, "glint", 0.3, 0.3)
for k, dt in enumerate((0.0, 0.45, 0.9)): c("brings water", dt, "footstep_stone", 0.28, -0.3 + 0.15 * k, seed=k + 3)
c("brings water", 0.2, "bell_soft", 0.2)
for k, dt in enumerate((0.0, 0.4, 0.8, 1.2)): c("opens door", dt, "footstep_stone", 0.32, -0.4 + 0.25 * k, seed=k + 7)
c("no glance", 0.0, "swish_soft", 0.28, pan_from=-0.5, pan_to=0.5); c("no glance", 0.6, "heartbeat", 0.3)
for k, dt in enumerate((0.1, 0.5)): c("no glance", dt, "footstep_stone", 0.3, 0.1 * k, seed=k + 11)
# Krishna named no boss; only how the wise see
for k, dt in enumerate((0.0, 0.45, 0.9)): c("never named", dt, "footstep_stone", 0.26, -0.2, seed=k + 13)
c("never named", 1.4, "cloth_rustle", 0.28)
c("palm star", 0.1, "shimmer", 0.4); c("palm star", 0.4, "glint", 0.34)
c("only told", 0.1, "swish_soft", 0.24, pan_from=0.4, pan_to=0.0); c("only told", 1.0, "glint", 0.28, 0.2)
c("how the wise see", 0.0, "whoosh_deep", 0.3); c("how the wise see", 0.4, "bell_soft", 0.28)
# Krishna speaks 5.18: each being gets the star
c("the wise", 0.0, "boom_sub", 0.3); c("the wise", 0.2, "shimmer", 0.4); c("the wise", 0.5, "bloom_pad", 0.36)
c("brahmana", 0.2, "glint", 0.38); c("brahmana", 0.5, "cloth_rustle", 0.26)
c("cow elephant", 0.15, "glint", 0.36, 0.2); c("cow elephant", 0.9, "glint", 0.36, -0.2)
c("a dog", 0.3, "glint", 0.4); c("a dog", 0.5, "chime_cloud", 0.26)
c("counted lowest", 0.6, "glint", 0.4); c("counted lowest", 0.8, "breath_sigh", 0.26)
c("same eyes", 0.0, "riser", 0.26); c("same eyes", 0.3, "bell_soft", 0.3)
# same light on the king, the waiter, the dog
c("the chair", 0.0, "drum_low", 0.3); c("the chair", 0.3, "shimmer", 0.34)
c("king brow", 0.1, "glint", 0.36); c("waiter brow", 0.1, "glint", 0.36)
c("all three", 0.0, "bloom_pad", 0.4); c("all three", 0.2, "cloth_rustle", 0.3); c("all three", 0.5, "chime_cloud", 0.32)
# card + loop
c("card", 0.0, "boom_sub", 0.3); c("card", 0.1, "bloom_pad", 0.42); c("card", 0.5, "bell_soft", 0.34); c("card", 4.5, "chime_cloud", 0.26)
c("loop", 0.0, "swish_soft", 0.26); c("loop", 0.3, "shimmer", 0.3)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
