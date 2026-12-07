#!/usr/bin/env python3
"""Sound design cue sheet for s013 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Every cue is tied to a shot start."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s013"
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
amb("nodding", "plain rule", "amb_night", 0.42)
amb("nodding", "plain rule", "amb_battlefield", 0.16)
amb("you think", "snaps", "amb_night", 0.48)
amb("slack", "hear krishna", "amb_forest", 0.48)
amb("arjuna", "not at all", "amb_night", 0.42)
amb("sleeps too much", "always awake", "amb_night", 0.5)
amb("measured", "measured", "amb_cosmic", 0.42)
amb("work measured", "work measured", "amb_battlefield", 0.3)
amb("sleep wake", "sleep wake", "amb_night", 0.48)
amb("ends sorrow", "ends sorrow", "amb_forest", 0.42)
amb("cutting sleep", "cutting sleep", "amb_night", 0.38)
amb("right tension", "right tension", "amb_forest", 0.45)
amb("straight", "straight", "amb_battlefield", 0.3)
amb("card a", "card a", "amb_cosmic", 0.42)
amb("card b", "loop", "amb_night", 0.48)
# hook: nodding off, jerk awake, reach for the string again
c("nodding", 0.0, "tick", 0.3, 0.2); c("nodding", 0.5, "tick", 0.28, 0.2); c("nodding", 0.6, "breath_sigh", 0.35); c("nodding", 1.3, "cloth_rustle", 0.45)
c("jerk awake", 0.0, "heartbeat", 0.5); c("jerk awake", 0.5, "heartbeat", 0.42)
c("reach again", 0.0, "swish_soft", 0.32, pan_from=-0.3, pan_to=0.3); c("reach again", 0.2, "bow_creak", 0.42, 0.2); c("reach again", 0.5, "cloth_rustle", 0.3)
c("behind", 0.0, "wind_gust", 0.3, -0.3, dur=1.4); c("behind", 0.4, "breath_sigh", 0.4)
c("plain rule", 0.0, "whoosh_deep", 0.36, pan_from=-0.4, pan_to=0.2); c("plain rule", 0.3, "bloom_pad", 0.4); c("plain rule", 0.8, "shimmer", 0.38, 0.2)
# too tight
c("you think", 0.1, "tick", 0.3, 0.3); c("you think", 0.7, "tick", 0.28, 0.3); c("you think", 0.4, "cloth_rustle", 0.3)
c("tighten", 0.2, "hand_clench", 0.4); c("tighten", 0.4, "bow_creak", 0.45, 0.2)
c("too tight", 0.1, "bow_creak", 0.55, 0.2); c("too tight", 1.0, "bow_creak", 0.5, 0.2); c("too tight", 0.0, "riser", 0.3, dur=2.4)
c("shakes", 0.0, "heartbeat", 0.5); c("shakes", 0.35, "heartbeat", 0.5); c("shakes", 0.7, "heartbeat", 0.55); c("shakes", 0.2, "bow_creak", 0.5, 0.3)
c("snaps", 0.0, "bow_release", 0.7, 0.2); c("snaps", 0.02, "boom_sub", 0.4); c("snaps", 0.1, "whoosh_deep", 0.4, pan_from=0.2, pan_to=0.8)
# too slack
c("slack", 0.1, "breath_sigh", 0.42); c("slack", 0.6, "cloth_rustle", 0.3)
c("arrow drops", 0.2, "swish_soft", 0.3, pan_from=-0.1, pan_to=0.4); c("arrow drops", 1.2, "arrow_thunk", 0.32, 0.3)
c("hear krishna", 0.0, "swish_long", 0.34, pan_from=-0.3, pan_to=0.3); c("hear krishna", 0.5, "bell_soft", 0.32); c("hear krishna", 0.6, "glint", 0.38, 0.2)
# 6.16
c("arjuna", 0.0, "drum_low", 0.32); c("arjuna", 0.2, "cloth_rustle", 0.3, 0.3)
c("eats too much", 0.5, "glint", 0.36, 0.1)
c("not at all", 0.4, "cloth_rustle", 0.3); c("not at all", 0.2, "bow_creak", 0.3, 0.2)
c("sleeps too much", 0.0, "swish_soft", 0.28); c("sleeps too much", 0.3, "breath_sigh", 0.32)
c("always awake", 0.0, "tick", 0.32); c("always awake", 0.5, "tick", 0.32); c("always awake", 1.0, "tick", 0.32); c("always awake", 0.6, "bed_creak", 0.35)
# 6.17
c("measured", 0.0, "boom_sub", 0.3); c("measured", 0.3, "bloom_pad", 0.42)
for k in range(5): c("measured", 0.35 + 0.36 * k, "chime_cloud" if k == 4 else "glint", 0.26, 0.3 - 0.1 * k)
for k, dt in enumerate((0.1, 0.5, 0.9)): c("work measured", dt, "footstep_dirt", 0.4, -0.2 + 0.1 * k, seed=k + 3)
c("work measured", 0.6, "bell_soft", 0.26)
c("sleep wake", 0.3, "breath_sigh", 0.3); c("sleep wake", 0.6, "bloom_pad", 0.32)
c("ends sorrow", 0.2, "bell_soft", 0.34); c("ends sorrow", 0.8, "bloom_pad", 0.4); c("ends sorrow", 0.9, "shimmer", 0.34, 0.1)
# meaning
c("cutting sleep", 0.5, "glint", 0.34, 0.2)
c("right tension", 0.2, "bow_creak", 0.34, 0.1); c("right tension", 0.4, "shimmer", 0.36, 0.1); c("right tension", 1.3, "chime_cloud", 0.3)
c("straight", 0.0, "swish_long", 0.36, pan_from=-0.4, pan_to=0.2); c("straight", 0.32, "bow_release", 0.55, -0.1); c("straight", 0.4, "arrow_fly", 0.5, 0.4)
# card + loop
c("card a", 0.0, "boom_sub", 0.32); c("card a", 0.1, "bloom_pad", 0.45); c("card a", 0.5, "bell_soft", 0.38)
c("card b", 0.1, "swish_soft", 0.28); c("card b", 0.9, "breath_sigh", 0.3); c("card b", 1.2, "chime_cloud", 0.28)
c("loop", 0.0, "swish_soft", 0.26); c("loop", 0.3, "tick", 0.26, 0.2)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
