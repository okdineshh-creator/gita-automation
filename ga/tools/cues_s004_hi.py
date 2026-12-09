#!/usr/bin/env python3
"""Sound design cue sheet for s004 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Every cue is tied to a shot start. Drops of light = shimmer/glint; the sea = wind + bloom_pad."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s004"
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
amb("palms", "still empty", "amb_night", 0.5)
amb("ocean answer", "ocean answer", "amb_battlefield", 0.3)
amb("new phone", "joy", "amb_palace", 0.45)
amb("emptiness", "fill up", "amb_night", 0.5)
amb("krishna ocean", "the ocean", "amb_battlefield", 0.3)
amb("rivers", "rivers", "amb_cosmic", 0.42)
amb("full ocean", "peace", "amb_battlefield", 0.28)
amb("chaser", "chaser", "amb_night", 0.48)
amb("rivers every day", "does not move", "amb_battlefield", 0.28)
amb("let come", "dont rest", "amb_palace", 0.42)
amb("stop chasing", "stop chasing", "amb_night", 0.48)
amb("stillness", "stillness", "amb_battlefield", 0.26)
amb("card a", "card a", "amb_cosmic", 0.42)
amb("card b", "loop", "amb_night", 0.48)
# hook: drops fall into his palms and vanish
c("palms", 0.0, "swish_soft", 0.28, pan_from=-0.3, pan_to=0.1); c("palms", 0.25, "glint", 0.45, 0.1); c("palms", 0.55, "shimmer", 0.3, 0.1)
c("palms", 1.3, "breath_sigh", 0.3); c("palms", 1.7, "glint", 0.38, 0.1); c("palms", 2.1, "breath_sigh", 0.45)
c("still empty", 0.2, "heartbeat", 0.35); c("still empty", 1.2, "heartbeat", 0.3); c("still empty", 1.8, "cloth_rustle", 0.3)
c("ocean answer", 0.0, "whoosh_deep", 0.4, pan_from=0.4, pan_to=-0.2); c("ocean answer", 0.3, "wind_gust", 0.3, -0.2, dur=2.0)
c("ocean answer", 2.3, "bloom_pad", 0.42); c("ocean answer", 2.4, "chime_cloud", 0.32)
# new phone, new job, new city
c("new phone", 0.0, "swish_soft", 0.3); c("new phone", 0.12, "phone_ping", 0.5, 0.2); c("new phone", 0.15, "phone_buzz", 0.35, 0.2)
c("new job", 0.0, "cloth_rustle", 0.3); c("new job", 0.5, "glint", 0.42, 0.1)
for k, dt in enumerate((0.1, 0.5, 0.9, 1.3, 1.7)): c("new city", dt, "footstep_stone", 0.38, -0.3 + 0.12 * k, seed=k + 3)
c("new city", 0.2, "bell_soft", 0.24)
c("joy", 0.1, "shimmer", 0.36, 0.1); c("joy", 0.6, "chime_cloud", 0.26)
c("emptiness", 0.3, "shimmer", 0.22); c("emptiness", 0.6, "breath_sigh", 0.42); c("emptiness", 0.8, "tick", 0.2)
# one more thing
for k, dt in enumerate((0.1, 0.5, 0.9)): c("we think", dt, "footstep_stone", 0.4, 0.2 - 0.15 * k, seed=k + 11)
c("we think", 0.4, "tick", 0.22); c("we think", 0.9, "tick", 0.22)
c("one more", 0.3, "glint", 0.42, -0.2); c("one more", 0.5, "riser", 0.22, dur=1.2)
c("fill up", 0.0, "cloth_rustle", 0.4); c("fill up", 0.2, "swish_soft", 0.34, pan_from=0.0, pan_to=-0.5); c("fill up", 1.0, "hand_clench", 0.35)
# Krishna and the ocean
c("krishna ocean", 0.0, "swish_long", 0.36, pan_from=-0.3, pan_to=0.3); c("krishna ocean", 0.3, "wind_gust", 0.3, -0.3, dur=1.6); c("krishna ocean", 0.6, "shimmer", 0.34, -0.3)
c("the ocean", 0.2, "bloom_pad", 0.36); c("the ocean", 1.5, "glint", 0.38)
c("rivers", 0.0, "boom_sub", 0.3); c("rivers", 0.2, "shimmer", 0.4, 0.3); c("rivers", 1.5, "bell_soft", 0.32)
c("full ocean", 0.0, "swish_long", 0.34, pan_from=-0.4, pan_to=0.4); c("full ocean", 0.3, "wind_gust", 0.28, 0.3, dur=2.0); c("full ocean", 1.3, "bloom_pad", 0.48); c("full ocean", 1.4, "chime_cloud", 0.3, 0.3)
c("so too", 0.1, "shimmer", 0.32); c("so too", 0.7, "glint", 0.36)
c("all desires", 0.7, "glint", 0.36, -0.1); c("all desires", 1.7, "glint", 0.4); c("all desires", 1.8, "bell_soft", 0.26)
c("peace", 0.4, "bell_soft", 0.32); c("peace", 0.5, "glint", 0.36, 0.2); c("peace", 2.0, "chime_cloud", 0.26)
for k, dt in enumerate((0.05, 0.4, 0.75, 1.1, 1.45, 1.8)): c("chaser", dt, "footstep_stone", 0.42, -0.4 + 0.14 * k, seed=k + 21)
c("chaser", 1.9, "swish_soft", 0.3, pan_from=0.2, pan_to=0.7); c("chaser", 2.3, "breath_sigh", 0.35)
# the sea does not move
c("rivers every day", 0.0, "wind_gust", 0.3, 0.2, dur=2.6); c("rivers every day", 0.85, "shimmer", 0.32, 0.4); c("rivers every day", 1.85, "shimmer", 0.32, 0.4)
c("does not move", 0.3, "bloom_pad", 0.4); c("does not move", 0.5, "bell_soft", 0.24)
c("let come", 0.4, "glint", 0.42); c("let come", 0.7, "shimmer", 0.34); c("let come", 1.0, "chime_cloud", 0.26)
c("dont rest", 0.3, "cloth_rustle", 0.25); c("dont rest", 1.0, "glint", 0.3)
c("stop chasing", 0.05, "footstep_stone", 0.42, -0.2, seed=31); c("stop chasing", 0.45, "footstep_stone", 0.36, -0.1, seed=32)
c("stop chasing", 0.8, "breath_sigh", 0.35); c("stop chasing", 1.4, "shimmer", 0.34)
c("stillness", 0.0, "swish_long", 0.3); c("stillness", 0.6, "bloom_pad", 0.46); c("stillness", 1.0, "bell_soft", 0.3)
# card + loop
c("card a", 0.0, "boom_sub", 0.32); c("card a", 0.1, "bloom_pad", 0.45); c("card a", 0.5, "bell_soft", 0.38)
c("card b", 0.1, "swish_soft", 0.3); c("card b", 1.4, "glint", 0.36)
c("loop", 0.0, "swish_soft", 0.26); c("loop", 1.05, "glint", 0.34)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
