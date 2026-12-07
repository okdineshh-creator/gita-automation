#!/usr/bin/env python3
"""Sound design cue sheet for s016 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Every cue is tied to a shot start."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s016"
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
amb("dozing", "eyes close", "amb_palace", 0.45)
amb("three kinds", "three kinds", "amb_battlefield", 0.26)
amb("your plate", "head drops", "amb_palace", 0.45)
amb("never lunch", "as nature", "amb_forest", 0.45)
amb("gold food", "gold food", "amb_battlefield", 0.24)
amb("strength", "strength", "amb_forest", 0.42)
amb("juicy lasting", "juicy lasting", "amb_cosmic", 0.42)
amb("dear to pure", "dear to pure", "amb_forest", 0.4)
amb("bitter sour", "bitter sour", "amb_battlefield", 0.26)
amb("too hot", "restless", "amb_palace", 0.42)
amb("pain disease", "pain disease", "amb_battlefield", 0.26)
amb("stale", "rotten", "amb_forest", 0.42)
amb("dear to dull", "dear to dull", "amb_battlefield", 0.24)
amb("which plate", "which plate", "amb_palace", 0.42)
amb("reach gold", "reach gold", "amb_forest", 0.42)
amb("see yourself", "see yourself", "amb_palace", 0.4)
amb("card a", "card a", "amb_cosmic", 0.42)
amb("card b", "loop", "amb_forest", 0.42)
# hook: dozing, the grey orb heavy at the belly
c("dozing", 0.0, "swish_soft", 0.28, pan_from=-0.3, pan_to=0.2); c("dozing", 0.1, "heartbeat", 0.3)
c("dozing", 0.95, "cloth_rustle", 0.32); c("dozing", 1.4, "breath_sigh", 0.38)
c("eyes close", 0.2, "breath_sigh", 0.4); c("eyes close", 1.25, "cloth_rustle", 0.3)
c("three kinds", 0.0, "whoosh_deep", 0.36, pan_from=-0.4, pan_to=0.3)
c("three kinds", 0.25, "glint", 0.4, -0.4); c("three kinds", 0.55, "glint", 0.38, 0.0); c("three kinds", 0.85, "chime_cloud", 0.3, 0.4)
c("your plate", 0.0, "swish_soft", 0.3); c("your plate", 0.55, "drum_low", 0.38); c("your plate", 0.6, "boom_sub", 0.26)
# the meeting
c("meeting", 0.0, "swish_long", 0.3, pan_from=0.3, pan_to=-0.3); c("meeting", 0.3, "footstep_stone", 0.3, 0.4)
c("meeting", 0.45, "cloth_rustle", 0.3, -0.2); c("meeting", 1.2, "breath_sigh", 0.35, -0.2)
c("head drops", 0.05, "cloth_rustle", 0.35); c("head drops", 0.9, "sit_thump", 0.3); c("head drops", 0.95, "tick", 0.3)
# honesty line
c("never lunch", 0.0, "swish_soft", 0.3); c("never lunch", 0.3, "bell_soft", 0.3); c("never lunch", 1.3, "shimmer", 0.3, 0.2)
c("as nature", 0.3, "glint", 0.36, 0.1); c("as nature", 1.0, "bloom_pad", 0.32)
# sattvic: gold
c("gold food", 0.0, "whoosh_deep", 0.34, pan_from=0.5, pan_to=0.0); c("gold food", 0.7, "shimmer", 0.42); c("gold food", 0.8, "bloom_pad", 0.38)
c("strength", 0.0, "swish_soft", 0.28); c("strength", 0.9, "glint", 0.42); c("strength", 1.0, "chime_cloud", 0.32)
c("juicy lasting", 0.0, "boom_sub", 0.3); c("juicy lasting", 0.2, "bloom_pad", 0.4); c("juicy lasting", 0.5, "bell_soft", 0.32)
c("dear to pure", 0.2, "glint", 0.4, 0.1); c("dear to pure", 0.4, "shimmer", 0.3)
# rajasic: red, spitting
c("bitter sour", 0.0, "swish_soft", 0.3); c("bitter sour", 0.5, "tick", 0.34, -0.3); c("bitter sour", 1.3, "tick", 0.34, -0.3); c("bitter sour", 2.0, "tick", 0.32, -0.3)
c("too hot", 0.75, "hand_clench", 0.4); c("too hot", 0.8, "glint", 0.36, 0.2); c("too hot", 1.4, "tick", 0.32, 0.2)
for k, dt in enumerate((0.1, 0.45, 0.8, 1.05, 1.35, 1.65)): c("restless", dt, "footstep_stone", 0.38, -0.2 + 0.08 * k, seed=k + 3)
c("restless", 0.0, "heartbeat", 0.4); c("restless", 0.8, "heartbeat", 0.4)
c("pain disease", 0.1, "drum_low", 0.36); c("pain disease", 0.3, "breath_sigh", 0.38)
# tamasic: grey, dull
c("stale", 0.0, "swish_soft", 0.26); c("stale", 0.4, "boom_sub", 0.24)
c("rotten", 0.2, "cloth_rustle", 0.34); c("rotten", 0.6, "breath_sigh", 0.4)
c("dear to dull", 0.0, "whoosh_deep", 0.3); c("dear to dull", 0.5, "bed_creak", 0.3); c("dear to dull", 0.6, "breath_sigh", 0.32)
# which plate, reach for the gold
c("which plate", 0.0, "swish_soft", 0.3, pan_from=0.3, pan_to=-0.2); c("which plate", 0.3, "glint", 0.34, -0.3); c("which plate", 1.3, "cloth_rustle", 0.26)
c("reach gold", 0.2, "cloth_rustle", 0.32); c("reach gold", 0.85, "shimmer", 0.42); c("reach gold", 0.9, "bloom_pad", 0.4); c("reach gold", 1.0, "glint", 0.42)
c("see yourself", 0.0, "swish_soft", 0.28); c("see yourself", 0.3, "bell_soft", 0.32)
# card + loop
c("card a", 0.0, "boom_sub", 0.3); c("card a", 0.1, "bloom_pad", 0.42); c("card a", 0.5, "bell_soft", 0.36)
c("card b", 0.1, "swish_soft", 0.28); c("card b", 0.6, "chime_cloud", 0.3)
c("loop", 0.0, "swish_soft", 0.28); c("loop", 0.3, "breath_sigh", 0.3)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
