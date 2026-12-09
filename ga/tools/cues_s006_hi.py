#!/usr/bin/env python3
"""Sound design cue sheet for s006 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Every cue is tied to a shot start."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s006"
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
amb("release", "release", "amb_forest", 0.5)
amb("promotion", "promotion", "amb_palace", 0.45)
amb("his face", "sinks", "amb_forest", 0.5)
amb("famous line", "famous line", "amb_cosmic", 0.42)
amb("nights", "nights", "amb_night", 0.5)
amb("gave everything", "gave everything", "amb_battlefield", 0.36)
amb("credit", "credit", "amb_palace", 0.45)
amb("mind says", "mind says", "amb_forest", 0.45)
amb("why work", "krishna said", "amb_battlefield", 0.36)
amb("your right", "your right", "amb_palace", 0.42)
amb("action alone", "action alone", "amb_forest", 0.45)
amb("never fruit", "never fruit", "amb_cosmic", 0.42)
amb("dont make", "dont make", "amb_palace", 0.4)
amb("reason", "reason", "amb_battlefield", 0.34)
amb("dont quit", "dont quit", "amb_palace", 0.4)
amb("sit either", "sit either", "amb_forest", 0.48)
amb("not in hands", "not in hands", "amb_palace", 0.42)
amb("your effort", "no one takes", "amb_forest", 0.46)
amb("tomorrow", "not reward", "amb_battlefield", 0.38)
amb("own work", "own work", "amb_forest", 0.46)
amb("card a", "card a", "amb_cosmic", 0.42)
amb("card b", "loop", "amb_forest", 0.48)
# hook: release, the target hops away
c("release", 0.0, "swish_soft", 0.28); c("release", 0.15, "bow_creak", 0.35, -0.3); c("release", 0.45, "bow_release", 0.5, -0.2)
c("release", 0.5, "arrow_fly", 0.45, 0.5); c("release", 0.95, "glint", 0.42, 0.5)
c("promotion", 0.0, "whoosh_deep", 0.36, pan_from=-0.5, pan_to=0.1); c("promotion", 0.55, "chime_cloud", 0.42); c("promotion", 0.6, "bloom_pad", 0.38)
c("his face", 0.1, "heartbeat", 0.45); c("his face", 0.6, "breath_sigh", 0.35)
c("sinks", 0.0, "sit_thump", 0.42); c("sinks", 0.1, "cloth_rustle", 0.35); c("sinks", 0.6, "wind_gust", 0.2, 0.3)
c("famous line", 0.0, "boom_sub", 0.3); c("famous line", 0.2, "shimmer", 0.38); c("famous line", 0.7, "bell_soft", 0.34)
# nights, effort, credit
c("nights", 0.2, "cloth_rustle", 0.3); c("nights", 0.5, "tick", 0.25); c("nights", 1.5, "tick", 0.22)
c("gave everything", 0.0, "swish_soft", 0.3, pan_from=-0.4, pan_to=0.2)
for k, dt in enumerate((0.1, 0.45)): c("gave everything", dt, "footstep_dirt", 0.4, -0.2 + 0.1 * k, seed=k + 3)
c("gave everything", 0.8, "bow_release", 0.45); c("gave everything", 0.85, "arrow_fly", 0.42, 0.6)
c("credit", 0.3, "chime_cloud", 0.36); c("credit", 0.4, "glint", 0.42, 0.3); c("credit", 1.4, "glint", 0.36, 0.3)
c("mind says", 0.3, "heartbeat", 0.45); c("mind says", 1.0, "heartbeat", 0.4)
c("why work", 0.2, "cloth_rustle", 0.35); c("why work", 1.1, "hand_clench", 0.3)
# Arjuna sat down; Krishna speaks
c("arjuna sat", 0.0, "drum_low", 0.42); c("arjuna sat", 0.05, "swish_soft", 0.3, pan_from=0.4, pan_to=-0.3); c("arjuna sat", 0.8, "wind_gust", 0.24, -0.3)
c("krishna said", 0.4, "bell_soft", 0.3); c("krishna said", 0.5, "glint", 0.38, 0.2)
c("your right", 0.0, "swish_long", 0.34); c("your right", 0.7, "shimmer", 0.4, 0.2)
c("action alone", 0.3, "glint", 0.42); c("action alone", 0.8, "bloom_pad", 0.36)
c("never fruit", 0.0, "boom_sub", 0.3); c("never fruit", 0.2, "shimmer", 0.34, 0.4); c("never fruit", 1.2, "chime_cloud", 0.3, 0.5)
c("dont make", 0.4, "bell_soft", 0.3)
c("reason", 0.0, "swish_soft", 0.3, pan_from=-0.3, pan_to=0.3); c("reason", 1.8, "glint", 0.38)
c("dont quit", 0.0, "swish_soft", 0.3); c("dont quit", 0.3, "glint", 0.4, 0.2)
c("sit either", 0.2, "cloth_rustle", 0.35); c("sit either", 0.7, "shimmer", 0.38)
# meaning
for k, dt in enumerate((0.1, 0.5, 0.9, 1.3)): c("not in hands", dt, "footstep_stone", 0.36, -0.3 + 0.12 * k, seed=k + 9)
c("your effort", 0.3, "riser", 0.26, dur=1.0); c("your effort", 0.8, "bloom_pad", 0.42); c("your effort", 0.85, "glint", 0.45)
c("no one takes", 0.4, "bell_soft", 0.32); c("no one takes", 0.5, "glint", 0.36)
for k, dt in enumerate((0.1, 0.45, 0.8, 1.15, 1.5)): c("tomorrow", dt, "footstep_dirt", 0.42, -0.4 + 0.15 * k, seed=k + 15)
c("tomorrow", 0.0, "drum_low", 0.36)
c("not reward", 0.05, "bow_creak", 0.3); c("not reward", 0.4, "bow_release", 0.5); c("not reward", 0.45, "arrow_fly", 0.45, 0.6)
c("own work", 0.1, "cloth_rustle", 0.3); c("own work", 0.7, "bloom_pad", 0.38); c("own work", 0.8, "chime_cloud", 0.3)
# card + loop
c("card a", 0.0, "boom_sub", 0.32); c("card a", 0.1, "bloom_pad", 0.45); c("card a", 0.5, "bell_soft", 0.38)
c("card b", 0.1, "swish_soft", 0.3); c("card b", 1.5, "bow_creak", 0.32, -0.3); c("card b", 1.9, "bow_release", 0.45); c("card b", 1.95, "arrow_fly", 0.4, 0.5)
c("loop", 0.0, "swish_soft", 0.28)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
