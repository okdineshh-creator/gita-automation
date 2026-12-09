#!/usr/bin/env python3
"""Sound design cue sheet for s003 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Every cue is tied to a shot start."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s003"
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
amb("court", "small", "amb_palace", 0.45)
amb("krishna called", "krishna called", "amb_forest", 0.45)
amb("dangerous", "dangerous", "amb_battlefield", 0.42)
amb("his car", "praise", "amb_palace", 0.45)
amb("own path", "dull", "amb_battlefield", 0.3)
amb("grab", "empty face", "amb_palace", 0.45)
amb("told", "own dharma", "amb_forest", 0.48)
amb("flaws", "flaws", "amb_battlefield", 0.3)
amb("better", "better", "amb_cosmic", 0.42)
amb("done well", "done well", "amb_palace", 0.42)
amb("anothers", "anothers", "amb_battlefield", 0.42)
amb("danger", "danger", "amb_forest", 0.45)
amb("his road", "his road", "amb_palace", 0.42)
amb("your road", "yours", "amb_battlefield", 0.3)
amb("copying", "copying", "amb_battlefield", 0.38)
amb("one step", "real win", "amb_battlefield", 0.32)
amb("card a", "card a", "amb_cosmic", 0.42)
amb("card b", "loop", "amb_palace", 0.45)
# hook: the other man honoured, gold flashes on his fist; Arjuna small at the side
c("court", 0.0, "swish_soft", 0.3, pan_from=-0.3, pan_to=0.2); c("court", 0.2, "chime_cloud", 0.4, 0.3); c("court", 0.25, "glint", 0.5, 0.35)
c("court", 0.4, "cloth_rustle", 0.3, -0.3); c("court", 1.4, "bell_soft", 0.26, 0.3)
c("small", 0.3, "breath_sigh", 0.45); c("small", 1.0, "heartbeat", 0.38)
c("krishna called", 0.0, "whoosh_deep", 0.4, pan_from=-0.4, pan_to=0.2); c("krishna called", 0.3, "bloom_pad", 0.4); c("krishna called", 0.8, "shimmer", 0.38, 0.2)
c("dangerous", 0.0, "drum_low", 0.45); c("dangerous", 0.1, "wind_gust", 0.32, 0.3); c("dangerous", 0.6, "glint", 0.36, 0.4)
for k, dt in enumerate((0.1, 0.5, 0.9)): c("dangerous", dt, "footstep_dirt", 0.35, -0.4 + 0.1 * k, seed=k + 3)
# his car, his house, the praise
c("his car", 0.1, "swish_soft", 0.3); c("his car", 0.4, "glint", 0.45, 0.2); c("his car", 1.3, "glint", 0.4, 0.2)
c("praise", 0.1, "cloth_rustle", 0.32, -0.2); c("praise", 0.4, "chime_cloud", 0.36); c("praise", 0.6, "glint", 0.36, 0.3)
c("own path", 0.0, "swish_long", 0.3, pan_from=0.3, pan_to=-0.3)
for k, dt in enumerate((0.1, 0.55, 1.0, 1.45)): c("own path", dt, "footstep_dirt", 0.36, -0.2 + 0.1 * k, seed=k + 7)
c("dull", 0.3, "breath_sigh", 0.42); c("dull", 0.9, "heartbeat", 0.32)
# reach and fumble
c("grab", 0.2, "cloth_rustle", 0.38); c("grab", 0.25, "glint", 0.4, 0.3)
c("reach", 0.3, "shimmer", 0.36, 0.1); c("reach", 0.9, "hand_clench", 0.4); c("reach", 1.0, "swish_soft", 0.3, pan_from=0.1, pan_to=0.4); c("reach", 1.5, "tick", 0.3, 0.3)
c("empty", 0.1, "cloth_rustle", 0.3); c("empty", 0.9, "breath_sigh", 0.4)
c("empty face", 0.1, "heartbeat", 0.45); c("empty face", 0.75, "heartbeat", 0.4)
# Krishna
c("told", 0.0, "swish_long", 0.34, pan_from=-0.3, pan_to=0.3); c("told", 0.3, "chime_cloud", 0.34); c("told", 1.4, "shimmer", 0.34, 0.2)
c("own dharma", 0.1, "bell_soft", 0.32); c("own dharma", 0.8, "bloom_pad", 0.4); c("own dharma", 0.75, "glint", 0.4, 0.2)
c("flaws", 0.0, "swish_soft", 0.28); c("flaws", 0.9, "glint", 0.4, 0.1)
c("better", 0.0, "boom_sub", 0.32); c("better", 0.3, "shimmer", 0.34, 0.2)
c("done well", 0.1, "swish_soft", 0.3); c("done well", 0.3, "glint", 0.45, 0.2); c("done well", 0.4, "chime_cloud", 0.3)
c("anothers", 0.0, "drum_low", 0.5); c("anothers", 0.15, "whoosh_deep", 0.4, pan_from=0.5, pan_to=0.0); c("anothers", 0.2, "wind_gust", 0.36, 0.3)
for k, dt in enumerate((0.1, 0.5, 0.9)): c("anothers", dt, "footstep_dirt", 0.4, 0.4 - 0.1 * k, seed=k + 11)
c("anothers", 0.6, "heartbeat", 0.45); c("anothers", 1.3, "heartbeat", 0.42)
c("danger", 0.2, "bell_soft", 0.3); c("danger", 0.4, "glint", 0.36, 0.1)
# his road / your road
for k, dt in enumerate((0.1, 0.5, 0.9, 1.3, 1.7)): c("his road", dt, "footstep_stone", 0.34, 0.2 + 0.08 * k, seed=k + 15)
c("his road", 0.7, "cloth_rustle", 0.28, -0.3)
c("your road", 0.0, "swish_long", 0.34, pan_from=0.4, pan_to=-0.1); c("your road", 0.6, "shimmer", 0.42, 0.2); c("your road", 1.2, "bloom_pad", 0.45); c("your road", 1.25, "glint", 0.45)
c("yours", 0.3, "bell_soft", 0.32); c("yours", 0.35, "glint", 0.36)
# copying / one step / win
c("copying", 0.0, "drum_low", 0.4); c("copying", 0.3, "hand_clench", 0.4); c("copying", 0.5, "heartbeat", 0.48); c("copying", 1.2, "heartbeat", 0.44)
c("one step", 0.0, "swish_soft", 0.3, pan_from=-0.4, pan_to=0.4)
for k, dt in enumerate((0.1, 0.5, 0.9, 1.3, 1.7)): c("one step", dt, "footstep_dirt", 0.38, -0.3 + 0.12 * k, seed=k + 21)
c("real win", 0.3, "bloom_pad", 0.45); c("real win", 0.4, "glint", 0.45); c("real win", 0.5, "chime_cloud", 0.34)
# card + loop
c("card a", 0.0, "boom_sub", 0.32); c("card a", 0.1, "bloom_pad", 0.45); c("card a", 0.5, "bell_soft", 0.38)
c("card b", 0.1, "swish_soft", 0.3); c("card b", 0.5, "glint", 0.36, 0.3); c("card b", 0.8, "chime_cloud", 0.3)
c("loop", 0.0, "swish_soft", 0.28)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
