#!/usr/bin/env python3
"""Sound design cue sheet for s017 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Every cue is tied to a shot start."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s017"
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
amb("back to back", "carrying", "amb_battlefield", 0.26)
amb("dear to krishna", "dear to krishna", "amb_cosmic", 0.42)
amb("first mark", "first mark", "amb_battlefield", 0.38)
amb("one thing", "burns in chest", "amb_forest", 0.5)
amb("not him", "not him", "amb_battlefield", 0.26)
amb("only you", "only you", "amb_forest", 0.46)
amb("krishna says", "friend to all", "amb_battlefield", 0.34)
amb("free of mine", "free of mine", "amb_cosmic", 0.42)
amb("joy and sorrow", "joy and sorrow", "amb_forest", 0.5)
amb("forgiving", "forgiving", "amb_battlefield", 0.24)
amb("ever content", "mind given", "amb_battlefield", 0.34)
amb("dear to me", "dear to me", "amb_forest", 0.48)
amb("notice", "not okay", "amb_battlefield", 0.24)
amb("stop holding", "stop holding", "amb_forest", 0.48)
amb("moved on", "moved on", "amb_battlefield", 0.26)
amb("your turn", "your turn", "amb_forest", 0.48)
amb("card", "card", "amb_cosmic", 0.42)
amb("loop", "loop", "amb_battlefield", 0.26)
# hook: back to back, he walks off lightly, the ember burns in the fist
c("back to back", 0.0, "hand_clench", 0.5, -0.2); c("back to back", 0.05, "heartbeat", 0.45)
for k, dt in enumerate((0.15, 0.5, 0.85, 1.2)): c("back to back", dt, "footstep_dirt", 0.32, 0.1 + 0.12 * k, seed=k + 3)
c("he forgot", 0.0, "swish_soft", 0.28, pan_from=-0.2, pan_to=0.4)
for k, dt in enumerate((0.1, 0.45, 0.8)): c("he forgot", dt, "footstep_dirt", 0.3, 0.3 + 0.1 * k, seed=k + 7)
c("still you", 0.1, "heartbeat", 0.5); c("still you", 0.7, "breath_sigh", 0.3)
c("carrying", 0.2, "cloth_rustle", 0.36); c("carrying", 0.6, "hand_clench", 0.42, -0.1); c("carrying", 0.65, "glint", 0.3, -0.1)
c("dear to krishna", 0.0, "whoosh_deep", 0.38, pan_from=-0.4, pan_to=0.2); c("dear to krishna", 0.2, "bloom_pad", 0.42); c("dear to krishna", 0.6, "shimmer", 0.36, 0.2)
c("first mark", 0.0, "drum_low", 0.42); c("first mark", 0.05, "swish_soft", 0.3, pan_from=0.4, pan_to=-0.3); c("first mark", 0.7, "wind_gust", 0.22, -0.3)
# it still burns, only in you
c("one thing", 0.05, "breath_sigh", 0.48); c("one thing", 0.4, "cloth_rustle", 0.3)
c("burns in chest", 0.8, "hand_clench", 0.45); c("burns in chest", 0.85, "heartbeat", 0.5); c("burns in chest", 1.5, "heartbeat", 0.45)
c("not him", 0.0, "swish_long", 0.34, pan_from=0.4, pan_to=-0.3)
for k, dt in enumerate((0.1, 0.45, 0.8)): c("not him", dt, "footstep_dirt", 0.28, -0.4 - 0.1 * k, seed=k + 11)
c("only you", 0.2, "heartbeat", 0.5); c("only you", 0.9, "heartbeat", 0.45); c("only you", 1.2, "breath_sigh", 0.32)
# Krishna
c("krishna says", 0.0, "swish_soft", 0.3); c("krishna says", 0.3, "chime_cloud", 0.34); c("krishna says", 0.6, "glint", 0.36, 0.2)
c("no ill-will", 0.3, "cloth_rustle", 0.28, -0.2)
c("friend to all", 0.3, "bell_soft", 0.3); c("friend to all", 0.4, "glint", 0.36, 0.2)
c("free of mine", 0.0, "boom_sub", 0.3); c("free of mine", 0.3, "shimmer", 0.36, 0.2); c("free of mine", 1.5, "glint", 0.32)
c("joy and sorrow", 0.2, "wind_gust", 0.24, 0.2); c("joy and sorrow", 0.4, "breath_sigh", 0.3)
c("forgiving", 0.3, "bell_soft", 0.28); c("forgiving", 0.9, "breath_sigh", 0.28)
c("ever content", 0.2, "bloom_pad", 0.36); c("ever content", 1.2, "glint", 0.36, 0.3)
c("resolute", 0.0, "drum_low", 0.34); c("resolute", 0.3, "cloth_rustle", 0.3)
c("mind given", 0.0, "swish_long", 0.32, pan_from=-0.3, pan_to=0.3); c("mind given", 0.3, "cloth_rustle", 0.3, -0.2); c("mind given", 1.0, "chime_cloud", 0.34)
c("dear to me", 0.1, "swish_soft", 0.28); c("dear to me", 0.6, "bloom_pad", 0.42); c("dear to me", 0.8, "shimmer", 0.36, -0.2)
# notice, not okay, stop holding
c("notice", 0.3, "cloth_rustle", 0.3); c("notice", 1.0, "glint", 0.34, 0.2); c("notice", 1.0, "heartbeat", 0.34)
c("toward anyone", 0.0, "whoosh_deep", 0.32, pan_from=0.0, pan_to=-0.5); c("toward anyone", 0.5, "wind_gust", 0.26, -0.4)
c("not okay", 0.3, "cloth_rustle", 0.24); c("not okay", 1.9, "breath_sigh", 0.3)
c("stop holding", 0.4, "hand_clench", 0.45); c("stop holding", 0.6, "heartbeat", 0.42); c("stop holding", 1.8, "breath_sigh", 0.4)
# moved on, release
c("moved on", 0.0, "swish_soft", 0.28, pan_from=-0.3, pan_to=0.4)
for k, dt in enumerate((0.2, 0.6, 1.0, 1.4)): c("moved on", dt, "footstep_dirt", 0.24, 0.4 + 0.1 * k, seed=k + 15)
c("your turn", 0.1, "cloth_rustle", 0.36); c("your turn", 0.35, "shimmer", 0.46, 0.1); c("your turn", 0.4, "bloom_pad", 0.42); c("your turn", 0.9, "chime_cloud", 0.34)
# card + loop
c("card", 0.0, "boom_sub", 0.3); c("card", 0.1, "bloom_pad", 0.42); c("card", 0.6, "bell_soft", 0.36); c("card", 2.0, "shimmer", 0.26, 0.2)
c("loop", 0.0, "swish_soft", 0.28); c("loop", 0.1, "hand_clench", 0.36, -0.2)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
