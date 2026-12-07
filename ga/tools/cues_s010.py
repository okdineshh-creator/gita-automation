#!/usr/bin/env python3
"""Sound design cue sheet for s010 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice)."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s010"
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
amb("swear", "pulled again", "amb_night", 0.5)
amb("asked krishna", "krishna face", "amb_palace", 0.42)
amb("eleven", "five minutes", "amb_night", 0.5)
amb("morning regret", "morning regret", "amb_forest", 0.48)
amb("battlefield", "arjuna asks", "amb_battlefield", 0.38)
amb("wrong anyway", "wrong anyway", "amb_night", 0.48)
amb("as if forced", "as if forced", "amb_battlefield", 0.32)
amb("it is desire", "it is desire", "amb_cosmic", 0.42)
amb("anger", "anger", "amb_forest", 0.45)
amb("rajas", "rajas", "amb_palace", 0.42)
amb("never full", "never full", "amb_night", 0.5)
amb("great sinner", "great sinner", "amb_palace", 0.42)
amb("know the enemy", "that pull", "amb_forest", 0.46)
amb("not you", "not you", "amb_palace", 0.4)
amb("desire pulls", "desire pulls", "amb_forest", 0.46)
amb("next time", "this is desire", "amb_night", 0.5)
amb("card a", "card a", "amb_cosmic", 0.42)
amb("card b", "loop", "amb_night", 0.48)
# hook: reach, snap back on "not today", pulled out again
c("swear", 0.0, "swish_soft", 0.3, pan_from=-0.3, pan_to=0.2); c("swear", 0.3, "phone_ping", 0.45, 0.35)
c("swear", 1.25, "cloth_rustle", 0.45); c("swear", 1.3, "hand_clench", 0.45)
c("pulled again", 0.0, "riser", 0.26, dur=0.5); c("pulled again", 0.25, "swish_long", 0.42, pan_from=-0.2, pan_to=0.5); c("pulled again", 0.3, "phone_buzz", 0.5, 0.35)
c("pulled again", 0.9, "heartbeat", 0.4)
c("asked krishna", 0.0, "whoosh_deep", 0.36, pan_from=-0.4, pan_to=0.2); c("asked krishna", 0.2, "cloth_rustle", 0.3, -0.2); c("asked krishna", 0.8, "chime_cloud", 0.3, 0.3)
c("krishna face", 0.3, "bell_soft", 0.3); c("krishna face", 0.35, "glint", 0.36, 0.2)
# 11 pm, five minutes, regret
c("eleven", 0.0, "tick", 0.4); c("eleven", 0.5, "tick", 0.36); c("eleven", 0.4, "phone_ping", 0.42, 0.3); c("eleven", 1.0, "tick", 0.34); c("eleven", 1.4, "phone_buzz", 0.42, 0.3)
c("five minutes", 0.2, "cloth_rustle", 0.35); c("five minutes", 0.75, "phone_ping", 0.4, 0.1); c("five minutes", 1.6, "phone_ping", 0.3, 0.1)
c("morning regret", 0.05, "breath_sigh", 0.5); c("morning regret", 0.25, "cloth_rustle", 0.3)
# battlefield, Arjuna asks
c("battlefield", 0.0, "drum_low", 0.42); c("battlefield", 0.05, "swish_soft", 0.3, pan_from=0.4, pan_to=-0.3); c("battlefield", 0.7, "wind_gust", 0.24, -0.3)
for k, dt in enumerate((0.1, 0.45, 0.8, 1.15)): c("walks to him", dt, "footstep_dirt", 0.4, -0.3 + 0.12 * k, seed=k + 3)
c("arjuna asks", 0.3, "cloth_rustle", 0.3, -0.1)
c("wrong anyway", 0.0, "swish_soft", 0.3); c("wrong anyway", 0.4, "hand_clench", 0.35); c("wrong anyway", 1.1, "swish_long", 0.42, pan_from=-0.2, pan_to=0.5); c("wrong anyway", 1.15, "phone_buzz", 0.45, 0.35)
c("as if forced", 0.2, "heartbeat", 0.55); c("as if forced", 0.95, "heartbeat", 0.5); c("as if forced", 1.7, "heartbeat", 0.45)
# Krishna names it
c("it is desire", 0.0, "boom_sub", 0.32); c("it is desire", 0.2, "bloom_pad", 0.42); c("it is desire", 0.7, "shimmer", 0.36, 0.2)
c("anger", 0.0, "whoosh_deep", 0.35); c("anger", 0.15, "hand_clench", 0.5); c("anger", 0.3, "drum_low", 0.36)
c("rajas", 0.2, "bell_soft", 0.3); c("rajas", 0.4, "glint", 0.36, 0.2)
c("never full", 0.0, "swish_soft", 0.3); c("never full", 0.5, "phone_ping", 0.4, 0.3); c("never full", 0.6, "phone_ping", 0.34, 0.6)
c("never full", 1.1, "phone_ping", 0.32, -0.5); c("never full", 1.3, "phone_buzz", 0.4, 0.3)
c("great sinner", 0.0, "swish_soft", 0.32); c("great sinner", 0.6, "drum_low", 0.36); c("great sinner", 0.7, "glint", 0.42, 0.2)
c("know the enemy", 0.1, "cloth_rustle", 0.3, 0.3); c("know the enemy", 0.6, "shimmer", 0.38, -0.2)
# not you
c("that pull", 0.2, "cloth_rustle", 0.3); c("that pull", 0.6, "glint", 0.36, 0.3)
c("not you", 0.2, "bell_soft", 0.3)
c("desire pulls", 0.0, "swish_long", 0.36, pan_from=-0.3, pan_to=0.3)
for k, dt in enumerate((0.35, 0.72, 1.09, 1.46)): c("desire pulls", dt, "footstep_dirt", 0.38, -0.2 + 0.1 * k, seed=k + 9)
c("desire pulls", 1.8, "breath_sigh", 0.35)
# next time: stop, hold it
c("next time", 0.3, "swish_soft", 0.35, pan_from=-0.2, pan_to=0.4); c("next time", 0.35, "phone_buzz", 0.42, 0.35)
c("holds it", 0.2, "cloth_rustle", 0.35); c("holds it", 0.75, "hand_clench", 0.5); c("holds it", 0.8, "shimmer", 0.4, 0.2); c("holds it", 1.3, "bloom_pad", 0.38)
c("this is desire", 0.2, "breath_sigh", 0.3); c("this is desire", 0.5, "bell_soft", 0.3)
# card + loop
c("card a", 0.0, "boom_sub", 0.32); c("card a", 0.1, "bloom_pad", 0.45); c("card a", 0.5, "bell_soft", 0.38)
c("card b", 0.1, "swish_soft", 0.3); c("card b", 0.6, "chime_cloud", 0.3)
c("loop", 0.0, "swish_soft", 0.28); c("loop", 0.3, "phone_ping", 0.3, 0.35)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
