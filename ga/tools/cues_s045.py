#!/usr/bin/env python3
"""Sound design cue sheet for s045 (gold dust on the hands: glint/shimmer when it appears, cloth swish on each wipe; BIG MOMENT "perfection") -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Chart-line of light: tick on each up/down turn (rising chime up, low drum on a crash); the BIG MOMENT on "evenness":
shimmer + bloom_pad (+ soft boom), with only tanpura + ambience in the still hold before it. Structure from cues_s033.py."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s045"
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
amb("gold hands", "still ashamed", "amb_battlefield", 0.28)
amb("cousin", "behind back", "amb_palace", 0.42)
amb("everyone else", "shinier title", "amb_battlefield", 0.28)
amb("hide your work", "dust on hands", "amb_palace", 0.40)
amb("krishna saw", "krishna saw", "amb_forest", 0.36)
amb("all beings", "pervaded", "amb_cosmic", 0.40)
amb("worshipping", "a person", "amb_forest", 0.36)
amb("perfection", "perfection", "amb_cosmic", 0.40)
amb("his own", "his own", "amb_palace", 0.40)
amb("not grander", "not grander", "amb_battlefield", 0.26)
amb("in the gita", "your nature", "amb_forest", 0.36)
amb("never change", "never change", "amb_palace", 0.40)
amb("worship", "worship", "amb_cosmic", 0.40)
amb("next time", "next time", "amb_palace", 0.40)
amb("head up", "head up", "amb_battlefield", 0.28)
amb("card", "card", "amb_cosmic", 0.40); amb("loop", "loop", "amb_battlefield", 0.28)
wp = rl("gold hands", "l01", 4)
c("gold hands", 0.05, "glint", 0.34); c("gold hands", 0.3, "shimmer", 0.22); c("gold hands", wp, "cloth_rustle", 0.32); c("gold hands", wp + 0.45, "swish_soft", 0.26)
c("still ashamed", 0.3, "breath_sigh", 0.24)
c("cousin", 0.1, "footstep_stone", 0.24, 0.3, seed=1); c("cousin", 0.5, "footstep_stone", 0.22, 0.3, seed=2)
c("what do you do", 0.3, "cloth_rustle", 0.2, 0.2)
c("change subject", 0.1, "footstep_stone", 0.26, -0.2, seed=3); c("change subject", 0.55, "footstep_stone", 0.24, -0.3, seed=4)
c("behind back", 0.6, "hand_clench", 0.28); c("behind back", 0.7, "glint", 0.2)
c("everyone else", 0.1, "whoosh_deep", 0.22); c("everyone else", 0.4, "bell_soft", 0.18)
c("shinier title", 0.1, "chime_cloud", 0.22)
hd = rl("hide your work", "l05", 2)
c("hide your work", hd, "cloth_rustle", 0.32); c("hide your work", hd + 0.4, "swish_soft", 0.24)
c("dust on hands", rl("dust on hands", "l05", 9), "shimmer", 0.34); c("dust on hands", rl("dust on hands", "l05", 9), "glint", 0.3)
c("krishna saw", 0.3, "chime_cloud", 0.26)
c("all beings", 0.2, "whoosh_deep", 0.24); c("all beings", 0.6, "shimmer", 0.24)
pv = rl("pervaded", "l08", 5)
c("pervaded", 0.0, "riser", 0.24); c("pervaded", pv, "bloom_pad", 0.36); c("pervaded", pv, "shimmer", 0.34)
c("worshipping", 0.3, "glint", 0.26)
c("own work", 0.5, "shimmer", 0.2)
# BIG MOMENT: "perfection" (hold before it = tanpura + ambience only)
c("perfection", 0.0, "shimmer", 0.5); c("perfection", 0.05, "bloom_pad", 0.55); c("perfection", 0.05, "boom_sub", 0.26); c("perfection", 0.45, "chime_cloud", 0.3)
c("his own", 0.3, "glint", 0.24)
c("not grander", 0.2, "footstep_dirt", 0.22, seed=5)
c("in the gita", 0.2, "footstep_dirt", 0.24, seed=6); c("in the gita", 0.9, "footstep_dirt", 0.24, seed=7); c("in the gita", 1.6, "footstep_dirt", 0.22, seed=8)
c("your nature", 0.4, "shimmer", 0.22)
c("never change", 0.3, "cloth_rustle", 0.2)
ws = rl("worship", "l14", 7)
c("worship", 0.3, "cloth_rustle", 0.22); c("worship", ws, "bell_soft", 0.3)
c("next time", 0.2, "swish_soft", 0.24); c("next time", 0.4, "glint", 0.28)
c("head up", 0.0, "riser", 0.22); c("head up", 0.3, "shimmer", 0.36); c("head up", 0.6, "chime_cloud", 0.26)
c("card", 0.0, "boom_sub", 0.3); c("card", 0.1, "bloom_pad", 0.42); c("card", 0.5, "bell_soft", 0.36); c("card", 4.0, "chime_cloud", 0.24)
c("loop", 0.0, "swish_soft", 0.24); c("loop", 0.4, "glint", 0.3)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
