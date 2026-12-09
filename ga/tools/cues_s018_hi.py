#!/usr/bin/env python3
"""Sound design cue sheet for s018 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Every cue is tied to a shot start. Each new tally-light gets a small 'tick + glint'; the dog gift gets none."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s018"
ga_env.setup(EP, 60, 1.0)
import render3
film, _ = render3.load_film(EP)
T = {s.name: s.t0 for s in film.shots}; D = film.duration; ends = {s.name: s.t1 for s in film.shots}
cues = []
def c(shot, dt, sound, gain=0.5, pan=0.0, **k): cues.append(dict(t=round(T[shot] + dt, 3), sound=sound, gain=gain, pan=pan, **k))
def amb(first, last, sound, gain, **k):
    t0 = T[first]; t1 = ends[last]
    cues.append(dict(t=round(max(0, t0 - 0.12), 3), sound=sound, gain=gain, dur=round(t1 - t0 + 0.3, 3), fade=0.25, **k))
def tally(shot, dt, pan=-0.3): c(shot, dt, "tick", 0.42, pan); c(shot, dt + 0.02, "glint", 0.36, pan)
def steps(shot, t0, n, pan0=0.2, seed=1, snd="footstep_dirt"):
    for k in range(n): c(shot, t0 + 0.38 * k, snd, 0.36, pan0 + 0.1 * k, seed=seed + k)
cues.append(dict(t=0.0, sound="bed", gain=0.32, dur=round(D, 3), fade_in=0.4, fade_out=0.5))
amb("gives", "nobody came", "amb_forest", 0.5)
amb("two ways", "two ways", "amb_palace", 0.45)
amb("keeps count", "keeps count", "amb_forest", 0.5)
amb("every favour", "tally added", "amb_palace", 0.45)
amb("alms", "alms", "amb_cosmic", 0.42)
amb("help and time", "a gift given", "amb_battlefield", 0.3)
amb("right place", "right place", "amb_palace", 0.45)
amb("worthy", "worthy", "amb_forest", 0.45)
amb("nothing back", "nothing back", "amb_battlefield", 0.28)
amb("pure", "pure", "amb_cosmic", 0.42)
amb("hoping", "hoping", "amb_palace", 0.45)
amb("eyeing", "eyeing", "amb_battlefield", 0.28)
amb("grudgingly", "grudgingly", "amb_forest", 0.5)
amb("of passion", "of passion", "amb_palace", 0.45)
amb("loan wide", "loan wide", "amb_forest", 0.5)
amb("into a loan", "into a loan", "amb_battlefield", 0.28)
amb("dog", "stop counting", "amb_forest", 0.5)
amb("card", "card", "amb_cosmic", 0.42)
amb("loop", "loop", "amb_forest", 0.5)
# hook: the flame handed over, he walks off, a tally-light pops on
c("gives", 0.0, "swish_soft", 0.32, pan_from=-0.3, pan_to=0.3); c("gives", 0.1, "shimmer", 0.38, 0.1); tally("gives", 0.5)
steps("gives", 0.6, 3, 0.2, 3)
c("needed", 0.3, "cloth_rustle", 0.35, -0.1); steps("needed", 0.0, 4, 0.5, 7)
c("nobody came", 0.1, "heartbeat", 0.45); c("nobody came", 0.75, "breath_sigh", 0.42)
c("two ways", 0.0, "whoosh_deep", 0.36, pan_from=-0.4, pan_to=0.2); c("two ways", 0.4, "bloom_pad", 0.42); c("two ways", 0.7, "glint", 0.4, 0.2)
for k in range(5): tally("keeps count", 0.35 + 0.35 * k, -0.5 + 0.12 * k)
# every favour
c("every favour", 0.0, "swish_soft", 0.3, pan_from=-0.3, pan_to=0.3); c("every favour", 0.1, "shimmer", 0.34); tally("every favour", 0.45)
steps("every favour", 0.75, 2, 0.3, 11, "footstep_stone")
c("tally added", 0.2, "cloth_rustle", 0.3); tally("tally added", 0.8)
c("alms", 0.0, "boom_sub", 0.3); c("alms", 0.2, "chime_cloud", 0.34); c("alms", 1.0, "bloom_pad", 0.4)
c("help and time", 0.0, "swish_long", 0.34, pan_from=-0.4, pan_to=0.4); c("help and time", 0.2, "shimmer", 0.32); tally("help and time", 0.6)
steps("help and time", 0.95, 4, 0.2, 15)
# Krishna 17.20
c("a gift given", 0.15, "cloth_rustle", 0.3, 0.1); c("a gift given", 0.7, "glint", 0.42, 0.1); c("a gift given", 0.8, "bell_soft", 0.3)
c("right place", 0.2, "cloth_rustle", 0.3); c("right place", 0.6, "bloom_pad", 0.42); c("right place", 1.0, "shimmer", 0.36)
c("worthy", 0.3, "glint", 0.36, 0.2); c("worthy", 0.4, "bell_soft", 0.26)
c("nothing back", 0.4, "cloth_rustle", 0.28, -0.1); c("nothing back", 1.5, "shimmer", 0.34)
c("pure", 0.0, "swish_soft", 0.3); c("pure", 1.0, "bloom_pad", 0.48); c("pure", 1.2, "glint", 0.44, 0.2)
# Krishna 17.21
c("hoping", 0.0, "whoosh_deep", 0.32, pan_from=0.4, pan_to=-0.2); c("hoping", 0.3, "shimmer", 0.3); tally("hoping", 0.8, -0.4)
steps("hoping", 1.0, 3, 0.3, 21, "footstep_stone")
c("eyeing", 0.1, "heartbeat", 0.42); c("eyeing", 0.9, "heartbeat", 0.38)
c("grudgingly", 0.1, "hand_clench", 0.36, 0.2); c("grudgingly", 0.4, "breath_sigh", 0.32); tally("grudgingly", 0.7, 0.4)
steps("grudgingly", 0.9, 3, -0.2, 27)
c("of passion", 0.1, "drum_low", 0.34); c("of passion", 0.3, "glint", 0.34, 0.2)
# the loan
c("loan wide", 0.0, "drum_low", 0.38); c("loan wide", 0.3, "breath_sigh", 0.4); c("loan wide", 0.5, "wind_gust", 0.22, -0.3)
c("into a loan", 0.3, "cloth_rustle", 0.32); c("into a loan", 0.5, "heartbeat", 0.4); c("into a loan", 1.2, "heartbeat", 0.36)
# the dog: a gift with no tally
c("dog", 0.1, "cloth_rustle", 0.36); c("dog", 0.55, "sit_thump", 0.3); c("dog", 1.0, "swish_soft", 0.26); c("dog", 1.4, "shimmer", 0.34, 0.3)
for k in range(9): c("stop counting", 0.25 + 0.12 * k, "shimmer" if k % 3 == 0 else "tick", 0.16, -0.6 + 0.1 * k)
c("stop counting", 0.3, "bloom_pad", 0.38); c("stop counting", 0.8, "bell_soft", 0.28)
# card + loop
c("card", 0.0, "boom_sub", 0.32); c("card", 0.1, "bloom_pad", 0.45); c("card", 0.5, "bell_soft", 0.38); c("card", 4.0, "chime_cloud", 0.26)
c("loop", 0.0, "swish_soft", 0.28); c("loop", 0.1, "shimmer", 0.3)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
