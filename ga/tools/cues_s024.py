#!/usr/bin/env python3
"""Sound design cue sheet for s024 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Every cue is tied to a shot start."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s024"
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
amb("two nights", "nectar", "amb_palace", 0.45)
amb("by morning", "by morning", "amb_night", 0.5)
amb("krishna laid", "backwards trick", "amb_forest", 0.45)
amb("friday night", "more drops", "amb_palace", 0.45)
amb("saturday", "heavy head", "amb_night", 0.5)
amb("krishna says", "krishna says", "amb_forest", 0.4)
amb("senses", "senses", "amb_cosmic", 0.42)
amb("objects", "the flip", "amb_palace", 0.42)
amb("passion", "passion", "amb_cosmic", 0.4)
amb("bitter first", "then nectar", "amb_forest", 0.45)
amb("self", "self", "amb_palace", 0.4)
amb("pure", "pure", "amb_cosmic", 0.42)
amb("morning run", "morning run", "amb_forest", 0.45)
amb("sleep on time", "sleep on time", "amb_night", 0.45)
amb("sweet later", "sweet later", "amb_forest", 0.42)
amb("next time", "next time", "amb_palace", 0.4)
amb("first or later", "first or later", "amb_forest", 0.4)
amb("card a", "card a", "amb_night", 0.42)
amb("card b", "loop", "amb_palace", 0.42)
# hook
c("two nights", 0.0, "swish_soft", 0.3, pan_from=-0.3, pan_to=0.2); c("two nights", 0.3, "shimmer", 0.42, -0.3); c("two nights", 0.9, "breath_sigh", 0.4, 0.35)
c("nectar", 0.1, "glint", 0.45, 0.2); c("nectar", 0.5, "chime_cloud", 0.32)
c("by morning", 0.0, "whoosh_deep", 0.34); c("by morning", 0.3, "heartbeat", 0.45); c("by morning", 0.9, "heartbeat", 0.4)
c("krishna laid", 0.0, "swish_long", 0.36, pan_from=-0.3, pan_to=0.3); c("krishna laid", 0.9, "glint", 0.42, 0.2)
c("backwards trick", 0.2, "riser", 0.26, dur=0.9); c("backwards trick", 1.0, "bloom_pad", 0.4); c("backwards trick", 1.05, "shimmer", 0.38)
# friday night
for k, dt in enumerate((0.1, 0.45, 0.8, 1.15)): c("friday night", dt, "footstep_stone", 0.38, -0.3 + 0.15 * k, seed=k + 3)
c("friday night", 1.3, "glint", 0.4, 0.3)
c("one more", 0.2, "cloth_rustle", 0.35); c("one more", 0.5, "glint", 0.36, -0.2)
c("more drops", 0.5, "glint", 0.34, -0.3); c("more drops", 1.1, "glint", 0.34, 0.3); c("more drops", 1.4, "shimmer", 0.3)
c("saturday", 0.0, "swish_soft", 0.3); c("saturday", 0.9, "breath_sigh", 0.45); c("saturday", 1.0, "bed_creak", 0.35)
c("heavy head", 0.1, "bed_creak", 0.42); c("heavy head", 0.2, "cloth_rustle", 0.4); c("heavy head", 0.8, "heartbeat", 0.4)
# krishna
c("krishna says", 0.0, "bell_soft", 0.32); c("krishna says", 0.3, "glint", 0.36, 0.2)
c("senses", 0.0, "boom_sub", 0.3); c("senses", 0.2, "bloom_pad", 0.42); c("senses", 0.5, "shimmer", 0.36)
c("objects", 0.0, "swish_soft", 0.3); for_k = [c("objects", dt, "footstep_stone", 0.36, 0.2 - 0.1 * k, seed=k + 9) for k, dt in enumerate((0.1, 0.45, 0.8))]
c("like nectar", 0.2, "chime_cloud", 0.34); c("like nectar", 0.8, "glint", 0.4)
c("the flip", 0.0, "swish_long", 0.32); c("the flip", 0.95, "whoosh_deep", 0.42); c("the flip", 1.0, "boom_sub", 0.35); c("the flip", 1.3, "breath_sigh", 0.4)
c("passion", 0.0, "swish_soft", 0.3); c("passion", 0.4, "drum_low", 0.3)
c("bitter first", 0.0, "wind_gust", 0.3, -0.3); for_k = [c("bitter first", dt, "footstep_dirt", 0.38, -0.2 + 0.1 * k, seed=k + 15) for k, dt in enumerate((0.1, 0.4))]
c("bitter first", 0.8, "hand_clench", 0.35)
c("then nectar", 0.8, "bloom_pad", 0.45); c("then nectar", 0.85, "shimmer", 0.42, 0.3); c("then nectar", 1.0, "bell_soft", 0.3)
c("self", 0.2, "glint", 0.36, 0.2); c("self", 0.5, "chime_cloud", 0.3)
c("pure", 0.0, "swish_long", 0.34); c("pure", 0.2, "bloom_pad", 0.42); c("pure", 0.4, "bell_soft", 0.34)
# viewer
for k in range(4): c("morning run", 0.1 + 0.3 * k, "footstep_dirt", 0.42, -0.5 + 0.3 * k, seed=k + 21)
c("morning run", 0.9, "glint", 0.38, 0.4)
c("sleep on time", 0.2, "cloth_rustle", 0.3); c("sleep on time", 0.6, "breath_sigh", 0.3); c("sleep on time", 0.9, "bell_soft", 0.22)
c("sweet later", 1.0, "shimmer", 0.4, 0.3); c("sweet later", 1.05, "glint", 0.4, 0.3)
c("next time", 0.2, "cloth_rustle", 0.3); c("next time", 1.0, "tick", 0.3)
c("first or later", 0.1, "glint", 0.34, -0.4); c("first or later", 1.3, "glint", 0.34, 0.4)
# card + loop
c("card a", 0.0, "boom_sub", 0.32); c("card a", 0.1, "bloom_pad", 0.45); c("card a", 0.5, "bell_soft", 0.36)
c("card b", 0.1, "swish_soft", 0.3); c("card b", 0.6, "chime_cloud", 0.3)
c("loop", 0.0, "swish_soft", 0.28)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
