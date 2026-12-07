#!/usr/bin/env python3
"""Sound design cue sheet for s014 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Every cue is tied to a shot start."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s014"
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
amb("fork", "year gone", "amb_forest", 0.5)
amb("arjuna told", "one way", "amb_battlefield", 0.36)
amb("every path", "choose nothing", "amb_forest", 0.5)
amb("spinning", "do me good", "amb_battlefield", 0.38)
amb("your work", "doing", "amb_palace", 0.45)
amb("better", "better", "amb_cosmic", 0.42)
amb("krishna laughs", "your body", "amb_battlefield", 0.3)
amb("thinking forever", "not thinking", "amb_forest", 0.48)
amb("card a", "card a", "amb_cosmic", 0.42)
amb("card b", "loop", "amb_forest", 0.48)
# hook: left two steps, stop; right two steps, stop
for k, dt in enumerate((0.1, 0.5)): c("fork", dt, "footstep_dirt", 0.42, -0.2 - 0.1 * k, seed=k + 3)
c("fork", 0.85, "shimmer", 0.34, -0.5); c("fork", 0.95, "breath_sigh", 0.3)
for k, dt in enumerate((0.08, 0.45)): c("right", dt, "footstep_dirt", 0.42, 0.1 + 0.1 * k, seed=k + 6)
c("right", 0.8, "glint", 0.4, 0.4)
c("or study", 0.25, "glint", 0.36, 0.3); c("or study", 0.9, "tick", 0.3)
c("year gone", 0.0, "swish_long", 0.32, pan_from=0.3, pan_to=-0.3)
for k in range(4): c("year gone", 0.4 + 0.55 * k, "tick", 0.28, 0.0)
c("year gone", 1.0, "wind_gust", 0.26, -0.2)
c("arjuna told", 0.0, "drum_low", 0.42); c("arjuna told", 0.05, "swish_soft", 0.3, pan_from=0.4, pan_to=-0.3); c("arjuna told", 0.6, "cloth_rustle", 0.3, -0.2)
c("one way", 0.0, "whoosh_deep", 0.36, pan_from=-0.3, pan_to=0.2); c("one way", 0.3, "shimmer", 0.38)
# every path good, every path scary
c("every path", 0.0, "chime_cloud", 0.3, -0.3); c("every path", 0.35, "glint", 0.34, 0.3); c("every path", 0.7, "glint", 0.32, -0.2); c("every path", 1.0, "glint", 0.32, 0.2)
c("fear", 0.1, "heartbeat", 0.5); c("fear", 0.8, "heartbeat", 0.45)
c("choose nothing", 0.1, "breath_sigh", 0.45); c("choose nothing", 0.5, "cloth_rustle", 0.3); c("choose nothing", 0.8, "boom_sub", 0.22)
# arjuna asks
c("spinning", 0.0, "riser", 0.28, dur=1.4); c("spinning", 0.3, "hand_clench", 0.35); c("spinning", 0.5, "whoosh_deep", 0.26, pan_from=-0.5, pan_to=0.5)
c("my mind", 0.2, "heartbeat", 0.5); c("my mind", 0.9, "heartbeat", 0.45)
for k, dt in enumerate((0.1, 0.45, 0.8)): c("for certain", dt, "footstep_dirt", 0.42, -0.2 + 0.1 * k, seed=k + 11)
c("for certain", 1.0, "cloth_rustle", 0.3)
c("do me good", 0.3, "bell_soft", 0.28); c("do me good", 0.55, "glint", 0.38, 0.2)
# krishna answers
c("your work", 0.0, "swish_soft", 0.32); c("your work", 0.3, "bloom_pad", 0.42); c("your work", 0.8, "shimmer", 0.38, 0.2)
c("doing", 0.4, "glint", 0.4, 0.2); c("doing", 0.6, "bell_soft", 0.26)
c("better", 0.0, "boom_sub", 0.32); c("better", 0.3, "shimmer", 0.34, 0.2); c("better", 1.2, "chime_cloud", 0.32)
c("krishna laughs", 0.2, "bell_soft", 0.28); c("krishna laughs", 0.45, "glint", 0.38, 0.2)
c("your body", 0.2, "cloth_rustle", 0.35); c("your body", 1.0, "heartbeat", 0.35); c("your body", 1.3, "bloom_pad", 0.3)
# meaning
c("thinking forever", 0.0, "swish_long", 0.32, pan_from=-0.3, pan_to=0.3)
for k in range(5): c("thinking forever", 0.5 + 0.6 * k, "tick", 0.26)
c("most expensive", 0.15, "glint", 0.3, -0.3); c("most expensive", 0.5, "bell_soft", 0.22)
# one step: doors fold into the path
c("pick one", 0.0, "drum_low", 0.38); c("pick one", 0.25, "swish_soft", 0.3); c("pick one", 0.9, "cloth_rustle", 0.3); c("pick one", 1.0, "glint", 0.36, 0.3)
c("one step", 0.15, "footstep_dirt", 0.5, 0.0, seed=21); c("one step", 0.3, "whoosh_deep", 0.36, pan_from=-0.4, pan_to=0.4)
c("one step", 0.6, "riser", 0.26, dur=0.6); c("one step", 0.7, "bloom_pad", 0.46); c("one step", 0.75, "shimmer", 0.42, 0.3)
for k in range(6): c("one step", 0.7 + 0.13 * k, "glint", 0.26, -0.2 + 0.1 * k)
for k, dt in enumerate((0.1, 0.48, 0.86, 1.24, 1.62)): c("path clear", dt, "footstep_dirt", 0.4, -0.2 + 0.1 * k, seed=k + 25)
c("path clear", 0.9, "chime_cloud", 0.32)
c("not thinking", 0.2, "bell_soft", 0.26); c("not thinking", 0.5, "glint", 0.3, 0.2)
# card + loop
c("card a", 0.0, "boom_sub", 0.32); c("card a", 0.1, "bloom_pad", 0.45); c("card a", 0.5, "bell_soft", 0.38)
c("card b", 0.1, "swish_soft", 0.3); c("card b", 0.5, "glint", 0.3, -0.3); c("card b", 0.8, "glint", 0.3, 0.3)
c("loop", 0.0, "swish_soft", 0.28); c("loop", 0.3, "footstep_dirt", 0.3, -0.2, seed=40)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
