#!/usr/bin/env python3
"""Sound design cue sheet for s027 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Every cue is tied to a shot start. The vine of light shimmers as it forks; tips glint and fade; it draws back into one stem with a riser and a bloom."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s027"
ga_env.setup(EP, 60, 1.0)
import render3
film, _ = render3.load_film(EP)
T = {s.name: s.t0 for s in film.shots}; D = film.duration; ends = {s.name: s.t1 for s in film.shots}
cues = []
def c(shot, dt, sound, gain=0.5, pan=0.0, **k): cues.append(dict(t=round(T[shot] + dt, 3), sound=sound, gain=gain, pan=pan, **k))
def amb(first, last, sound, gain, **k):
    t0 = T[first]; t1 = ends[last]
    cues.append(dict(t=round(max(0, t0 - 0.12), 3), sound=sound, gain=gain, dur=round(t1 - t0 + 0.3, 3), fade=0.25, **k))
cues.append(dict(t=0.0, sound="bed", gain=0.3, dur=round(D, 3), fade_in=0.4, fade_out=0.5))
amb("five", "none finished", "amb_palace", 0.4)
amb("krishna name", "that mind", "amb_battlefield", 0.3)
amb("many branched", "course", "amb_palace", 0.4)
amb("gym", "twenty percent", "amb_forest", 0.46)
amb("before battle", "told arjuna", "amb_battlefield", 0.32)
amb("about the mind", "about the mind", "amb_cosmic", 0.42)
amb("kurunandan", "resolved", "amb_battlefield", 0.3)
amb("only one", "only one", "amb_forest", 0.44)
amb("but those", "but those", "amb_battlefield", 0.3)
amb("their thoughts", "many branches", "amb_palace", 0.4)
amb("endless", "endless", "amb_cosmic", 0.42)
amb("more branches", "thinner", "amb_forest", 0.44)
amb("other four", "let them wait", "amb_palace", 0.38)
amb("pick one", "finish it", "amb_battlefield", 0.3)
amb("card", "card", "amb_palace", 0.38)
amb("loop", "loop", "amb_palace", 0.4)
# hook: five tips glint and fade one by one
for k, dt in enumerate((0.1, 0.4, 0.7, 1.0, 1.3)): c("five", dt, "glint", 0.28, -0.4 + 0.2 * k)
c("five", 0.0, "shimmer", 0.3); c("five", 0.2, "cloth_rustle", 0.28)
for k, dt in enumerate((0.1, 0.35, 0.6, 0.85, 1.1)): c("none finished", dt, "tick", 0.24, -0.3 + 0.15 * k)
c("none finished", 1.3, "breath_sigh", 0.32)
c("krishna name", 0.1, "bell_soft", 0.3); c("krishna name", 0.3, "cloth_rustle", 0.28)
c("that mind", 0.5, "glint", 0.3, 0.1)
c("many branched", 0.0, "riser", 0.3); c("many branched", 0.2, "shimmer", 0.38); c("many branched", 0.6, "swish_long", 0.28)
# l02: the list of half-done things
c("course", 0.3, "glint", 0.26, 0.3); c("course", 1.0, "glint", 0.26, 0.35); c("course", 1.7, "glint", 0.26, 0.4)
for k, dt in enumerate((0.1, 0.5, 0.9)): c("gym", dt, "footstep_dirt", 0.32, -0.2 + 0.1 * k, seed=k + 1)
c("gym", 0.3, "shimmer", 0.3)
c("new idea", 0.3, "chime_cloud", 0.32); c("new idea", 0.9, "breath_sigh", 0.32)
c("twenty percent", 0.2, "drum_low", 0.32); c("twenty percent", 0.5, "breath_sigh", 0.34)
# l03
c("before battle", 0.0, "wind_gust", 0.3); c("before battle", 0.3, "drum_low", 0.3)
c("told arjuna", 0.4, "cloth_rustle", 0.28)
c("about the mind", 0.0, "boom_sub", 0.28); c("about the mind", 0.3, "shimmer", 0.36); c("about the mind", 0.9, "chime_cloud", 0.3)
# l04-l05: Krishna
c("kurunandan", 0.3, "bell_soft", 0.28)
c("resolved", 0.1, "riser", 0.28); c("resolved", 0.4, "glint", 0.32, 0.2)
c("only one", 0.0, "bloom_pad", 0.36); c("only one", 0.3, "shimmer", 0.32)
c("but those", 0.3, "cloth_rustle", 0.28)
c("their thoughts", 0.0, "swish_soft", 0.3); c("their thoughts", 0.2, "shimmer", 0.32)
c("many branches", 0.1, "swish_long", 0.3); c("many branches", 0.4, "glint", 0.26, -0.3); c("many branches", 0.8, "glint", 0.26, 0.3)
c("endless", 0.0, "whoosh_deep", 0.3); c("endless", 0.3, "shimmer", 0.34)
# l06: thin out, choose one, finish
c("more branches", 0.2, "shimmer", 0.28)
c("thinner", 0.3, "glint", 0.26)
c("other four", 0.2, "glint", 0.3); c("other four", 0.6, "cloth_rustle", 0.26)
c("let them wait", 0.4, "breath_sigh", 0.3); c("let them wait", 0.8, "bell_soft", 0.26)
c("pick one", 0.0, "riser", 0.34); c("pick one", 0.6, "whoosh_deep", 0.32); c("pick one", 0.7, "bloom_pad", 0.4)
c("finish it", 0.1, "chime_cloud", 0.32); c("finish it", 0.3, "hand_clench", 0.3)
# card + loop
c("card", 0.0, "boom_sub", 0.28); c("card", 0.1, "bloom_pad", 0.4); c("card", 0.5, "bell_soft", 0.34); c("card", 4.5, "chime_cloud", 0.26)
c("loop", 0.0, "shimmer", 0.3); c("loop", 0.2, "glint", 0.28)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
