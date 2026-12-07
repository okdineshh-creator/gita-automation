#!/usr/bin/env python3
"""Sound design cue sheet for s025 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Soft, 22:00 slot. Every cue is tied to a shot start."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s025"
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
amb("hands shake", "son face", "amb_night", 0.42)
amb("krishna said", "krishna said", "amb_cosmic", 0.42)
amb("childhood", "childhood", "amb_forest", 0.44)
amb("youth", "youth", "amb_battlefield", 0.22)
amb("old age", "old age", "amb_night", 0.42)
amb("one journey", "one journey", "amb_battlefield", 0.22)
amb("shoulders", "shoulders", "amb_forest", 0.44)
amb("needs support", "steps in", "amb_night", 0.42)
amb("told arjuna", "dweller", "amb_battlefield", 0.22)
amb("child", "young", "amb_forest", 0.44)
amb("old", "old", "amb_night", 0.42)
amb("another body", "another body", "amb_cosmic", 0.42)
amb("steady", "steady", "amb_battlefield", 0.22)
amb("not shaken", "not shaken", "amb_night", 0.42)
amb("sad ok", "sad ok", "amb_forest", 0.44)
amb("he says", "he says", "amb_battlefield", 0.22)
amb("same inside", "same inside", "amb_forest", 0.44)
amb("hands again", "hands again", "amb_night", 0.42)
amb("taught walk", "taught walk", "amb_forest", 0.44)
amb("call tonight", "call tonight", "amb_night", 0.42)
amb("card", "card", "amb_cosmic", 0.42)
amb("loop", "loop", "amb_night", 0.42)
# hook: the old man sits, hands shake, a hand half-rises
c("hands shake", 0.0, "bed_creak", 0.46, 0.2); c("hands shake", 0.05, "cloth_rustle", 0.36, 0.2); c("hands shake", 0.2, "glint", 0.36)
c("hands shake", 0.5, "cloth_rustle", 0.3, -0.3); c("hands shake", 0.9, "breath_sigh", 0.28, 0.2)
c("papa hands", 0.1, "heartbeat", 0.36); c("papa hands", 0.6, "cloth_rustle", 0.22)
c("son face", 0.2, "breath_sigh", 0.3)
c("krishna said", 0.0, "swish_soft", 0.3); c("krishna said", 0.2, "bloom_pad", 0.38); c("krishna said", 0.4, "shimmer", 0.32, 0.2)
c("childhood", 0.0, "bell_soft", 0.3, -0.2); c("childhood", 0.1, "glint", 0.3)
c("youth", 0.0, "swish_soft", 0.24); c("youth", 0.1, "footstep_dirt", 0.24, 0.1, seed=2)
c("old age", 0.0, "bed_creak", 0.3); c("old age", 0.3, "breath_sigh", 0.26)
c("one journey", 0.0, "swish_long", 0.26, pan_from=-0.3, pan_to=0.3); c("one journey", 0.3, "chime_cloud", 0.32)
for k, dt in enumerate((0.2, 0.7, 1.2)): c("one journey", dt, "footstep_dirt", 0.2, -0.2 + 0.2 * k, seed=k + 4)
# shoulders that carried you
c("shoulders", 0.2, "cloth_rustle", 0.28); c("shoulders", 0.4, "bell_soft", 0.28)
c("needs support", 0.2, "bed_creak", 0.32); c("needs support", 0.7, "breath_sigh", 0.3)
c("steps in", 0.1, "footstep_stone", 0.26, -0.2, seed=6); c("steps in", 0.6, "footstep_stone", 0.24, 0.0, seed=7); c("steps in", 1.2, "cloth_rustle", 0.26)
c("told arjuna", 0.0, "swish_long", 0.28, pan_from=-0.3, pan_to=0.3); c("told arjuna", 0.5, "bell_soft", 0.3)
# Krishna 2.13
c("just as", 0.2, "chime_cloud", 0.3); c("just as", 0.6, "shimmer", 0.34, -0.1)
c("dweller", 0.2, "heartbeat", 0.34); c("dweller", 0.4, "glint", 0.36)
c("child", 0.0, "glint", 0.3, -0.2)
c("young", 0.0, "swish_soft", 0.22); c("young", 0.1, "glint", 0.3, 0.1)
c("old", 0.0, "glint", 0.3, 0.2); c("old", 0.3, "breath_sigh", 0.24)
c("another body", 0.0, "boom_sub", 0.26); c("another body", 0.2, "bloom_pad", 0.42); c("another body", 0.6, "shimmer", 0.36)
c("steady", 0.1, "bell_soft", 0.32); c("steady", 0.3, "shimmer", 0.28)
c("not shaken", 0.1, "chime_cloud", 0.3)
# sadness allowed, same inside
c("sad ok", 0.4, "breath_sigh", 0.3)
c("he says", 0.1, "wind_gust", 0.2, -0.2); c("he says", 0.3, "cloth_rustle", 0.24)
c("same inside", 0.1, "bloom_pad", 0.4); c("same inside", 0.3, "shimmer", 0.34); c("same inside", 0.5, "glint", 0.3, -0.3); c("same inside", 0.7, "glint", 0.3, 0.3)
c("hands again", 0.1, "cloth_rustle", 0.3); c("hands again", 0.5, "heartbeat", 0.3)
for k, dt in enumerate((0.1, 0.6, 1.1, 1.6)): c("taught walk", dt, "footstep_dirt", 0.22, -0.3 + 0.2 * k, seed=k + 9)
c("taught walk", 0.4, "bell_soft", 0.26)
c("call tonight", 0.9, "phone_buzz", 0.3, 0.2); c("call tonight", 1.0, "glint", 0.3)
# card + loop
c("card", 0.0, "boom_sub", 0.26); c("card", 0.1, "bloom_pad", 0.4); c("card", 0.6, "bell_soft", 0.34); c("card", 2.0, "shimmer", 0.24, 0.2)
c("loop", 0.0, "swish_soft", 0.26); c("loop", 0.1, "bed_creak", 0.36, 0.2)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
