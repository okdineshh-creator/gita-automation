#!/usr/bin/env python3
"""Sound design cue sheet for s009 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Every cue is tied to a shot start."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s009"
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
amb("waiting", "three years", "amb_forest", 0.48)
amb("krishna said", "every fire", "amb_palace", 0.42)
amb("right time", "everything ready", "amb_night", 0.45)
amb("then start", "then start", "amb_forest", 0.45)
amb("never comes", "never comes", "amb_night", 0.45)
amb("told arjuna", "yours by nature", "amb_battlefield", 0.34)
amb("even with flaws", "even with flaws", "amb_cosmic", 0.42)
amb("do not abandon", "do not abandon", "amb_battlefield", 0.3)
amb("every beginning", "every beginning", "amb_palace", 0.42)
amb("lights it", "lights it", "amb_forest", 0.48)
amb("as fire", "as fire", "amb_cosmic", 0.42)
amb("smoke means", "smoke means", "amb_forest", 0.48)
amb("mistakes", "mistakes", "amb_night", 0.45)
amb("rough", "rough", "amb_forest", 0.48)
amb("afraid", "afraid", "amb_battlefield", 0.36)
amb("never light", "never light", "amb_palace", 0.36)
amb("light today", "light today", "amb_forest", 0.48)
amb("own path", "own path", "amb_night", 0.45)
amb("smoke clears", "smoke clears", "amb_forest", 0.5)
amb("fire shows", "fire shows", "amb_palace", 0.4)
amb("card a", "card a", "amb_forest", 0.48)
amb("card b", "card b", "amb_palace", 0.4)
amb("loop", "loop", "amb_forest", 0.48)
# hook: hand hovers over the cold altar
c("waiting", 0.0, "swish_soft", 0.3, pan_from=-0.3, pan_to=0.2); c("waiting", 0.5, "cloth_rustle", 0.35, 0.1); c("waiting", 1.0, "tick", 0.3, 0.2)
c("three years", 0.0, "tick", 0.32); c("three years", 0.5, "tick", 0.3); c("three years", 1.0, "tick", 0.28); c("three years", 0.3, "breath_sigh", 0.4)
c("krishna said", 0.0, "whoosh_deep", 0.38, pan_from=-0.4, pan_to=0.2); c("krishna said", 0.3, "bloom_pad", 0.4); c("krishna said", 0.7, "shimmer", 0.36, 0.2)
c("every fire", 0.1, "wind_gust", 0.2, 0.2, dur=1.4); c("every fire", 0.8, "glint", 0.4, 0.2)
# the waiting
c("right time", 0.0, "swish_long", 0.32, pan_from=0.3, pan_to=-0.3); c("right time", 0.6, "chime_cloud", 0.26)
c("everything ready", 0.2, "tick", 0.3); c("everything ready", 0.8, "tick", 0.28)
c("then start", 0.3, "cloth_rustle", 0.38); c("then start", 0.7, "breath_sigh", 0.42)
c("never comes", 0.0, "drum_low", 0.3); c("never comes", 0.8, "wind_gust", 0.26, -0.3, dur=1.6)
c("told arjuna", 0.0, "drum_low", 0.42); c("told arjuna", 0.05, "swish_soft", 0.3, pan_from=0.4, pan_to=-0.3); c("told arjuna", 0.7, "wind_gust", 0.24, -0.3)
# Krishna
c("kuntiputra", 0.2, "bell_soft", 0.3); c("kuntiputra", 1.0, "shimmer", 0.34, 0.2)
c("yours by nature", 0.2, "heartbeat", 0.36); c("yours by nature", 0.6, "glint", 0.36)
c("even with flaws", 0.0, "boom_sub", 0.3); c("even with flaws", 0.5, "wind_gust", 0.2, dur=1.2)
c("do not abandon", 0.2, "glint", 0.4, 0.2)
c("every beginning", 0.0, "swish_long", 0.34, pan_from=-0.3, pan_to=0.3); c("every beginning", 0.9, "shimmer", 0.34)
c("lights it", 0.15, "cloth_rustle", 0.35); c("lights it", 0.45, "bow_creak", 0.0); c("lights it", 0.5, "wind_gust", 0.34, 0.2, dur=1.6)
c("as fire", 0.0, "riser", 0.3, dur=0.9); c("as fire", 0.85, "boom_sub", 0.38); c("as fire", 0.9, "bloom_pad", 0.45)
# smoke means
c("smoke means", 0.1, "wind_gust", 0.36, 0.3, dur=1.4); c("smoke means", 0.25, "cloth_rustle", 0.4); c("smoke means", 0.9, "cloth_rustle", 0.32)
c("mistakes", 0.2, "hand_clench", 0.38); c("mistakes", 0.6, "heartbeat", 0.4)
c("rough", 0.3, "breath_sigh", 0.36); c("rough", 0.5, "wind_gust", 0.2, 0.2, dur=1.0)
c("afraid", 0.0, "swish_soft", 0.3)
for k, dt in enumerate((0.15, 0.55, 0.95, 1.35)): c("afraid", dt, "footstep_dirt", 0.4, 0.2 - 0.12 * k, seed=k + 3)
c("afraid", 1.6, "heartbeat", 0.4)
c("never light", 0.0, "drum_low", 0.28); c("never light", 0.6, "breath_sigh", 0.32)
# light it today
c("light today", 0.0, "whoosh_deep", 0.36, pan_from=-0.4, pan_to=0.2); c("light today", 0.4, "glint", 0.42, 0.2); c("light today", 0.5, "wind_gust", 0.26, 0.2, dur=1.2)
for k, dt in enumerate((0.1, 0.5, 0.9, 1.3)): c("own path", dt, "footstep_dirt", 0.38, -0.2 + 0.12 * k, seed=k + 9)
c("own path", 0.6, "shimmer", 0.34, 0.1)
c("smoke clears", 0.0, "swish_long", 0.32); c("smoke clears", 0.7, "bloom_pad", 0.48); c("smoke clears", 0.8, "shimmer", 0.4, 0.2)
c("fire shows", 0.1, "bell_soft", 0.34); c("fire shows", 0.4, "glint", 0.4)
# card + loop
c("card a", 0.0, "boom_sub", 0.3); c("card a", 0.1, "bloom_pad", 0.42); c("card a", 0.4, "bell_soft", 0.36)
c("card b", 0.1, "swish_soft", 0.3); c("card b", 0.6, "chime_cloud", 0.3)
c("loop", 0.0, "swish_soft", 0.28)
cues = [q for q in cues if q["gain"] > 0]
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
