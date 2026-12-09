#!/usr/bin/env python3
"""Sound design cue sheet for s026 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Every cue is tied to a shot start. The red bundle thumps and grows with each worry; it lifts with a riser and turns to chime beside Krishna."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s026"
ga_env.setup(EP, 60, 1.0)
import render3
film, _ = render3.load_film(EP)
T = {s.name: s.t0 for s in film.shots}; D = film.duration; ends = {s.name: s.t1 for s in film.shots}
cues = []
def c(shot, dt, sound, gain=0.5, pan=0.0, **k): cues.append(dict(t=round(T[shot] + dt, 3), sound=sound, gain=gain, pan=pan, **k))
def amb(first, last, sound, gain, **k):
    t0 = T[first]; t1 = ends[last]
    cues.append(dict(t=round(max(0, t0 - 0.12), 3), sound=sound, gain=gain, dur=round(t1 - t0 + 0.3, 3), fade=0.25, **k))
cues.append(dict(t=0.0, sound="bed", gain=0.3, dur=round(D, 3), fade_in=0.4, fade_out=0.5))
amb("trudge", "medicines", "amb_forest", 0.46)
amb("eyes open", "chest", "amb_palace", 0.4)
amb("krishna took", "which people", "amb_battlefield", 0.32)
amb("fifth", "yours", "amb_forest", 0.46)
amb("never said", "emi paid", "amb_palace", 0.4)
amb("promise", "promise", "amb_cosmic", 0.42)
amb("condition", "those who", "amb_battlefield", 0.3)
amb("me alone", "me alone", "amb_palace", 0.38)
amb("ever joined", "ever joined", "amb_battlefield", 0.3)
amb("lifts off", "lifts off", "amb_forest", 0.44)
amb("i carry", "i carry", "amb_cosmic", 0.42)
amb("instalments", "instalments", "amb_forest", 0.44)
amb("the work", "mind rests", "amb_palace", 0.38)
amb("he carries", "he carries", "amb_battlefield", 0.3)
amb("card", "card", "amb_forest", 0.4)
amb("loop", "loop", "amb_forest", 0.44)
# hook: heavy dawn walk, the bundle grows with each worry
for k, dt in enumerate((0.1, 0.6, 1.1)): c("trudge", dt, "footstep_dirt", 0.36, -0.1 + 0.1 * k, seed=k + 1)
c("trudge", 0.0, "drum_low", 0.34); c("trudge", 0.3, "breath_sigh", 0.32)
c("rent", 0.3, "drum_low", 0.36); c("rent", 0.32, "glint", 0.3, -0.2)
c("medicines", 0.35, "drum_low", 0.38); c("medicines", 0.4, "glint", 0.3, -0.2)
c("eyes open", 0.3, "heartbeat", 0.42); c("eyes open", 0.4, "bed_creak", 0.3)
c("chest", 0.2, "breath_sigh", 0.4); c("chest", 0.5, "heartbeat", 0.36)
c("krishna took", 0.1, "bell_soft", 0.3); c("krishna took", 0.6, "shimmer", 0.34)
c("full security", 0.1, "cloth_rustle", 0.3); c("full security", 0.3, "bloom_pad", 0.38)
c("which people", 0.4, "glint", 0.32, 0.1)
# l02: the dates pile on
for k, dt in enumerate((0.1, 0.6, 1.1, 1.6)): c("fifth", dt, "footstep_dirt", 0.32, 0.2 - 0.1 * k, seed=k + 5)
c("fifth", 0.5, "drum_low", 0.36); c("fifth", 0.0, "phone_buzz", 0.26, 0.4)
c("first", 0.3, "drum_low", 0.4); c("first", 0.3, "swish_soft", 0.3)
c("shoulders", 0.4, "cloth_rustle", 0.32); c("shoulders", 1.3, "breath_sigh", 0.36)
c("yours", 0.3, "heartbeat", 0.36)
# l03: honesty line, the promise
c("never said", 0.2, "bell_soft", 0.28); c("emi paid", 0.6, "tick", 0.3); c("emi paid", 1.2, "breath_sigh", 0.3)
c("promise", 0.0, "boom_sub", 0.3); c("promise", 0.3, "shimmer", 0.38); c("promise", 0.9, "chime_cloud", 0.3)
c("condition", 0.1, "cloth_rustle", 0.32); c("condition", 0.4, "glint", 0.34)
# l04: Krishna, the bundle lifts
c("those who", 0.3, "bell_soft", 0.28)
c("me alone", 0.3, "breath_sigh", 0.28); c("me alone", 1.2, "shimmer", 0.3)
c("ever joined", 0.2, "glint", 0.3, 0.3)
c("lifts off", 0.0, "riser", 0.34); c("lifts off", 0.8, "whoosh_deep", 0.34, pan_from=0.0, pan_to=0.6); c("lifts off", 1.0, "breath_sigh", 0.34)
c("i carry", 0.1, "cloth_rustle", 0.3); c("i carry", 0.5, "chime_cloud", 0.36); c("i carry", 0.6, "bloom_pad", 0.4)
# l05
for k, dt in enumerate((0.1, 0.5, 0.9, 1.3)): c("instalments", dt, "footstep_dirt", 0.3, -0.1 + 0.1 * k, seed=k + 9)
c("the work", 0.1, "cloth_rustle", 0.3); c("the work", 0.9, "cloth_rustle", 0.26)
c("mind rests", 0.5, "breath_sigh", 0.3); c("mind rests", 0.8, "bell_soft", 0.28)
c("he carries", 0.0, "bloom_pad", 0.4); c("he carries", 0.4, "shimmer", 0.34)
# card + loop
c("card", 0.0, "boom_sub", 0.28); c("card", 0.1, "bloom_pad", 0.4); c("card", 0.5, "bell_soft", 0.34); c("card", 4.5, "chime_cloud", 0.26)
c("loop", 0.0, "drum_low", 0.3); c("loop", 0.3, "footstep_dirt", 0.3)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
