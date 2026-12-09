#!/usr/bin/env python3
"""Sound design cue sheet for s032 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Blanket tug: cloth_rustle + soft glint; slide-off: swish_long + bloom; dawn: chime_cloud + bloom_pad."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s032"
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
def tug(shot, ts): 
    for t in ts: c(shot, t - 0.2, "cloth_rustle", 0.36, -0.1); c(shot, t, "glint", 0.26, 0.1)
cues.append(dict(t=0.0, sound="bed", gain=0.32, dur=round(D, 3), fade_in=0.4, fade_out=0.5))
amb("snooze", "angry", "amb_forest", 0.5); amb("grip wide", "wont let go", "amb_night", 0.45)
amb("five more", "five more", "amb_forest", 0.5); amb("every time", "every time", "amb_night", 0.45); amb("to shoulder", "to shoulder", "amb_forest", 0.5)
amb("real rest", "this grip", "amb_battlefield", 0.28); amb("cant rise", "cant rise", "amb_forest", 0.5)
amb("partha", "partha", "amb_cosmic", 0.42); amb("the foolish", "sleep fear grief", "amb_forest", 0.5); amb("despair pride", "despair pride", "amb_night", 0.45)
amb("never lets go", "never lets go", "amb_forest", 0.5); amb("dark firmness", "dark firmness", "amb_cosmic", 0.42)
amb("first on list", "first on list", "amb_battlefield", 0.28); amb("despair too", "despair too", "amb_palace", 0.42)
amb("tightens", "slips off", "amb_forest", 0.5); amb("light in", "warm face", "amb_battlefield", 0.28)
amb("card", "card", "amb_cosmic", 0.42); amb("loop", "loop", "amb_forest", 0.5)
rl = lambda shot, line, w: W[line][w] - T[shot]
tug("snooze", [0.3]); c("snooze", 1.9, "breath_sigh", 0.4); c("snooze", 0.0, "phone_buzz", 0.3, 0.4)
c("angry", 0.3, "hand_clench", 0.32); c("angry", 1.3, "breath_sigh", 0.34)
c("grip wide", 0.0, "whoosh_deep", 0.3); c("grip wide", 0.8, "bed_creak", 0.34, 0.2)
c("wont let go", 0.4, "shimmer", 0.3); c("wont let go", 0.5, "heartbeat", 0.3)
tug("five more", [rl("five more", "l02", 2)]); c("five more", 2.0, "breath_sigh", 0.32)
tug("every time", [rl("every time", "l02", 9)]); c("every time", 0.3, "bed_creak", 0.3)
tug("to shoulder", [rl("to shoulder", "l02", 14)])
c("real rest", 0.2, "breath_sigh", 0.24); c("real rest", 0.5, "bell_soft", 0.22)
c("this grip", 0.3, "drum_low", 0.3); c("cant rise", 0.1, "cloth_rustle", 0.32); c("cant rise", 0.75, "sit_thump", 0.3); c("cant rise", 0.8, "glint", 0.3)
c("partha", 0.0, "boom_sub", 0.3); c("partha", 0.2, "chime_cloud", 0.34); c("partha", 1.0, "bloom_pad", 0.4)
c("the foolish", 0.15, "cloth_rustle", 0.3, 0.3)
tug("sleep fear grief", [rl("sleep fear grief","l04",w) for w in (9,10,11)])
tug("despair pride", [rl("despair pride","l04",w) for w in (12,14)])
c("never lets go", 0.3, "bell_soft", 0.26); c("dark firmness", 0.0, "drum_low", 0.34); c("dark firmness", 0.2, "bloom_pad", 0.3)
for k in range(5): c("first on list", rl("first on list", "l06", 3) + 0.12*k, "bell_soft" if k == 0 else "glint", 0.28, -0.4 + 0.2*k)
c("despair too", 0.3, "breath_sigh", 0.34); c("despair too", 0.6, "heartbeat", 0.3)
c("tightens", 0.2, "hand_clench", 0.3); c("tightens", rl("tightens", "l06", 14), "heartbeat", 0.4); c("tightens", rl("tightens", "l06", 14), "glint", 0.3)
c("dont fight", 0.2, "cloth_rustle", 0.28); c("dont fight", 0.8, "shimmer", 0.3)
c("slips off", rl("slips off", "l07", 11), "swish_long", 0.34, pan_from=0.0, pan_to=-0.3); c("slips off", rl("slips off", "l07", 11) + 0.9, "bloom_pad", 0.42); c("slips off", rl("slips off", "l07", 11) + 0.9, "chime_cloud", 0.3)
c("light in", 0.2, "footstep_dirt", 0.3, seed=3); c("light in", 0.6, "footstep_dirt", 0.28, seed=4); c("light in", 0.3, "bloom_pad", 0.38)
c("warm face", 0.4, "shimmer", 0.3)
c("card", 0.0, "boom_sub", 0.32); c("card", 0.1, "bloom_pad", 0.45); c("card", 0.5, "bell_soft", 0.38); c("card", 4.0, "chime_cloud", 0.26)
c("loop", 0.0, "swish_soft", 0.26); c("loop", 0.9, "cloth_rustle", 0.36)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
