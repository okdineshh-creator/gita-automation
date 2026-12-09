#!/usr/bin/env python3
"""Sound design cue sheet for s011 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Every cue is tied to a shot start."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s011"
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
amb("cheer", "red insert", "amb_battlefield", 0.36)
amb("listen", "loves", "amb_palace", 0.42)
amb("cheering", "one sneered", "amb_battlefield", 0.4)
amb("till night", "till night", "amb_night", 0.5)
amb("krishna same", "krishna same", "amb_cosmic", 0.42)
amb("enemy friend", "honour insult", "amb_palace", 0.42)
amb("blame praise", "content", "amb_forest", 0.42)
amb("whatever comes", "whatever comes", "amb_palace", 0.4)
amb("steady", "steady", "amb_cosmic", 0.42)
amb("dear", "dear", "amb_forest", 0.42)
amb("didnt say", "feel nothing", "amb_battlefield", 0.3)
amb("weigh both", "weigh both", "amb_forest", 0.42)
amb("praise came", "criticism", "amb_battlefield", 0.36)
amb("both arrive", "both arrive", "amb_palace", 0.4)
amb("card a", "card a", "amb_cosmic", 0.42)
amb("card b", "loop", "amb_battlefield", 0.32)
# hook: cheers, the sneer, the red light lands, head drops
c("cheer", 0.0, "swish_soft", 0.3, pan_from=-0.3, pan_to=0.2); c("cheer", 0.25, "glint", 0.35, -0.4); c("cheer", 0.55, "glint", 0.32, -0.2)
c("cheer", 0.45, "whoosh_deep", 0.34, pan_from=0.5, pan_to=0.0); c("cheer", 1.05, "boom_sub", 0.3); c("cheer", 1.1, "heartbeat", 0.4)
c("sneer", 0.2, "cloth_rustle", 0.35, 0.3); c("sneer", 0.3, "tick", 0.3, 0.3)
c("head drops", 0.1, "breath_sigh", 0.45); c("head drops", 0.5, "heartbeat", 0.45)
c("red insert", 0.2, "heartbeat", 0.4); c("red insert", 0.6, "phone_buzz", 0.2, 0.2); c("red insert", 1.0, "heartbeat", 0.36)
c("listen", 0.0, "whoosh_deep", 0.4, pan_from=-0.4, pan_to=0.2); c("listen", 0.3, "bloom_pad", 0.4); c("listen", 0.6, "shimmer", 0.36, 0.2)
c("loves", 0.2, "bell_soft", 0.34); c("loves", 0.9, "glint", 0.3, 0.2)
# everyone cheered, one sneered, till night
c("cheering", 0.0, "swish_long", 0.34, pan_from=-0.4, pan_to=0.4)
for k, dt in enumerate((0.3, 0.75, 1.2, 1.65)): c("cheering", dt, "glint", 0.32, -0.5 + 0.33 * k)
c("one sneered", 0.0, "drum_low", 0.38); c("one sneered", 0.4, "tick", 0.32, 0.2); c("one sneered", 1.5, "hand_clench", 0.3)
c("till night", 0.1, "bed_creak", 0.3); c("till night", 0.5, "heartbeat", 0.4); c("till night", 1.4, "breath_sigh", 0.42)
# Krishna
c("krishna same", 0.0, "boom_sub", 0.3); c("krishna same", 0.1, "bloom_pad", 0.42); c("krishna same", 0.9, "shimmer", 0.36)
c("enemy friend", 0.0, "swish_soft", 0.3); c("enemy friend", 0.3, "chime_cloud", 0.32)
c("honour insult", 0.5, "bell_soft", 0.32); c("honour insult", 0.55, "glint", 0.32, 0.2)
c("blame praise", 0.0, "swish_long", 0.34, pan_from=-0.3, pan_to=0.3); c("blame praise", 0.8, "shimmer", 0.38)
c("as equal", 0.1, "bell_soft", 0.36); c("as equal", 0.2, "glint", 0.3, -0.3); c("as equal", 0.2, "glint", 0.3, 0.3)
c("content", 0.2, "breath_sigh", 0.36); c("content", 0.3, "sit_thump", 0.2)
for k, dt in enumerate((0.1, 0.45, 0.8, 1.15)): c("whatever comes", dt, "footstep_stone", 0.36, -0.2 + 0.1 * k, seed=k + 3)
c("steady", 0.0, "boom_sub", 0.26); c("steady", 0.2, "cloth_rustle", 0.3); c("steady", 0.4, "bloom_pad", 0.42)
c("dear", 0.3, "chime_cloud", 0.34); c("dear", 1.4, "glint", 0.3, 0.2)
# narrator: feel it, but weigh both alike
c("didnt say", 0.3, "cloth_rustle", 0.34); c("didnt say", 0.4, "heartbeat", 0.32)
c("feel nothing", 0.4, "breath_sigh", 0.4); c("feel nothing", 1.2, "glint", 0.32, -0.3)
c("weigh both", 0.1, "swish_soft", 0.3); c("weigh both", 0.9, "glint", 0.36, -0.3); c("weigh both", 0.95, "glint", 0.36, 0.3); c("weigh both", 1.0, "bell_soft", 0.3)
c("praise came", 0.0, "swish_soft", 0.3, pan_from=-0.3, pan_to=0.2); c("praise came", 0.3, "glint", 0.36, -0.3); c("praise came", 0.7, "shimmer", 0.3)
c("criticism", 0.2, "whoosh_deep", 0.32, pan_from=0.5, pan_to=0.1); c("criticism", 1.0, "glint", 0.36, 0.2); c("criticism", 1.1, "bell_soft", 0.3)
for k, dt in enumerate((0.1, 0.5, 0.9, 1.3)): c("both arrive", dt, "footstep_stone", 0.36, -0.3 + 0.12 * k, seed=k + 9)
c("both arrive", 1.6, "chime_cloud", 0.34)
# card + loop
c("card a", 0.0, "boom_sub", 0.3); c("card a", 0.1, "bloom_pad", 0.45); c("card a", 0.5, "bell_soft", 0.36)
c("card b", 0.1, "swish_soft", 0.3); c("card b", 1.6, "glint", 0.3, 0.3); c("card b", 1.7, "chime_cloud", 0.28)
c("loop", 0.0, "swish_soft", 0.28)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
