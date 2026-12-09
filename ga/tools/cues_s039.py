#!/usr/bin/env python3
"""Sound design cue sheet for s039 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Chart-line of light: tick on each up/down turn (rising chime up, low drum on a crash); the BIG MOMENT on "evenness":
shimmer + bloom_pad (+ soft boom), with only tanpura + ambience in the still hold before it. Structure from cues_s033.py."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s039"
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
amb("chart", "snap", "amb_palace", 0.42)
amb("trading", "win or loss", "amb_battlefield", 0.26)
amb("dhananjaya", "failure", "amb_battlefield", 0.30)
amb("evenness", "never said", "amb_cosmic", 0.40)
amb("money", "check chart", "amb_battlefield", 0.24)
amb("your work", "your work", "amb_palace", 0.40)
amb("card", "card", "amb_cosmic", 0.40); amb("loop", "loop", "amb_palace", 0.42)
# hook: up, crash, up, crash
for t, up in ((0.45, 1), (0.75, 0), (1.3, 1), (1.75, 0)):
    c("chart", t, "tick", 0.32, 0.2)
    c("chart", t, "chime_cloud" if up else "drum_low", 0.22 if up else 0.3)
c("chart", 0.6, "breath_sigh", 0.2); c("cant smile", 0.3, "heartbeat", 0.3)
c("green", 0.1, "riser", 0.24); c("green", 0.3, "footstep_stone", 0.24, -0.2, seed=1); c("green", 0.9, "footstep_stone", 0.24, 0.0, seed=2)
c("genius", 0.4, "shimmer", 0.28)
c("red lunch", 0.15, "drum_low", 0.34); c("red lunch", 0.55, "tick", 0.3); c("red lunch", 0.95, "boom_sub", 0.22)
c("snap", rl("snap", "l03", 5) - 0.1, "swish_soft", 0.32, -0.2); c("snap", rl("snap", "l03", 5) + 0.15, "footstep_stone", 0.26, 0.3, seed=3)
c("trading", 0.0, "whoosh_deep", 0.24); c("trading", 0.3, "footstep_dirt", 0.24, seed=4); c("trading", 0.9, "footstep_dirt", 0.24, seed=5)
c("any work", 0.2, "cloth_rustle", 0.22, 0.3); c("any work", 0.6, "footstep_dirt", 0.22, 0.3, seed=6)
c("krishna gave", 0.1, "footstep_dirt", 0.24, 0.3, seed=7); c("krishna gave", 0.5, "chime_cloud", 0.3)
c("win or loss", rl("win or loss", "l05", 7), "bell_soft", 0.26, -0.1); c("win or loss", rl("win or loss", "l05", 9), "drum_low", 0.26, 0.1)
c("dhananjaya", 0.2, "cloth_rustle", 0.22, 0.3)
c("fixed in yoga", 0.2, "shimmer", 0.24)
c("do your work", 0.1, "footstep_dirt", 0.24, seed=8)
c("attachment", 0.45, "hand_clench", 0.3); c("attachment", 0.7, "swish_long", 0.26, pan_from=-0.2, pan_to=-0.5)
c("stay even", rl("stay even", "l07", 6), "chime_cloud", 0.24)
c("failure", rl("failure", "l07", 9), "drum_low", 0.28)
# BIG MOMENT: "evenness" (hold before it = tanpura + ambience only)
c("evenness", 0.0, "shimmer", 0.5); c("evenness", 0.05, "bloom_pad", 0.55); c("evenness", 0.05, "boom_sub", 0.26); c("evenness", 0.45, "chime_cloud", 0.3)
c("evenness2", 0.3, "shimmer", 0.24)
c("never said", 0.3, "cloth_rustle", 0.22)
c("money", 0.2, "glint", 0.3)
c("check chart", 0.2, "tick", 0.24); c("check chart", 0.5, "tick", 0.22)
c("your work", 0.1, "footstep_stone", 0.26, seed=9); c("your work", 0.6, "footstep_stone", 0.26, seed=10); c("your work", 1.1, "footstep_stone", 0.24, seed=11)
c("card", 0.0, "boom_sub", 0.3); c("card", 0.1, "bloom_pad", 0.42); c("card", 0.5, "bell_soft", 0.36); c("card", 4.0, "chime_cloud", 0.24)
c("loop", 0.0, "swish_soft", 0.24); c("loop", 0.5, "glint", 0.3)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
