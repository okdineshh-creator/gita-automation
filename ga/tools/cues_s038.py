#!/usr/bin/env python3
"""Sound design cue sheet for s038 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Far peak of light: shimmer/glint; walking: footsteps; the BIG MOMENT on "better": he turns, the light lands in his hands
(shimmer + bloom_pad + soft boom), with only the tanpura in the held breath before it."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s038"
ga_env.setup(EP, 60, 1.0)
import render3
film, _ = render3.load_film(EP)
T = {s.name: s.t0 for s in film.shots}; D = film.duration; ends = {s.name: s.t1 for s in film.shots}
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
cues = []
def c(shot, dt, sound, gain=0.5, pan=0.0, **k): cues.append(dict(t=round(T[shot] + dt, 3), sound=sound, gain=gain, pan=pan, **k))
def amb(first, last, sound, gain, **k):
    t0 = T[first]; t1 = ends[last]
    cues.append(dict(t=round(max(0, t0 - 0.12), 3), sound=sound, gain=gain, dur=round(t1 - t0 + 0.3, 3), fade=0.25, **k))
rl = lambda shot, line, w: W[line][w] - T[shot]
cues.append(dict(t=0.0, sound="bed", gain=0.32, dur=round(D, 3), fade_in=0.4, fade_out=0.5))
amb("peak", "resign", "amb_battlefield", 0.30)
amb("hills", "cafe", "amb_forest", 0.46)
amb("wanted out", "wanted out", "amb_battlefield", 0.34)
amb("asked krishna", "yoga of action", "amb_forest", 0.46)
amb("which better", "for certain", "amb_battlefield", 0.34)
amb("both paths", "both paths", "amb_cosmic", 0.40)
amb("both lead", "renouncing action", "amb_battlefield", 0.30)
amb("he meant", "right here", "amb_battlefield", 0.26)
amb("card", "card", "amb_cosmic", 0.40); amb("loop", "loop", "amb_battlefield", 0.30)
c("peak", 0.05, "shimmer", 0.30, -0.4); c("peak", 1.0, "breath_sigh", 0.24)
c("quit", 0.2, "heartbeat", 0.30)
c("resign", 0.0, "swish_soft", 0.24, pan_from=0.3, pan_to=-0.3); c("resign", 0.25, "footstep_dirt", 0.28, -0.1, seed=1); c("resign", 0.75, "footstep_dirt", 0.26, -0.2, seed=2)
c("hills", 0.0, "wind_gust", 0.24); c("hills", 0.2, "footstep_dirt", 0.26, seed=3); c("hills", 0.7, "footstep_dirt", 0.24, seed=4)
c("cafe", 0.1, "cloth_rustle", 0.24); c("cafe", 0.3, "glint", 0.28, -0.4)
c("wanted out", 0.1, "footstep_dirt", 0.26, seed=5); c("wanted out", 0.6, "footstep_dirt", 0.26, seed=6); c("wanted out", 1.1, "footstep_dirt", 0.24, seed=7); c("wanted out", 1.2, "shimmer", 0.22, -0.4)
c("asked krishna", 0.0, "whoosh_deep", 0.26); c("asked krishna", 0.2, "footstep_dirt", 0.24, 0.3, seed=8); c("asked krishna", 0.6, "chime_cloud", 0.28)
c("arjuna asks", 0.2, "breath_sigh", 0.22)
c("renouncing", 0.0, "cloth_rustle", 0.24, -0.2); c("renouncing", 0.3, "shimmer", 0.24, -0.5)
c("yoga of action", 0.2, "bell_soft", 0.22, 0.4)
c("which better", 0.2, "drum_low", 0.24); c("for certain", 0.1, "hand_clench", 0.28)
c("both paths", 0.0, "boom_sub", 0.22); c("both paths", 0.2, "chime_cloud", 0.32)
c("both lead", 0.1, "shimmer", 0.26, -0.4); c("both lead", 0.3, "bell_soft", 0.22, 0.4)
c("highest bliss", rl("highest bliss", "l06", 12), "bell_soft", 0.30)
# BIG MOMENT: "better" (the pause before "the yoga" is tanpura + ambience only)
BT = rl("of the two", "l07", 9)
c("of the two", BT - 0.35, "cloth_rustle", 0.26); c("of the two", BT - 0.05, "shimmer", 0.5); c("of the two", BT, "bloom_pad", 0.55); c("of the two", BT, "boom_sub", 0.26); c("of the two", BT + 0.4, "chime_cloud", 0.3)
c("renouncing action", 0.1, "glint", 0.3)
c("he meant", 0.1, "footstep_dirt", 0.26, seed=9); c("he meant", 0.6, "footstep_dirt", 0.26, seed=10); c("he meant", 1.1, "footstep_dirt", 0.24, seed=11)
c("resignation letter", 0.3, "glint", 0.28)
c("never said", 0.3, "bell_soft", 0.22)
c("my reading", 0.4, "shimmer", 0.26)
c("right here", 0.2, "bloom_pad", 0.30)
c("card", 0.0, "boom_sub", 0.3); c("card", 0.1, "bloom_pad", 0.42); c("card", 0.5, "bell_soft", 0.36); c("card", 4.0, "chime_cloud", 0.24)
c("loop", 0.0, "swish_soft", 0.24); c("loop", 0.4, "shimmer", 0.28, -0.4)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
