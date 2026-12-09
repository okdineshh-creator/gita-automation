#!/usr/bin/env python3
"""Sound design cue sheet for s021 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Every cue is tied to a shot start. The wheel of light hums (shimmer) and turns; trembling arms get cloth rustle and breath."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s021"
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
amb("holding", "falls apart", "amb_palace", 0.4)
amb("krishna quoted", "krishna quoted", "amb_battlefield", 0.3)
amb("tells himself", "tells himself", "amb_night", 0.4)
amb("two years", "two years", "amb_palace", 0.4)
amb("no day off", "no day off", "amb_night", 0.4)
amb("without me", "without me", "amb_palace", 0.38)
amb("all actions", "all actions", "amb_cosmic", 0.42)
amb("qualities", "qualities", "amb_battlefield", 0.3)
amb("are done", "are done", "amb_night", 0.4)
amb("deluded", "deluded", "amb_palace", 0.4)
amb("believes", "believes", "amb_battlefield", 0.28)
amb("i am the doer", "the sentence", "amb_night", 0.4)
amb("hands insert", "hands insert", "amb_palace", 0.4)
amb("not praise", "dont quit", "amb_battlefield", 0.3)
amb("whole heart", "whole heart", "amb_night", 0.4)
amb("lowers arms", "keeps turning", "amb_palace", 0.42)
amb("card", "card", "amb_cosmic", 0.42)
amb("loop", "loop", "amb_palace", 0.4)
# hook: straining under the turning wheel
c("holding", 0.0, "breath_sigh", 0.36); c("holding", 0.1, "shimmer", 0.4); c("holding", 0.3, "cloth_rustle", 0.3); c("holding", 1.2, "heartbeat", 0.34)
c("falls apart", 0.0, "swish_soft", 0.3, pan_from=-0.4, pan_to=0.4); c("falls apart", 0.3, "hand_clench", 0.36); c("falls apart", 1.0, "breath_sigh", 0.3)
c("krishna quoted", 0.1, "bell_soft", 0.26); c("krishna quoted", 0.5, "shimmer", 0.3, -0.3); c("krishna quoted", 1.2, "cloth_rustle", 0.28, 0.3)
c("tells himself", 0.0, "swish_long", 0.28, pan_from=0.4, pan_to=-0.4); c("tells himself", 0.4, "glint", 0.32, 0.2)
c("two years", 0.0, "tick", 0.3); c("two years", 0.6, "tick", 0.26); c("two years", 1.2, "tick", 0.22); c("two years", 0.3, "breath_sigh", 0.34)
c("no day off", 0.2, "sit_thump", 0.36); c("no day off", 0.5, "breath_sigh", 0.32)
c("without me", 0.05, "drum_low", 0.36); c("without me", 0.3, "hand_clench", 0.36)
# Krishna: all actions are done by nature's qualities
c("all actions", 0.0, "boom_sub", 0.3); c("all actions", 0.2, "shimmer", 0.4); c("all actions", 0.6, "bloom_pad", 0.36)
c("qualities", 0.0, "swish_long", 0.3, pan_from=-0.5, pan_to=0.5); c("qualities", 0.3, "chime_cloud", 0.3)
for k, dt in enumerate((0.0, 0.4, 0.8, 1.2)): c("qualities", 0.2 + dt, "footstep_dirt", 0.26, -0.3 + 0.1 * k, seed=k + 3)
c("are done", 0.2, "cloth_rustle", 0.28); c("are done", 0.4, "glint", 0.3, -0.2)
c("deluded", 0.0, "riser", 0.3); c("deluded", 0.2, "heartbeat", 0.36); c("deluded", 0.4, "cloth_rustle", 0.3)
c("believes", 0.2, "bell_soft", 0.28); c("believes", 0.5, "glint", 0.32, 0.2)
c("i am the doer", 0.1, "whoosh_deep", 0.34); c("i am the doer", 0.4, "hand_clench", 0.38)
# that's the sentence; not praise, delusion
c("the sentence", 0.0, "swish_soft", 0.3, pan_from=0.0, pan_to=-0.5); c("the sentence", 0.6, "breath_sigh", 0.3)
c("hands insert", 0.0, "shimmer", 0.42); c("hands insert", 0.3, "cloth_rustle", 0.3)
c("not praise", 0.2, "cloth_rustle", 0.3, 0.3); c("not praise", 0.5, "bell_soft", 0.26)
c("delusion", 0.0, "drum_low", 0.3); c("delusion", 0.6, "breath_sigh", 0.34)
# work with a whole heart; the wheel turns without his arms
for k, dt in enumerate((0.1, 0.5, 0.9, 1.3, 1.7)): c("dont quit", dt, "footstep_dirt", 0.32, -0.3 + 0.12 * k, seed=k + 7)
c("whole heart", 0.2, "cloth_rustle", 0.3); c("whole heart", 0.5, "chime_cloud", 0.3)
c("lowers arms", 0.35, "cloth_rustle", 0.36); c("lowers arms", 0.6, "breath_sigh", 0.36); c("lowers arms", 0.9, "shimmer", 0.4)
c("keeps turning", 0.0, "bloom_pad", 0.4); c("keeps turning", 0.4, "glint", 0.32, 0.3); c("keeps turning", 0.8, "bell_soft", 0.28)
# card + loop
c("card", 0.0, "boom_sub", 0.3); c("card", 0.1, "bloom_pad", 0.42); c("card", 0.5, "bell_soft", 0.34); c("card", 4.5, "chime_cloud", 0.26)
c("loop", 0.0, "swish_soft", 0.26); c("loop", 0.3, "breath_sigh", 0.3)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
