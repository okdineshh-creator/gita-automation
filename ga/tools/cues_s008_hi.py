#!/usr/bin/env python3
"""Sound design cue sheet for s008 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice)."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s008"
ga_env.setup(EP, 60, 1.0)
import render3
film, _ = render3.load_film(EP)
T = {s.name: s.t0 for s in film.shots}; D = film.duration; ends = {s.name: s.t1 for s in film.shots}
cues = []
def c(shot, dt, sound, gain=0.5, pan=0.0, **k): cues.append(dict(t=round(T[shot] + dt, 3), sound=sound, gain=gain, pan=pan, **k))
def amb(first, last, sound, gain, **k):
    t0 = T[first]; t1 = ends[last]
    cues.append(dict(t=round(max(0, t0 - 0.12), 3), sound=sound, gain=gain, dur=round(t1 - t0 + 0.3, 3), fade=0.25, **k))
cues.append(dict(t=0.0, sound="bed", gain=0.30, dur=round(D, 3), fade_in=0.4, fade_out=0.5))
amb("hand shakes", "nervous face", "amb_battlefield", 0.4)
amb("great archer", "great archer", "amb_battlefield", 0.3)
amb("bow slips", "bow slips", "amb_battlefield", 0.4)
amb("own family", "own family", "amb_battlefield", 0.45)
amb("elders", "elders", "amb_palace", 0.3)
amb("to krishna", "arjuna speaks", "amb_battlefield", 0.36)
amb("limbs", "dry mouth", "amb_battlefield", 0.3)
amb("trembling", "fallen bow", "amb_battlefield", 0.4)
amb("cannot stand", "mind spins", "amb_battlefield", 0.3)
amb("shaking hands", "shaking hands", "amb_night", 0.4)
amb("greatest archer", "partha", "amb_battlefield", 0.34)
amb("do not yield", "not you", "amb_battlefield", 0.26)
amb("shake off", "shake off", "amb_cosmic", 0.42)
amb("stand up", "parantapa", "amb_battlefield", 0.36)
amb("breathe", "breathe", "amb_night", 0.42)
amb("walk in", "walk in", "amb_battlefield", 0.34)
amb("card a", "card a", "amb_cosmic", 0.42)
amb("card b", "loop", "amb_battlefield", 0.3)
# hook: shaking hand, the bow slips
c("hand shakes", 0.0, "heartbeat", 0.5); c("hand shakes", 0.35, "glint", 0.4, 0.2); c("hand shakes", 0.7, "heartbeat", 0.45); c("hand shakes", 0.9, "bow_creak", 0.3, 0.2)
c("nervous face", 0.1, "breath_sigh", 0.35); c("nervous face", 0.9, "heartbeat", 0.4)
c("great archer", 0.0, "swish_soft", 0.3, pan_from=-0.4, pan_to=0.3)
for k, dt in enumerate((0.1, 0.5, 0.9, 1.3)): c("great archer", dt, "footstep_dirt", 0.38, -0.2 + 0.12 * k, seed=k + 3)
c("great archer", 1.4, "glint", 0.4, 0.2)
c("bow slips", 0.15, "cloth_rustle", 0.35); c("bow slips", 0.4, "whoosh_deep", 0.3); c("bow slips", 0.75, "arrow_thunk", 0.45, 0.2); c("bow slips", 0.8, "boom_sub", 0.3)
# his own people
c("own family", 0.0, "drum_low", 0.42); c("own family", 0.4, "wind_gust", 0.3, -0.3, dur=1.6)
c("elders", 0.2, "bell_soft", 0.24); c("elders", 0.5, "cloth_rustle", 0.25)
c("to krishna", 0.0, "swish_soft", 0.3, pan_from=-0.3, pan_to=0.4); c("to krishna", 0.4, "cloth_rustle", 0.3, -0.1)
# Arjuna's symptoms
c("arjuna speaks", 0.1, "heartbeat", 0.4)
c("limbs", 0.3, "cloth_rustle", 0.35); c("limbs", 0.6, "heartbeat", 0.45); c("limbs", 1.4, "heartbeat", 0.42)
c("dry mouth", 0.2, "breath_sigh", 0.3); c("dry mouth", 0.4, "glint", 0.25, 0.2)
c("trembling", 0.0, "whoosh_deep", 0.3); c("trembling", 0.2, "heartbeat", 0.55); c("trembling", 0.6, "bow_creak", 0.35, 0.2); c("trembling", 0.8, "heartbeat", 0.55)
c("gandiva", 0.0, "riser", 0.25, dur=0.8); c("gandiva", 0.75, "whoosh_deep", 0.3); c("gandiva", 1.25, "arrow_thunk", 0.5, 0.2); c("gandiva", 1.3, "boom_sub", 0.35)
c("fallen bow", 0.2, "glint", 0.3, 0.1); c("fallen bow", 0.6, "wind_gust", 0.22)
c("cannot stand", 0.2, "cloth_rustle", 0.4); c("cannot stand", 0.9, "sit_thump", 0.4); c("cannot stand", 1.0, "drum_low", 0.3)
c("mind spins", 0.0, "swish_long", 0.28, pan_from=0.5, pan_to=-0.5); c("mind spins", 0.3, "heartbeat", 0.45); c("mind spins", 0.9, "heartbeat", 0.4)
# narrator
c("shaking hands", 0.1, "tick", 0.3); c("shaking hands", 0.6, "heartbeat", 0.35); c("shaking hands", 1.6, "tick", 0.28); c("shaking hands", 2.2, "heartbeat", 0.3)
c("greatest archer", 0.0, "swish_soft", 0.3); c("greatest archer", 0.4, "wind_gust", 0.24, -0.3, dur=1.6); c("greatest archer", 1.4, "cloth_rustle", 0.25)
# Krishna
c("partha", 0.1, "bell_soft", 0.3); c("partha", 0.4, "glint", 0.35, 0.2)
c("do not yield", 0.1, "swish_soft", 0.3); c("do not yield", 0.6, "shimmer", 0.34, 0.2)
c("not you", 0.4, "cloth_rustle", 0.3); c("not you", 1.2, "glint", 0.3)
c("shake off", 0.0, "boom_sub", 0.32); c("shake off", 0.2, "bloom_pad", 0.42); c("shake off", 0.5, "shimmer", 0.36)
c("stand up", 0.1, "cloth_rustle", 0.45); c("stand up", 0.3, "riser", 0.3, dur=0.6); c("stand up", 0.85, "glint", 0.5, 0.2); c("stand up", 0.9, "bloom_pad", 0.42)
c("parantapa", 0.0, "whoosh_deep", 0.35, pan_from=-0.3, pan_to=0.3); c("parantapa", 0.25, "drum_low", 0.4); c("parantapa", 0.3, "glint", 0.45, 0.2)
# breathe, walk in
c("breathe", 0.2, "heartbeat", 0.3); c("breathe", 2.9, "breath_sigh", 0.45); c("breathe", 4.1, "chime_cloud", 0.3)
c("walk in", 0.0, "swish_soft", 0.3, pan_from=-0.4, pan_to=0.4)
for k, dt in enumerate((0.35, 0.75, 1.15, 1.55, 1.95)): c("walk in", dt, "footstep_dirt", 0.4, -0.2 + 0.1 * k, seed=k + 9)
c("walk in", 1.8, "glint", 0.4, 0.2)
# card + loop
c("card a", 0.0, "boom_sub", 0.3); c("card a", 0.1, "bloom_pad", 0.45); c("card a", 0.5, "bell_soft", 0.36)
c("card b", 0.1, "swish_soft", 0.3); c("card b", 0.3, "heartbeat", 0.3); c("card b", 2.6, "chime_cloud", 0.3)
c("loop", 0.0, "swish_soft", 0.28); c("loop", 0.3, "heartbeat", 0.4)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
