#!/usr/bin/env python3
"""Sound design cue sheet for s035 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Knot of light: shimmer/glint, twisting = hand_clench; BIG MOMENT on "teach (you)": shimmer + bloom_pad + soft boom,
with only the tanpura in the hold before it."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s035"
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
amb("knot", "losing", "amb_battlefield", 0.24)
amb("now hear", "answered", "amb_battlefield", 0.4)
amb("bowing", "the wise", "amb_forest", 0.46)
amb("the truth", "teach you", "amb_cosmic", 0.40)
amb("about wisdom", "about wisdom", "amb_forest", 0.4)
amb("carry it", "walk over", "amb_battlefield", 0.24)
amb("card", "card", "amb_cosmic", 0.40); amb("loop", "loop", "amb_battlefield", 0.24)
c("knot", 0.05, "glint", 0.32, 0.1); c("knot", 0.5, "hand_clench", 0.34); c("knot", 1.3, "tick", 0.2)
c("wont ask", 0.2, "heartbeat", 0.3)
c("answer", 0.1, "footstep_dirt", 0.22, -0.3, seed=1); c("answer", 0.6, "hand_clench", 0.28, 0.2)
c("one desk", 0.3, "bell_soft", 0.22, -0.2)
c("asking", 0.1, "shimmer", 0.22); c("asking", 0.6, "hand_clench", 0.36)
c("losing", 0.0, "cloth_rustle", 0.3, -0.2); c("losing", 0.4, "breath_sigh", 0.26)
c("now hear", 0.0, "whoosh_deep", 0.3); c("now hear", 0.3, "wind_gust", 0.22)
c("warrior", 0.2, "drum_low", 0.3)
c("my heart", 0.3, "cloth_rustle", 0.22, -0.2)
c("my mind", 0.5, "hand_clench", 0.3)
c("tell me", 0.2, "swish_soft", 0.22)
c("disciple", 0.1, "sit_thump", 0.3, -0.1); c("disciple", 0.5, "cloth_rustle", 0.24)
TM = rl("teach me", "l05", 11); c("teach me", TM + 0.3, "shimmer", 0.32); c("teach me", TM + 0.6, "glint", 0.26)
c("grief", 0.3, "wind_gust", 0.22); c("two armies", 0.0, "drum_low", 0.26); c("two armies", 0.5, "wind_gust", 0.2)
c("answered", 0.3, "chime_cloud", 0.3)
c("bowing", 0.2, "cloth_rustle", 0.24); c("bowing", 0.4, "bell_soft", 0.24)
AS = rl("by asking", "l07", 5); c("by asking", AS + 0.1, "shimmer", 0.3)
c("serving", 0.1, "footstep_dirt", 0.24, seed=2); c("serving", 0.6, "footstep_dirt", 0.24, seed=3)
c("the wise", 0.2, "bell_soft", 0.26)
c("the truth", 0.0, "swish_long", 0.26)
TE = rl("teach you", "l08", 7)
c("teach you", TE - 0.05, "shimmer", 0.5); c("teach you", TE, "bloom_pad", 0.55); c("teach you", TE, "boom_sub", 0.26); c("teach you", TE + 0.4, "chime_cloud", 0.3)
c("about wisdom", 0.3, "glint", 0.26)
c("carry it", 0.1, "footstep_dirt", 0.26, seed=4); c("carry it", 0.7, "footstep_dirt", 0.24, seed=5); c("carry it", 1.3, "footstep_dirt", 0.24, seed=6)
c("not losing", 0.5, "glint", 0.28); c("not losing", 0.8, "bell_soft", 0.24)
c("walk over", 0.1, "footstep_dirt", 0.28, seed=7); c("walk over", 0.5, "footstep_dirt", 0.28, seed=8)
c("card", 0.0, "boom_sub", 0.3); c("card", 0.1, "bloom_pad", 0.42); c("card", 0.5, "bell_soft", 0.36); c("card", 4.0, "chime_cloud", 0.24)
c("loop", 0.0, "swish_soft", 0.24); c("loop", 0.5, "glint", 0.3)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
