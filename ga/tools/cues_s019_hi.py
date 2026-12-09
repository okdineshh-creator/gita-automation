#!/usr/bin/env python3
"""Sound design cue sheet for s019 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Every cue is tied to a shot start."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s019"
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
amb("sits up", "same reel", "amb_night", 0.42)
amb("krishna said", "krishna said", "amb_cosmic", 0.42)
amb("cross over", "cross over", "amb_battlefield", 0.24)
amb("close eyes", "close eyes", "amb_night", 0.42)
amb("that day", "that day", "amb_forest", 0.44)
amb("never good", "listen", "amb_night", 0.42)
amb("told arjuna", "carried", "amb_battlefield", 0.24)
amb("burning fire", "wood to ash", "amb_forest", 0.46)
amb("fire of wisdom", "fire of wisdom", "amb_cosmic", 0.42)
amb("all ash", "all ash", "amb_night", 0.42)
amb("notice", "notice", "amb_forest", 0.44)
amb("understanding", "understanding", "amb_battlefield", 0.24)
amb("you hurt", "fix it", "amb_forest", 0.46)
amb("reel off", "reel off", "amb_night", 0.42)
amb("one day", "one day", "amb_battlefield", 0.24)
amb("whole story", "whole story", "amb_forest", 0.46)
amb("card", "card", "amb_cosmic", 0.42)
amb("loop", "loop", "amb_night", 0.42)
# hook: sits up in bed, the red water rises
c("sits up", 0.0, "bed_creak", 0.5, -0.1); c("sits up", 0.05, "cloth_rustle", 0.4); c("sits up", 0.1, "heartbeat", 0.48)
c("sits up", 0.3, "drum_low", 0.3); c("sits up", 0.65, "heartbeat", 0.42); c("sits up", 1.0, "breath_sigh", 0.32)
c("every night", 0.0, "whoosh_deep", 0.3, pan_from=0.3, pan_to=-0.2); c("every night", 0.4, "tick", 0.22, 0.3)
c("same reel", 0.2, "heartbeat", 0.48); c("same reel", 0.9, "breath_sigh", 0.3)
c("krishna said", 0.0, "swish_soft", 0.3); c("krishna said", 0.2, "bloom_pad", 0.4); c("krishna said", 0.45, "shimmer", 0.36, 0.2)
c("cross over", 0.0, "wind_gust", 0.26, -0.3); c("cross over", 1.45, "chime_cloud", 0.36); c("cross over", 1.5, "glint", 0.34, 0.1)
# that day, again
c("close eyes", 0.1, "cloth_rustle", 0.3); c("close eyes", 0.45, "heartbeat", 0.46)
c("that day", 0.0, "whoosh_deep", 0.4, pan_from=-0.4, pan_to=0.3); c("that day", 0.15, "boom_sub", 0.3); c("that day", 0.3, "hand_clench", 0.36)
c("never good", 0.1, "bed_creak", 0.34); c("never good", 0.4, "breath_sigh", 0.42)
c("listen", 0.2, "cloth_rustle", 0.3); c("listen", 0.6, "glint", 0.4, 0.3)
c("told arjuna", 0.0, "swish_long", 0.3, pan_from=-0.3, pan_to=0.3); c("told arjuna", 0.5, "bell_soft", 0.3)
# Krishna 4.36
c("even if", 0.2, "chime_cloud", 0.32); c("even if", 0.6, "shimmer", 0.36, -0.1)
c("worst sinner", 0.3, "heartbeat", 0.44); c("worst sinner", 1.0, "breath_sigh", 0.3)
c("raft of wisdom", 0.3, "swish_soft", 0.3); c("raft of wisdom", 0.45, "bloom_pad", 0.44); c("raft of wisdom", 0.5, "shimmer", 0.42)
for k, dt in enumerate((0.1, 0.45, 0.8, 1.15)): c("carried", dt, "footstep_dirt", 0.26, -0.3 + 0.15 * k, seed=k + 3)
c("carried", 0.6, "glint", 0.32, 0.2)
# Krishna 4.37: fire
c("burning fire", 0.0, "wind_gust", 0.22, 0.3); c("burning fire", 0.1, "swish_soft", 0.26); c("burning fire", 0.6, "glint", 0.3, 0.3)
c("wood to ash", 0.1, "drum_low", 0.3); c("wood to ash", 0.9, "breath_sigh", 0.2)
c("fire of wisdom", 0.0, "boom_sub", 0.32); c("fire of wisdom", 0.2, "bloom_pad", 0.42); c("fire of wisdom", 1.0, "shimmer", 0.38)
c("all ash", 0.2, "whoosh_deep", 0.3, pan_from=0.3, pan_to=-0.3); c("all ash", 0.9, "chime_cloud", 0.34); c("all ash", 1.0, "glint", 0.32, -0.2)
# understanding, repair
c("notice", 0.3, "cloth_rustle", 0.26); c("notice", 0.6, "glint", 0.32, 0.3)
c("understanding", 0.1, "wind_gust", 0.2, -0.2); c("understanding", 0.4, "bell_soft", 0.3)
c("you hurt", 0.1, "footstep_dirt", 0.28, -0.2, seed=9); c("you hurt", 0.6, "cloth_rustle", 0.32); c("you hurt", 1.3, "shimmer", 0.36)
c("fix it", 0.2, "cloth_rustle", 0.28, 0.2); c("fix it", 0.3, "chime_cloud", 0.32)
c("reel off", 0.1, "bed_creak", 0.3); c("reel off", 0.35, "whoosh_deep", 0.3); c("reel off", 0.6, "bloom_pad", 0.42); c("reel off", 0.65, "shimmer", 0.38)
# one day, whole story
c("one day", 0.0, "swish_long", 0.28, pan_from=0.3, pan_to=-0.2); c("one day", 0.6, "glint", 0.3)
c("whole story", 0.2, "breath_sigh", 0.28); c("whole story", 0.5, "bell_soft", 0.3)
# card + loop
c("card", 0.0, "boom_sub", 0.3); c("card", 0.1, "bloom_pad", 0.42); c("card", 0.6, "bell_soft", 0.36); c("card", 2.0, "shimmer", 0.26, 0.2)
c("loop", 0.0, "swish_soft", 0.28); c("loop", 0.1, "heartbeat", 0.4)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
