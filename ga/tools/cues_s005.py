#!/usr/bin/env python3
"""Sound design cue sheet for s005 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Every cue is tied to a shot start."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s005"
ga_env.setup(EP, 60, 1.0)
import render3
film, _ = render3.load_film(EP)
T = {s.name: s.t0 for s in film.shots}; D = film.duration; ends = {s.name: s.t1 for s in film.shots}
cues = []
def c(shot, dt, sound, gain=0.5, pan=0.0, **k): cues.append(dict(t=round(T[shot] + dt, 3), sound=sound, gain=gain, pan=pan, **k))
def amb(first, last, sound, gain, **k):
    t0 = T[first]; t1 = ends[last]
    cues.append(dict(t=round(max(0, t0 - 0.12), 3), sound=sound, gain=gain, dur=round(t1 - t0 + 0.3, 3), fade=0.25, **k))
def link(shot, dt, k=0): c(shot, dt, "chime_cloud" if k % 2 else "glint", 0.36, -0.5 + 0.14 * k)   # one chain link lights
cues.append(dict(t=0.0, sound="bed", gain=0.30, dur=round(D, 3), fade_in=0.4, fade_out=0.5))
amb("point", "silence", "amb_forest", 0.48)
amb("counted", "counted", "amb_battlefield", 0.24)
amb("takes", "takes", "amb_forest", 0.45)
amb("snap", "snap", "amb_battlefield", 0.28)
amb("months", "months", "amb_night", 0.5)
amb("not sudden", "link by link", "amb_cosmic", 0.42)
amb("krishna speaks", "krishna speaks", "amb_battlefield", 0.38)
amb("dwelling", "dwelling", "amb_forest", 0.42)
amb("attachment", "attachment", "amb_battlefield", 0.34)
amb("wanting", "wanting", "amb_battlefield", 0.26)
amb("anger born", "anger born", "amb_forest", 0.42)
amb("krishna anger", "krishna anger", "amb_battlefield", 0.32)
amb("memory wavers", "reason destroyed", "amb_cosmic", 0.42)
amb("reason gone", "falls", "amb_battlefield", 0.4)
amb("that moment", "that moment", "amb_forest", 0.45)
amb("your own", "your own", "amb_battlefield", 0.26)
amb("words out", "words out", "amb_forest", 0.45)
amb("next time", "next time", "amb_battlefield", 0.26)
amb("let go", "send message", "amb_night", 0.48)
amb("card a", "card a", "amb_cosmic", 0.42)
amb("card b", "loop", "amb_forest", 0.46)
# hook: the angry sentence, the friend walks away
c("point", 0.0, "hand_clench", 0.42); c("point", 0.05, "whoosh_deep", 0.42, pan_from=-0.3, pan_to=0.4); c("point", 0.7, "boom_sub", 0.3, 0.3)
for k, dt in enumerate((0.3, 0.75, 1.2, 1.65)): c("point", dt, "footstep_dirt", 0.36, 0.3 + 0.08 * k, seed=k + 3)
for k, dt in enumerate((0.1, 0.55, 1.0)): c("walks away", dt, "footstep_dirt", 0.3, 0.6, seed=k + 7)
c("walks away", 0.4, "cloth_rustle", 0.3, -0.4)
c("silence", 0.05, "heartbeat", 0.45); c("silence", 0.3, "breath_sigh", 0.3)
c("counted", 0.0, "swish_soft", 0.3); c("counted", 0.15, "cloth_rustle", 0.3); link("counted", 0.6, 0); link("counted", 0.85, 1); link("counted", 1.1, 2)
c("takes", 0.4, "breath_sigh", 0.42, 0.3); c("takes", 1.2, "bell_soft", 0.2, 0.3)
# three seconds / three months
c("snap", 0.0, "swish_long", 0.32, pan_from=-0.3, pan_to=0.3); c("snap", 0.25, "hand_clench", 0.45); c("snap", 0.3, "whoosh_deep", 0.4, pan_from=0.0, pan_to=0.6)
c("months", 0.0, "tick", 0.28); c("months", 0.6, "tick", 0.24); c("months", 1.2, "tick", 0.2); c("months", 0.5, "cloth_rustle", 0.3)
# link by link
c("not sudden", 0.0, "boom_sub", 0.3); link("not sudden", 0.8, 0)
c("link by link", 0.0, "swish_soft", 0.26); link("link by link", 0.1, 0); link("link by link", 0.45, 1); link("link by link", 0.8, 2)
# Krishna names each link
c("krishna speaks", 0.0, "drum_low", 0.4); c("krishna speaks", 0.05, "swish_soft", 0.3, pan_from=0.4, pan_to=-0.3); c("krishna speaks", 0.6, "wind_gust", 0.22, -0.3)
link("dwelling", 0.06, 0); c("dwelling", 0.3, "cloth_rustle", 0.28)
link("attachment", 0.06, 1); c("attachment", 0.1, "swish_soft", 0.26)
link("wanting", 0.06, 2); c("wanting", 0.3, "shimmer", 0.3, 0.4)
link("anger born", 0.06, 3); c("anger born", 0.1, "hand_clench", 0.5); c("anger born", 0.4, "heartbeat", 0.45)
link("krishna anger", 0.65, 4); c("krishna anger", 0.2, "bell_soft", 0.22)
c("memory wavers", 0.0, "riser", 0.24, dur=1.4); link("memory wavers", 1.34, 5)
for k, dt in enumerate((0.15, 0.55, 0.95)): c("memory wavers", dt, "footstep_stone", 0.3, -0.1 * k, seed=k + 11)
c("reason destroyed", 0.0, "swish_soft", 0.28); link("reason destroyed", 1.06, 6); c("reason destroyed", 1.1, "boom_sub", 0.3)
link("reason gone", 0.62, 7); c("reason gone", 0.3, "breath_sigh", 0.4); c("reason gone", 0.9, "heartbeat", 0.4)
c("falls", 0.0, "sit_thump", 0.5); c("falls", 0.05, "boom_sub", 0.42); c("falls", 0.6, "arrow_thunk", 0.4, 0.2); c("falls", 0.65, "glint", 0.42, 0.4)
# what it means
c("that moment", 0.0, "swish_soft", 0.28); c("that moment", 0.4, "heartbeat", 0.42); c("that moment", 1.0, "heartbeat", 0.38)
c("your own", 0.1, "chime_cloud", 0.32); c("your own", 0.5, "bloom_pad", 0.3); c("your own", 2.1, "wind_gust", 0.24)
c("words out", 0.1, "hand_clench", 0.42); c("words out", 0.25, "whoosh_deep", 0.4, pan_from=-0.3, pan_to=0.4)
for k, dt in enumerate((0.65, 1.05, 1.45)): c("words out", dt, "footstep_dirt", 0.32, 0.4, seed=k + 15)
# next time: stop at the first link
c("next time", 0.0, "swish_soft", 0.28); c("next time", 1.3, "cloth_rustle", 0.3); c("next time", 1.65, "bell_soft", 0.4); c("next time", 1.7, "bloom_pad", 0.36)
c("let go", 0.4, "breath_sigh", 0.42); c("let go", 2.2, "shimmer", 0.3, -0.3)
c("send message", 0.2, "cloth_rustle", 0.28); c("send message", 2.0, "phone_ping", 0.45, 0.3); c("send message", 2.1, "swish_soft", 0.3, pan_from=0.0, pan_to=0.6)
# card + loop
c("card a", 0.0, "boom_sub", 0.32); c("card a", 0.1, "bloom_pad", 0.45); c("card a", 0.5, "bell_soft", 0.38)
c("card b", 0.1, "swish_soft", 0.3); c("card b", 2.0, "breath_sigh", 0.3)
c("loop", 0.0, "swish_soft", 0.28); c("loop", 0.9, "hand_clench", 0.3)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
