#!/usr/bin/env python3
"""Sound design cue sheet for s020 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Every cue is tied to a shot start. The firefly (the mind) gets glint/shimmer on each dart, wind when it is blown off."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s020"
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
amb("sit", "told krishna", "amb_night", 0.4)
amb("like the wind", "like the wind", "amb_battlefield", 0.34)
amb("counting", "the meeting", "amb_forest", 0.48)
amb("this mind", "rein it in", "amb_battlefield", 0.36)
amb("stopping wind", "stopping wind", "amb_night", 0.42)
amb("krishna smiles", "krishna smiles", "amb_battlefield", 0.28)
amb("krishna catches", "krishna catches", "amb_night", 0.38)
amb("son of kunti", "son of kunti", "amb_cosmic", 0.42)
amb("by practice", "reined in", "amb_forest", 0.46)
amb("practice means", "practice means", "amb_night", 0.42)
amb("bring it back", "bring it back", "amb_battlefield", 0.3)
amb("dispassion", "dont chase", "amb_forest", 0.46)
amb("card", "card", "amb_cosmic", 0.42)
amb("loop", "loop", "amb_night", 0.42)
# hook: sitting still, the firefly darts out, one eye opens
c("sit", 0.0, "breath_sigh", 0.32); c("sit", 0.4, "bell_soft", 0.22)
c("sit", 1.3, "shimmer", 0.42, 0.1); c("sit", 1.75, "swish_soft", 0.36, pan_from=0.0, pan_to=0.5); c("sit", 1.8, "glint", 0.42, 0.4)
c("fifty places", 0.0, "swish_soft", 0.32, pan_from=0.0, pan_to=0.6)
for k, dt in enumerate((0.35, 0.7, 1.05, 1.4)): c("fifty places", dt, "glint", 0.3, (-0.5, 0.5)[k % 2], seed=k + 2)
c("told krishna", 0.2, "cloth_rustle", 0.32, -0.2); c("told krishna", 0.8, "shimmer", 0.3, -0.1)
c("like the wind", 0.1, "cloth_rustle", 0.36); c("like the wind", 0.7, "wind_gust", 0.4, 0.3, dur=1.8); c("like the wind", 1.3, "whoosh_deep", 0.34, pan_from=0.0, pan_to=0.7)
# counting breaths
c("counting", 0.0, "breath_sigh", 0.34); c("counting", 0.6, "bell_soft", 0.26); c("counting", 2.0, "breath_sigh", 0.28)
c("third breath", 0.1, "tick", 0.3); c("third breath", 0.9, "swish_soft", 0.36, pan_from=0.0, pan_to=0.6); c("third breath", 0.95, "glint", 0.36, 0.5)
c("the meeting", 0.0, "phone_buzz", 0.34, 0.5); c("the meeting", 0.4, "glint", 0.3, 0.5); c("the meeting", 0.7, "breath_sigh", 0.42)
# Arjuna's complaint
c("this mind", 0.05, "drum_low", 0.36); c("this mind", 0.5, "swish_soft", 0.26, pan_from=-0.3, pan_to=0.3)
c("restless", 0.0, "swish_soft", 0.3, pan_from=-0.5, pan_to=0.5); c("restless", 0.9, "swish_soft", 0.28, pan_from=0.5, pan_to=-0.5); c("restless", 0.3, "heartbeat", 0.4)
c("stubborn", 0.0, "swish_long", 0.3, pan_from=0.3, pan_to=-0.3); c("stubborn", 0.7, "glint", 0.3, -0.2); c("stubborn", 1.4, "glint", 0.3, 0.3); c("stubborn", 2.1, "glint", 0.28, -0.2)
c("rein it in", 0.1, "hand_clench", 0.42); c("rein it in", 0.12, "cloth_rustle", 0.36); c("rein it in", 0.7, "hand_clench", 0.36)
c("stopping wind", 0.0, "wind_gust", 0.5, 0.2, dur=2.4); c("stopping wind", 0.5, "whoosh_deep", 0.36, pan_from=0.0, pan_to=0.8)
# Krishna answers, catches the mind
c("krishna smiles", 0.2, "bell_soft", 0.28); c("krishna smiles", 0.5, "glint", 0.36, 0.2)
c("krishna catches", 0.0, "swish_soft", 0.3, pan_from=-0.6, pan_to=0.0); c("krishna catches", 0.9, "cloth_rustle", 0.3); c("krishna catches", 1.2, "chime_cloud", 0.36); c("krishna catches", 1.4, "bloom_pad", 0.4)
c("son of kunti", 0.0, "boom_sub", 0.3); c("son of kunti", 0.2, "shimmer", 0.36)
c("by practice", 0.4, "swish_soft", 0.3, pan_from=0.0, pan_to=0.4); c("by practice", 1.1, "glint", 0.38, 0.2)
c("reined in", 0.2, "bell_soft", 0.32); c("reined in", 0.6, "bloom_pad", 0.42)
# practice and dispassion
c("practice means", 0.6, "swish_soft", 0.28, pan_from=0.0, pan_to=0.5); c("practice means", 1.6, "glint", 0.34, 0.2); c("practice means", 1.7, "bell_soft", 0.22)
c("bring it back", 0.4, "cloth_rustle", 0.3); c("bring it back", 1.3, "shimmer", 0.36); c("bring it back", 1.4, "bloom_pad", 0.32)
for k, dt in enumerate((0.1, 0.5, 0.9, 1.3)): c("dispassion", dt, "footstep_dirt", 0.32, -0.2 + 0.1 * k, seed=k + 5)
c("dispassion", 0.3, "chime_cloud", 0.26)
c("dont chase", 0.5, "breath_sigh", 0.3); c("dont chase", 0.9, "bell_soft", 0.26)
# card + loop
c("card", 0.0, "boom_sub", 0.3); c("card", 0.1, "bloom_pad", 0.42); c("card", 0.5, "bell_soft", 0.34); c("card", 4.5, "chime_cloud", 0.26)
c("loop", 0.0, "swish_soft", 0.26); c("loop", 0.4, "breath_sigh", 0.28)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
