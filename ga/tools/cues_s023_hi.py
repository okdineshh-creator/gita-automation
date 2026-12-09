#!/usr/bin/env python3
"""Sound design cue sheet for s023 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Red dart: whoosh + hard glint + heartbeat on impact; gold wisp: shimmer + bloom; the four tests: four bell/glints."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s023"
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
def dart(shot, t0, t1, p0=-0.3, p1=0.3):
    c(shot, t0, "swish_soft", 0.42, pan_from=p0, pan_to=p1); c(shot, t1, "glint", 0.5, p1); c(shot, t1 + 0.02, "hand_clench", 0.3, p1); c(shot, t1 + 0.15, "heartbeat", 0.42, p1)
cues.append(dict(t=0.0, sound="bed", gain=0.32, dur=round(D, 3), fade_in=0.4, fade_out=0.5))
amb("blunt", "shrug wide", "amb_forest", 0.5); amb("four", "four", "amb_palace", 0.45); amb("only one", "only one", "amb_battlefield", 0.3)
amb("true", "unbothered", "amb_palace", 0.45); amb("alone wide", "still stuck", "amb_battlefield", 0.3)
amb("words that", "words that", "amb_cosmic", 0.42); amb("no unrest", "no unrest", "amb_palace", 0.45)
amb("true pleasant", "true pleasant", "amb_forest", 0.45); amb("beneficial", "beneficial", "amb_battlefield", 0.3)
amb("study", "study", "amb_palace", 0.45); amb("austerity", "austerity", "amb_cosmic", 0.42)
amb("four tests", "four tests", "amb_forest", 0.5); amb("one of four", "one of four", "amb_palace", 0.45)
amb("gold wisp", "lifts", "amb_forest", 0.5); amb("gentle", "gentle", "amb_battlefield", 0.3)
amb("card", "card", "amb_cosmic", 0.42); amb("loop", "loop", "amb_forest", 0.5)
# hook: the red dart
dart("blunt", 0.06, 0.5); c("blunt", 0.8, "cloth_rustle", 0.3, -0.3)
c("stung face", 0.3, "breath_sigh", 0.36); c("stung face", 0.8, "heartbeat", 0.36)
c("shrug wide", 0.1, "cloth_rustle", 0.32, -0.2); c("shrug wide", 0.4, "footstep_dirt", 0.28, 0.3)
c("four", 0.0, "whoosh_deep", 0.34); w0 = W["l01"][16] - T["four"]
for k in range(4): c("four", w0 + 0.14 * k, "bell_soft" if k == 0 else "glint", 0.3, -0.3 + 0.2 * k)
c("four", w0, "bloom_pad", 0.38)
c("only one", 0.1, "drum_low", 0.32); c("only one", W["l01"][23] - T["only one"], "tick", 0.3)
# it was true... went quiet
dart("true", 0.15, 0.62, 0.3, -0.3); c("hit face", 0.4, "breath_sigh", 0.4); c("hit face", 0.9, "heartbeat", 0.4)
c("unbothered", 0.1, "cloth_rustle", 0.3, 0.2); c("unbothered", 0.6, "shimmer", 0.2, 0.2)
c("alone wide", 0.2, "footstep_dirt", 0.3, 0.2, seed=3); c("alone wide", 0.6, "footstep_dirt", 0.28, 0.1, seed=4); c("alone wide", 1.0, "wind_gust", 0.22)
c("still stuck", 0.3, "heartbeat", 0.42); c("still stuck", W["l03"][7] - T["still stuck"], "heartbeat", 0.46)
# Krishna 17.15
c("words that", 0.0, "boom_sub", 0.3); c("words that", 0.2, "chime_cloud", 0.34); c("words that", 1.0, "bloom_pad", 0.4)
c("no unrest", 0.15, "cloth_rustle", 0.3, 0.1); c("no unrest", 0.7, "glint", 0.4, 0.1)
c("true pleasant", 0.3, "glint", 0.34, 0.2); c("true pleasant", 0.4, "bell_soft", 0.26)
c("beneficial", 0.3, "swish_long", 0.3, pan_from=-0.4, pan_to=0.3); c("beneficial", 1.1, "shimmer", 0.38, 0.3)
c("study", 0.2, "cloth_rustle", 0.3); c("study", 0.8, "bell_soft", 0.3)
c("austerity", 0.0, "swish_soft", 0.3); c("austerity", 1.0, "bloom_pad", 0.46); c("austerity", 1.2, "glint", 0.42, 0.2)
for k, w in enumerate((0, 3, 5, 7)): c("four tests", W["l06"][w] - T["four tests"], "glint" if k else "bell_soft", 0.34, -0.3 + 0.2 * k)
c("one of four", 0.2, "drum_low", 0.3); c("one of four", W["l06"][15] - T["one of four"], "chime_cloud", 0.32)
# gold wisp: lift, not sting
c("gold wisp", 0.15, "swish_long", 0.3, pan_from=0.3, pan_to=-0.3); c("gold wisp", 1.2, "shimmer", 0.42, -0.3); c("gold wisp", 1.3, "bloom_pad", 0.4)
c("lifts", 0.2, "cloth_rustle", 0.28); c("lifts", 0.6, "bell_soft", 0.3)
c("gentle", 0.2, "shimmer", 0.3, 0.2)
c("card", 0.0, "boom_sub", 0.32); c("card", 0.1, "bloom_pad", 0.45); c("card", 0.5, "bell_soft", 0.38); c("card", 4.0, "chime_cloud", 0.26)
c("loop", 0.0, "swish_soft", 0.26); c("loop", 0.9, "swish_soft", 0.36, pan_from=-0.3, pan_to=0.3)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
