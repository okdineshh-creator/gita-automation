#!/usr/bin/env python3
"""Sound design cue sheet for s030 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Every cue is tied to a shot start."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s030"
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
amb("lecture", "same as ever", "amb_palace", 0.3)
amb("krishna asked", "blunt question", "amb_battlefield", 0.38)
amb("force", "force", "amb_palace", 0.3)
amb("hundred times", "vahi ka vahi", "amb_forest", 0.48)
amb("even the wise", "even the wise", "amb_cosmic", 0.42)
amb("own nature", "own nature", "amb_battlefield", 0.36)
amb("all beings", "follow nature", "amb_forest", 0.48)
amb("what will force", "notice", "amb_battlefield", 0.34)
amb("never change", "taking hurt", "amb_palace", 0.3)
amb("krishna says", "krishna says", "amb_battlefield", 0.34)
amb("everyone", "everyone", "amb_cosmic", 0.42)
amb("you first", "pushing", "amb_palace", 0.3)
amb("one like it", "in you too", "amb_forest", 0.46)
amb("look first", "look first", "amb_palace", 0.3)
amb("card", "card", "amb_cosmic", 0.42)
amb("loop", "loop", "amb_palace", 0.3)
# hook: the lecture, the push, the needle swings back
c("lecture", 0.0, "glint", 0.4, 0.2); c("lecture", 0.05, "cloth_rustle", 0.36, -0.2)
c("lecture", 1.0, "swish_soft", 0.34, pan_from=-0.2, pan_to=0.2); c("lecture", 1.25, "tick", 0.42, 0.2)
for k, dt in enumerate((1.6, 1.75, 1.9, 2.05)): c("lecture", dt, "tick", 0.3 - 0.04 * k, 0.2)
c("lecture", 2.1, "shimmer", 0.3, 0.2)
c("same as ever", 0.3, "glint", 0.36, 0.1); c("same as ever", 0.9, "breath_sigh", 0.22)
c("krishna asked", 0.0, "whoosh_deep", 0.36, pan_from=-0.4, pan_to=0.3); c("krishna asked", 0.5, "chime_cloud", 0.3, 0.3); c("krishna asked", 0.8, "wind_gust", 0.22, -0.3)
c("blunt question", 0.1, "bell_soft", 0.3); c("blunt question", 0.6, "glint", 0.34, 0.2)
c("force", 0.0, "swish_long", 0.36, pan_from=-0.3, pan_to=0.3); c("force", 0.35, "tick", 0.45, 0.2)
for k, dt in enumerate((0.7, 0.85, 1.0, 1.15)): c("force", dt, "tick", 0.32 - 0.04 * k, 0.2)
c("force", 1.2, "hand_clench", 0.4, -0.2)
# hundred times, they nod, same as ever
c("hundred times", 0.1, "cloth_rustle", 0.34, -0.3); c("hundred times", 0.9, "cloth_rustle", 0.3, -0.3); c("hundred times", 1.0, "glint", 0.3, 0.3)
c("they nod", 0.1, "cloth_rustle", 0.22, 0.2); c("they nod", 0.7, "cloth_rustle", 0.2, 0.2)
c("vahi ka vahi", 0.1, "breath_sigh", 0.46); c("vahi ka vahi", 0.5, "drum_low", 0.28)
# Krishna
c("even the wise", 0.0, "whoosh_deep", 0.36, pan_from=-0.4, pan_to=0.2); c("even the wise", 0.2, "bloom_pad", 0.42); c("even the wise", 0.6, "shimmer", 0.36, 0.2)
c("own nature", 0.3, "swish_soft", 0.26); c("own nature", 0.4, "glint", 0.32, 0.2)
c("all beings", 0.0, "wind_gust", 0.22, -0.2); c("all beings", 0.3, "footstep_dirt", 0.24, -0.3, seed=4); c("all beings", 0.5, "shimmer", 0.3)
c("follow nature", 0.4, "bell_soft", 0.32); c("follow nature", 0.5, "glint", 0.36)
c("what will force", 0.1, "chime_cloud", 0.32); c("what will force", 0.4, "glint", 0.36, 0.1)
# honesty
c("notice", 0.0, "drum_low", 0.32); c("notice", 0.3, "cloth_rustle", 0.28); c("notice", 0.6, "glint", 0.3, 0.2)
c("never change", 0.3, "glint", 0.3, 0.1); c("never change", 0.4, "cloth_rustle", 0.24)
c("taking hurt", 0.2, "cloth_rustle", 0.26, 0.2); c("taking hurt", 0.4, "heartbeat", 0.34)
c("krishna says", 0.0, "swish_soft", 0.3); c("krishna says", 0.3, "chime_cloud", 0.32); c("krishna says", 0.6, "glint", 0.34, 0.2)
c("everyone", 0.0, "boom_sub", 0.3); c("everyone", 0.3, "shimmer", 0.36); c("everyone", 0.6, "bloom_pad", 0.36)
c("you first", 0.2, "cloth_rustle", 0.3); c("you first", 0.3, "glint", 0.46); c("you first", 0.35, "heartbeat", 0.42)
# pushing; the needle in you
c("pushing", 0.3, "swish_soft", 0.32, pan_from=0.3, pan_to=-0.2); c("pushing", 0.5, "tick", 0.42, -0.2)
for k, dt in enumerate((0.85, 1.0, 1.15, 1.3)): c("pushing", dt, "tick", 0.3 - 0.04 * k, -0.2)
c("one like it", 0.2, "heartbeat", 0.46); c("one like it", 0.4, "glint", 0.44); c("one like it", 0.5, "riser", 0.24)
c("in you too", 0.1, "cloth_rustle", 0.34); c("in you too", 0.3, "shimmer", 0.42); c("in you too", 0.4, "bloom_pad", 0.4)
c("look first", 0.2, "bell_soft", 0.34); c("look first", 1.2, "breath_sigh", 0.28)
# card + loop
c("card", 0.0, "boom_sub", 0.3); c("card", 0.1, "bloom_pad", 0.42); c("card", 0.6, "bell_soft", 0.36); c("card", 2.0, "shimmer", 0.26, 0.2)
c("loop", 0.0, "swish_soft", 0.28); c("loop", 0.1, "glint", 0.36, 0.2)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
