#!/usr/bin/env python3
"""Sound design cue sheet for s001 v2 -> episodes/s001/sfx_cues.json, sfx_master.wav (SFX + ambience + bed, no voice).
Every cue is tied to a shot start (so it survives re-timing when the real voice arrives)."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s001"
ga_env.setup(EP, 60, 1.0)
import render3
film, _ = render3.load_film(EP)
T = {s.name: s.t0 for s in film.shots}; D = film.duration
names = [s.name for s in film.shots]; ends = {s.name: s.t1 for s in film.shots}
cues = []
def c(shot, dt, sound, gain=0.5, pan=0.0, **k): cues.append(dict(t=round(T[shot] + dt, 3), sound=sound, gain=gain, pan=pan, **k))
def amb(first, last, sound, gain, **k):
    t0 = T[first]; t1 = ends[last]
    cues.append(dict(t=round(max(0, t0 - 0.12), 3), sound=sound, gain=gain, dur=round(t1 - t0 + 0.3, 3), fade=0.25, **k))
# ---- continuous layers ----
cues.append(dict(t=0.0, sound="bed", gain=0.34, dur=round(D, 3), fade_in=0.4, fade_out=0.5))
amb("hook awake", "hook moon", "amb_night", 0.55)
amb("krishna two words", "krishna two words", "amb_cosmic", 0.42)
amb("chariot wide", "krishna listens", "amb_battlefield", 0.40)
amb("reach for the wind", "wind wide", "amb_battlefield", 0.46)
amb("yes arjuna", "hard to stop", "amb_battlefield", 0.30)
amb("but", "but", "amb_battlefield", 0.26)
amb("abhyas archer", "abhyas archer", "amb_forest", 0.5)
amb("vairagya palm", "vairagya palm", "amb_battlefield", 0.24)
amb("runs and returns", "again", "amb_forest", 0.5)
amb("clinging fist", "let go", "amb_palace", 0.5)
amb("what if", "krishna smiles", "amb_battlefield", 0.38)
amb("card a", "card b", "amb_cosmic", 0.42)
amb("loop", "loop", "amb_night", 0.55)
# ---- hook: 2 a.m. ----
c("hook awake", 0.00, "tick", 0.5); c("hook awake", 0.02, "swish_long", 0.42, pan_from=-0.3, pan_to=0.2)
c("hook awake", 0.55, "cloth_rustle", 0.4, -0.2); c("hook awake", 1.0, "tick", 0.45, tock=True)
c("hook sits up", 0.12, "bed_creak", 0.5, -0.1); c("hook sits up", 0.2, "cloth_rustle", 0.45); c("hook sits up", 0.32, "tick", 0.4)
c("hook sits up", 1.05, "breath_sigh", 0.5); c("hook sits up", 1.32, "tick", 0.4, tock=True)
c("hook moon", 0.2, "cloth_rustle", 0.3); c("hook moon", 0.5, "shimmer", 0.42, 0.2)
c("hook moon", 1.18, "whoosh_deep", 0.42, pan_from=-0.1, pan_to=0.1)
# ---- Krishna: the cure ----
c("krishna two words", 0.28, "boom_sub", 0.36); c("krishna two words", 0.5, "bloom_pad", 0.5)
c("krishna two words", 1.1, "bell_soft", 0.42); c("krishna two words", 1.45, "glint", 0.5, 0.25)
# ---- the complaint ----
c("chariot wide", 0.0, "drum_low", 0.42); c("chariot wide", 0.05, "swish_soft", 0.3, pan_from=-0.5, pan_to=0.3)
c("chariot wide", 0.6, "wind_gust", 0.26, -0.3)
c("turns to krishna", 0.5, "cloth_rustle", 0.32, -0.25)
c("arjuna speaks", 0.45, "cloth_rustle", 0.3, -0.1); c("arjuna speaks", 2.15, "cloth_rustle", 0.26, -0.1)
c("krishna listens", 0.5, "glint", 0.4, 0.2)
c("reach for the wind", 0.0, "riser", 0.34, dur=1.05); c("reach for the wind", 1.02, "hand_clench", 0.6, 0.1)
c("reach for the wind", 1.08, "wind_gust", 0.38, 0.2); c("reach for the wind", 1.2, "shimmer", 0.36, 0.4)
c("wind wide", 0.0, "swish_long", 0.4, pan_from=0.3, pan_to=-0.3); c("wind wide", 0.25, "wind_gust", 0.36, -0.2, dur=2.2)
c("wind wide", 0.6, "boom_sub", 0.34); c("wind wide", 1.5, "wind_gust", 0.36, 0.4)
# ---- Krishna answers ----
c("yes arjuna", 0.12, "bell_soft", 0.3); c("yes arjuna", 0.3, "glint", 0.38, 0.2)
c("hard to stop", 0.02, "swish_soft", 0.26, pan_from=-0.4, pan_to=0.4); c("hard to stop", 0.4, "cloth_rustle", 0.26, 0.3)
c("but", 0.1, "swish_long", 0.36, pan_from=-0.2, pan_to=0.2); c("but", 0.72, "chime_cloud", 0.42); c("but", 1.2, "glint", 0.45, 0.25)
c("abhyas archer", 0.06, "bow_creak", 0.6, -0.1); c("abhyas archer", 0.6, "glint", 0.42, 0.1)
c("vairagya palm", 0.0, "bloom_pad", 0.45); c("vairagya palm", 0.6, "shimmer", 0.34, 0.2)
# ---- what it means ----
c("runs and returns", 0.72, "swish_soft", 0.42, pan_from=-0.1, pan_to=0.7); c("runs and returns", 0.8, "shimmer", 0.3, 0.5)
c("runs and returns", 2.15, "swish_soft", 0.36, pan_from=0.7, pan_to=-0.1); c("runs and returns", 3.1, "glint", 0.45)
c("again", 0.36, "swish_soft", 0.4, pan_from=0.0, pan_to=0.3); c("again", 1.2, "swish_soft", 0.3, pan_from=0.3, pan_to=0.0); c("again", 2.0, "glint", 0.45)
c("clinging fist", 0.05, "hand_clench", 0.6, 0.1); c("clinging fist", 0.2, "riser", 0.3, dur=1.5)
c("clinging fist", 0.45, "heartbeat", 0.55); c("clinging fist", 1.25, "heartbeat", 0.6)
c("clinging face", 0.3, "heartbeat", 0.62); c("clinging face", 0.98, "heartbeat", 0.5)
c("let go", 0.15, "breath_sigh", 0.5); c("let go", 0.3, "bloom_pad", 0.5); c("let go", 0.7, "chime_cloud", 0.4); c("let go", 1.0, "shimmer", 0.3, 0.1)
# ---- the open question ----
c("what if", 0.0, "drum_low", 0.36)
for k, dt in enumerate((0.16, 0.54, 0.92, 1.3)): c("what if", dt, "footstep_dirt", 0.42, -0.4 + 0.1 * k, seed=k + 1)
c("what if", 1.6, "cloth_rustle", 0.28, -0.1)
c("krishna smiles", 0.3, "bell_soft", 0.28); c("krishna smiles", 0.9, "glint", 0.42, 0.2); c("krishna smiles", 2.2, "glint", 0.34, 0.2)
# ---- verse card + loop ----
c("card a", 0.0, "boom_sub", 0.34); c("card a", 0.1, "bloom_pad", 0.45); c("card a", 0.55, "bell_soft", 0.4)
c("card b", 0.5, "chime_cloud", 0.34); c("card b", 4.4, "swish_long", 0.34, pan_from=0.0, pan_to=-0.5)
c("loop", 0.0, "swish_soft", 0.3); c("loop", 0.5, "tick", 0.42); c("loop", 1.36, "tick", 0.3, tock=True)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
