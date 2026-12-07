#!/usr/bin/env python3
"""Sound design cue sheet for s007 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Soft by design (22:00 slot). Every cue is tied to a shot start."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s007"
ga_env.setup(EP, 60, 1.0)
import render3
film, _ = render3.load_film(EP)
T = {s.name: s.t0 for s in film.shots}; D = film.duration; ends = {s.name: s.t1 for s in film.shots}
cues = []
def c(shot, dt, sound, gain=0.5, pan=0.0, **k): cues.append(dict(t=round(T[shot] + dt, 3), sound=sound, gain=gain, pan=pan, **k))
def amb(first, last, sound, gain, **k):
    t0 = T[first]; t1 = ends[last]
    cues.append(dict(t=round(max(0, t0 - 0.12), 3), sound=sound, gain=gain, dur=round(t1 - t0 + 0.3, 3), fade=0.25, **k))
cues.append(dict(t=0.0, sound="bed", gain=0.30, dur=round(D, 3), fade_in=0.4, fade_out=0.5))
amb("edge", "never end", "amb_night", 0.5)
amb("krishna said", "krishna said", "amb_palace", 0.4)
amb("winter summer", "winter summer", "amb_forest", 0.45)
amb("comes goes", "comes goes", "amb_palace", 0.4)
amb("bad week", "bad month", "amb_night", 0.5)
amb("feels like", "feels like", "amb_palace", 0.42)
amb("arjuna grief", "drowning", "amb_forest", 0.45)
amb("son of kunti", "son of kunti", "amb_cosmic", 0.42)
amb("senses", "senses", "amb_palace", 0.4)
amb("cold heat", "cold heat", "amb_forest", 0.45)
amb("joy pain", "joy pain", "amb_palace", 0.38)
amb("they come", "they come", "amb_forest", 0.45)
amb("they go", "they go", "amb_night", 0.48)
amb("bear them", "bear them", "amb_cosmic", 0.42)
amb("bharata", "bharata", "amb_night", 0.48)
amb("look at winter", "always leaves", "amb_forest", 0.45)
amb("a season", "not you", "amb_palace", 0.4)
amb("tonight", "morning", "amb_night", 0.5)
amb("card a", "card a", "amb_palace", 0.4)
amb("card b", "loop", "amb_night", 0.48)
# hook: bed's edge, head in hand
c("edge", 0.05, "breath_sigh", 0.42); c("edge", 0.3, "cloth_rustle", 0.32, 0.2); c("edge", 0.4, "tick", 0.18, 0.3)
c("bad time", 0.2, "cloth_rustle", 0.3); c("bad time", 0.8, "tick", 0.16, 0.3)
c("never end", 0.0, "swish_soft", 0.26, pan_from=0.2, pan_to=-0.2); c("never end", 0.3, "tick", 0.16, 0.3)
c("krishna said", 0.0, "whoosh_deep", 0.34, pan_from=-0.4, pan_to=0.2); c("krishna said", 0.3, "bloom_pad", 0.38); c("krishna said", 0.6, "glint", 0.36, 0.2)
c("winter summer", 0.0, "swish_long", 0.32, pan_from=-0.3, pan_to=0.3); c("winter summer", 0.85, "shimmer", 0.4, 0.2); c("winter summer", 0.9, "bloom_pad", 0.36)
c("comes goes", 0.2, "bell_soft", 0.3); c("comes goes", 0.5, "glint", 0.34, 0.2)
# a bad week, a bad month
c("bad week", 0.0, "swish_soft", 0.24); c("bad week", 0.6, "cloth_rustle", 0.3); c("bad week", 1.0, "heartbeat", 0.32)
c("bad month", 0.3, "cloth_rustle", 0.35); c("bad month", 0.5, "breath_sigh", 0.4); c("bad month", 1.2, "heartbeat", 0.3)
for k, dt in enumerate((0.15, 0.6, 1.05, 1.5)): c("feels like", dt, "footstep_stone", 0.32, -0.3 + 0.15 * k, seed=k + 3)
# Arjuna too
c("arjuna grief", 0.0, "drum_low", 0.3); c("arjuna grief", 0.4, "cloth_rustle", 0.3)
c("drowning", 0.3, "breath_sigh", 0.36); c("drowning", 0.6, "heartbeat", 0.32)
# Krishna: cold and heat come and go
c("son of kunti", 0.0, "boom_sub", 0.28); c("son of kunti", 0.2, "bloom_pad", 0.42); c("son of kunti", 0.5, "shimmer", 0.34)
c("senses", 0.3, "chime_cloud", 0.3); c("senses", 0.6, "glint", 0.3, 0.2)
c("cold heat", 0.0, "swish_long", 0.34, pan_from=0.3, pan_to=-0.3); c("cold heat", 0.75, "shimmer", 0.42, 0.1); c("cold heat", 0.8, "bloom_pad", 0.36)
c("joy pain", 0.3, "bell_soft", 0.26)
c("they come", 0.0, "swish_long", 0.34, pan_from=-0.6, pan_to=0.5); c("they come", 0.8, "glint", 0.36, 0.4)
c("they go", 0.0, "swish_soft", 0.26, pan_from=0.3, pan_to=-0.3); c("they go", 0.6, "shimmer", 0.34); c("they go", 0.7, "chime_cloud", 0.26)
c("bear them", 0.1, "bell_soft", 0.32); c("bear them", 1.0, "bloom_pad", 0.42); c("bear them", 1.1, "glint", 0.38, 0.2)
c("bharata", 0.2, "breath_sigh", 0.3); c("bharata", 0.6, "glint", 0.32, 0.3)
# winter always leaves
c("look at winter", 0.0, "wind_gust", 0.24, -0.3, dur=1.4); c("look at winter", 0.4, "cloth_rustle", 0.28)
c("always leaves", 0.4, "cloth_rustle", 0.3); c("always leaves", 0.55, "shimmer", 0.4, 0.2); c("always leaves", 0.6, "bloom_pad", 0.4)
c("a season", 0.2, "bell_soft", 0.28); c("a season", 1.0, "cloth_rustle", 0.26)
c("not you", 0.3, "glint", 0.3, 0.2)
c("tonight", 0.0, "swish_soft", 0.22); c("tonight", 0.3, "bed_creak", 0.34); c("tonight", 1.2, "breath_sigh", 0.28)
c("morning", 0.2, "bell_soft", 0.32); c("morning", 0.25, "bed_creak", 0.32); c("morning", 0.3, "bloom_pad", 0.42); c("morning", 0.4, "shimmer", 0.38)
# card + loop
c("card a", 0.0, "boom_sub", 0.26); c("card a", 0.1, "bloom_pad", 0.4); c("card a", 0.5, "bell_soft", 0.34)
c("card b", 0.1, "swish_soft", 0.24); c("card b", 1.6, "chime_cloud", 0.28)
c("loop", 0.0, "swish_soft", 0.24)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
