#!/usr/bin/env python3
"""Sound design cue sheet for s012 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Every cue is tied to a shot start."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s012"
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
amb("held back", "held back", "amb_battlefield", 0.3)
amb("not boss", "not boss", "amb_night", 0.45)
amb("not luck", "not luck", "amb_battlefield", 0.4)
amb("krishna named", "krishna named", "amb_cosmic", 0.42)
amb("name is yours", "name is yours", "amb_battlefield", 0.3)
amb("alarm", "put off", "amb_night", 0.5)
amb("chariot wide", "lift himself", "amb_battlefield", 0.36)
amb("own self", "own self", "amb_battlefield", 0.28)
amb("not fall", "friend", "amb_palace", 0.42)
amb("your friend", "your enemy", "amb_battlefield", 0.3)
amb("conquered", "conquered", "amb_cosmic", 0.42)
amb("side by side", "side by side", "amb_battlefield", 0.36)
amb("has not", "has not", "amb_palace", 0.42)
amb("like an enemy", "hand holds", "amb_battlefield", 0.3)
amb("lifts him", "lifts him", "amb_battlefield", 0.36)
amb("one thing", "one thing", "amb_palace", 0.45)
amb("putting off", "putting off", "amb_battlefield", 0.3)
amb("card a", "card a", "amb_battlefield", 0.32)
amb("card b", "loop", "amb_battlefield", 0.3)
# hook: the twin of light holds him back
c("held back", 0.0, "footstep_dirt", 0.4, -0.1, seed=2); c("held back", 0.3, "footstep_dirt", 0.38, 0.1, seed=4)
c("held back", 0.45, "cloth_rustle", 0.42, -0.2); c("held back", 0.5, "shimmer", 0.38, -0.2); c("held back", 1.4, "hand_clench", 0.3)
c("not boss", 0.0, "swish_soft", 0.3, pan_from=-0.3, pan_to=0.3); c("not boss", 0.8, "glint", 0.3, 0.2)
c("not luck", 0.0, "wind_gust", 0.3, 0.3, dur=1.2); c("not luck", 0.3, "drum_low", 0.3)
c("krishna named", 0.0, "whoosh_deep", 0.36, pan_from=-0.4, pan_to=0.2); c("krishna named", 0.3, "bloom_pad", 0.4); c("krishna named", 0.8, "bell_soft", 0.34)
c("name is yours", 0.0, "swish_long", 0.38, pan_from=0.4, pan_to=-0.2); c("name is yours", 0.3, "heartbeat", 0.45); c("name is yours", 0.4, "shimmer", 0.4, -0.2)
c("name is yours", 1.0, "heartbeat", 0.4)
# the viewer's day (modern illustration)
c("alarm", 0.0, "phone_buzz", 0.55, 0.3); c("alarm", 0.05, "phone_ping", 0.5, 0.3); c("alarm", 0.5, "phone_ping", 0.45, 0.3)
c("alarm", 1.0, "cloth_rustle", 0.4, -0.1); c("alarm", 1.0, "phone_ping", 0.42, 0.3)
c("switched off", 0.4, "tick", 0.5, 0.2); c("switched off", 0.6, "breath_sigh", 0.42)
c("work there", 0.0, "bell_soft", 0.22, 0.4)
for k, dt in enumerate((0.55, 0.9, 1.25)): c("work there", dt, "footstep_stone", 0.36, -0.1 * k, seed=k + 5)
c("put off", 0.1, "breath_sigh", 0.45); c("put off", 0.3, "heartbeat", 0.35)
# Krishna told Arjuna
c("chariot wide", 0.0, "drum_low", 0.42); c("chariot wide", 0.05, "swish_soft", 0.3, pan_from=0.4, pan_to=-0.3); c("chariot wide", 0.7, "wind_gust", 0.24, -0.3)
c("inside", 0.0, "heartbeat", 0.55); c("inside", 0.8, "heartbeat", 0.5)
c("lift himself", 0.2, "swish_soft", 0.3); c("lift himself", 0.6, "glint", 0.4, 0.2)
c("own self", 0.0, "riser", 0.24, dur=1.2); c("own self", 0.4, "shimmer", 0.36, -0.2)
c("not fall", 0.1, "cloth_rustle", 0.3); c("not fall", 0.7, "chime_cloud", 0.32)
c("friend", 0.2, "bell_soft", 0.28); c("friend", 0.6, "glint", 0.36, 0.2)
c("your friend", 0.2, "cloth_rustle", 0.3); c("your friend", 0.3, "bloom_pad", 0.38); c("your friend", 0.5, "shimmer", 0.34)
c("your enemy", 0.0, "whoosh_deep", 0.42, pan_from=0.0, pan_to=0.5); c("your enemy", 0.2, "boom_sub", 0.3); c("your enemy", 0.9, "hand_clench", 0.4)
c("conquered", 0.0, "boom_sub", 0.3); c("conquered", 0.2, "bloom_pad", 0.42); c("conquered", 0.4, "shimmer", 0.34, 0.2)
for k, dt in enumerate((0.1, 0.48, 0.86)): c("side by side", dt, "footstep_dirt", 0.4, -0.2 + 0.1 * k, seed=k + 9)
c("side by side", 1.2, "chime_cloud", 0.32)
c("has not", 0.2, "cloth_rustle", 0.28); c("has not", 0.6, "bell_soft", 0.22)
c("like an enemy", 0.0, "footstep_dirt", 0.38, seed=13); c("like an enemy", 0.45, "hand_clench", 0.42); c("like an enemy", 0.5, "heartbeat", 0.4)
c("hand holds", 0.1, "swish_soft", 0.28); c("hand holds", 0.6, "glint", 0.42, -0.1)
c("lifts him", 0.3, "cloth_rustle", 0.45); c("lifts him", 0.4, "sit_thump", 0.3); c("lifts him", 0.5, "shimmer", 0.42); c("lifts him", 0.6, "bloom_pad", 0.42)
for k, dt in enumerate((0.1, 0.5, 0.9, 1.3)): c("one thing", dt, "footstep_stone", 0.38, -0.3 + 0.15 * k, seed=k + 17)
c("one thing", 0.6, "bell_soft", 0.26, 0.3)
c("putting off", 0.1, "swish_soft", 0.28); c("putting off", 0.4, "glint", 0.4)
# card + loop
c("card a", 0.0, "boom_sub", 0.3); c("card a", 0.1, "bloom_pad", 0.45); c("card a", 0.5, "bell_soft", 0.36)
c("card b", 0.1, "swish_soft", 0.3); c("card b", 0.5, "shimmer", 0.32, -0.2)
c("loop", 0.0, "swish_soft", 0.28)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
