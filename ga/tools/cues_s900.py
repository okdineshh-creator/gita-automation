#!/usr/bin/env python3
"""Sound design cue sheet for s900 (open-loop preview) -> sfx_cues.json + sfx_master.wav. Built from cues_s008.py."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s900"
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
amb("shaking bow", "want to quit", "amb_night", 0.4)
amb("greatest archer", "dropped bow", "amb_battlefield", 0.36)
amb("not scared", "not scared", "amb_battlefield", 0.3)
amb("of losing", "of losing", "amb_night", 0.4)
amb("the enemy", "the enemy", "amb_palace", 0.3)
amb("own family", "sat down", "amb_battlefield", 0.38)
amb("refused", "refused", "amb_palace", 0.3)
amb("no comfort", "doesnt suit", "amb_battlefield", 0.3)
amb("shake off", "shake off", "amb_cosmic", 0.42)
amb("stand up", "stand up", "amb_battlefield", 0.36)
amb("card", "card", "amb_cosmic", 0.42)
amb("pick it up", "loop", "amb_battlefield", 0.3)
c("shaking bow", 0.0, "heartbeat", 0.5); c("shaking bow", 0.4, "glint", 0.4, 0.2); c("shaking bow", 0.8, "heartbeat", 0.45); c("shaking bow", 1.4, "bow_creak", 0.3, 0.2)
c("want to quit", 0.1, "breath_sigh", 0.35); c("want to quit", 0.7, "heartbeat", 0.4)
c("greatest archer", 0.0, "swish_soft", 0.3, pan_from=-0.4, pan_to=0.3)
for k, dt in enumerate((0.1, 0.5, 0.9, 1.3)): c("greatest archer", dt, "footstep_dirt", 0.38, -0.2 + 0.12 * k, seed=k + 3)
c("greatest archer", 1.2, "glint", 0.45, 0.2)
c("felt the same", 0.0, "swish_soft", 0.3, pan_from=-0.3, pan_to=0.4); c("felt the same", 0.3, "cloth_rustle", 0.3)
c("before war", 0.0, "drum_low", 0.42); c("before war", 0.4, "wind_gust", 0.3, -0.3, dur=1.6)
c("dropped bow", 0.0, "riser", 0.25, dur=0.6); c("dropped bow", 0.65, "whoosh_deep", 0.3); c("dropped bow", 1.2, "arrow_thunk", 0.5, 0.2); c("dropped bow", 1.25, "boom_sub", 0.35)
c("not scared", 0.1, "heartbeat", 0.4); c("not scared", 0.8, "breath_sigh", 0.3)
c("of losing", 0.1, "cloth_rustle", 0.3); c("of losing", 0.5, "heartbeat", 0.35)
c("the enemy", 0.2, "bell_soft", 0.24); c("the enemy", 0.5, "cloth_rustle", 0.25)
c("own family", 0.0, "drum_low", 0.35); c("own family", 0.3, "breath_sigh", 0.3)
c("sat down", 0.3, "cloth_rustle", 0.4); c("sat down", 0.8, "sit_thump", 0.4); c("sat down", 0.9, "wind_gust", 0.22, dur=1.4)
c("refused", 0.2, "cloth_rustle", 0.3); c("refused", 0.3, "glint", 0.25, 0.1)
c("no comfort", 0.1, "bell_soft", 0.3); c("no comfort", 0.5, "drum_low", 0.3)
c("dont give in", 0.1, "swish_soft", 0.3); c("dont give in", 0.6, "shimmer", 0.34, 0.2)
c("doesnt suit", 0.4, "cloth_rustle", 0.3); c("doesnt suit", 1.0, "glint", 0.3)
c("shake off", 0.0, "boom_sub", 0.32); c("shake off", 0.2, "bloom_pad", 0.42); c("shake off", 0.5, "shimmer", 0.36)
c("stand up", 0.9, "cloth_rustle", 0.45); c("stand up", 1.0, "riser", 0.3, dur=0.6); c("stand up", 1.6, "glint", 0.55, 0.2); c("stand up", 1.65, "bloom_pad", 0.45); c("stand up", 1.7, "drum_low", 0.4)
c("card", 0.0, "boom_sub", 0.3); c("card", 0.1, "bloom_pad", 0.45); c("card", 0.5, "bell_soft", 0.36)
c("pick it up", 0.1, "swish_soft", 0.3); c("pick it up", 0.3, "glint", 0.45, 0.2)
c("loop", 0.0, "swish_soft", 0.28); c("loop", 0.3, "heartbeat", 0.4)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
