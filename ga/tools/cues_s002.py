#!/usr/bin/env python3
"""Sound design cue sheet for s002 -> sfx_cues.json + sfx_master.wav (SFX + ambience + tanpura bed, no voice).
Every cue is tied to a shot start."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s002"
ga_env.setup(EP, 60, 1.0)
import render3
film, _ = render3.load_film(EP)
T = {s.name: s.t0 for s in film.shots}; D = film.duration; ends = {s.name: s.t1 for s in film.shots}
cues = []
def c(shot, dt, sound, gain=0.5, pan=0.0, **k): cues.append(dict(t=round(T[shot] + dt, 3), sound=sound, gain=gain, pan=pan, **k))
def amb(first, last, sound, gain, **k):
    t0 = T[first]; t1 = ends[last]
    cues.append(dict(t=round(max(0, t0 - 0.12), 3), sound=sound, gain=gain, dur=round(t1 - t0 + 0.3, 3), fade=0.25, **k))
cues.append(dict(t=0.0, sound="bed", gain=0.32, dur=round(D, 3), fade_in=0.4, fade_out=0.5))
amb("study", "phone in hand", "amb_night", 0.5)
amb("krishna says", "not wasted", "amb_battlefield", 0.26)
amb("sigh", "losing", "amb_night", 0.5)
amb("chariot wide", "arjuna asks", "amb_battlefield", 0.38)
amb("halfway", "destroyed", "amb_battlefield", 0.42)
amb("krishna laughs", "krishna laughs", "amb_battlefield", 0.3)
amb("this world", "this world", "amb_palace", 0.45)
amb("next world", "next world", "amb_cosmic", 0.42)
amb("never destroyed", "never destroyed", "amb_palace", 0.42)
amb("does good", "does good", "amb_palace", 0.45)
amb("never bad end", "never bad end", "amb_battlefield", 0.26)
amb("rises", "rises", "amb_forest", 0.5)
amb("carries on", "left off", "amb_battlefield", 0.36)
amb("ten minutes", "start there", "amb_night", 0.48)
amb("every return", "every return", "amb_battlefield", 0.3)
amb("card a", "card a", "amb_cosmic", 0.42)
amb("card b", "loop", "amb_night", 0.48)
# hook: study, ping, phone in hand
c("study", 0.0, "swish_soft", 0.3, pan_from=-0.3, pan_to=0.2); c("study", 0.88, "phone_buzz", 0.55, 0.35); c("study", 0.9, "phone_ping", 0.5, 0.35)
c("study", 1.3, "cloth_rustle", 0.4, 0.1)
c("phone in hand", 0.2, "cloth_rustle", 0.35); c("phone in hand", 0.5, "phone_ping", 0.38, 0.1); c("phone in hand", 1.5, "phone_ping", 0.32, 0.1)
c("krishna says", 0.0, "whoosh_deep", 0.4, pan_from=-0.4, pan_to=0.2); c("krishna says", 0.3, "bloom_pad", 0.42); c("krishna says", 0.8, "shimmer", 0.38, 0.2)
c("not wasted", 0.2, "bell_soft", 0.36); c("not wasted", 1.4, "glint", 0.42, 0.2)
# feeling
c("sigh", 0.05, "breath_sigh", 0.5); c("sigh", 0.4, "cloth_rustle", 0.3, -0.1)
c("i cant", 0.1, "heartbeat", 0.45); c("i cant", 0.8, "heartbeat", 0.4)
c("losing", 0.3, "cloth_rustle", 0.35); c("losing", 0.6, "hand_clench", 0.35)
# arjuna asks
c("chariot wide", 0.0, "drum_low", 0.42); c("chariot wide", 0.05, "swish_soft", 0.3, pan_from=0.4, pan_to=-0.3); c("chariot wide", 0.7, "wind_gust", 0.24, -0.3)
c("arjuna asks", 0.4, "cloth_rustle", 0.3, -0.1)
c("halfway", 0.0, "riser", 0.28, dur=1.2)
for k, dt in enumerate((0.12, 0.5, 0.88, 1.26)): c("halfway", dt, "footstep_dirt", 0.4, -0.3 + 0.12 * k, seed=k + 3)
c("halfway", 1.3, "wind_gust", 0.36, 0.3, dur=1.6); c("halfway", 1.4, "whoosh_deep", 0.3, pan_from=0.0, pan_to=0.6)
c("destroyed", 0.3, "heartbeat", 0.55); c("destroyed", 1.0, "heartbeat", 0.5)
# krishna answers
c("krishna laughs", 0.2, "bell_soft", 0.28); c("krishna laughs", 0.5, "glint", 0.4, 0.2)
c("this world", 0.0, "swish_long", 0.36, pan_from=-0.3, pan_to=0.3); c("this world", 0.3, "chime_cloud", 0.36)
c("next world", 0.0, "boom_sub", 0.32); c("next world", 0.3, "shimmer", 0.34, 0.2)
c("never destroyed", 0.0, "swish_soft", 0.32); c("never destroyed", 0.6, "bloom_pad", 0.5); c("never destroyed", 0.75, "glint", 0.48, 0.2)
c("does good", 0.2, "bell_soft", 0.3); c("does good", 1.5, "cloth_rustle", 0.3)
c("never bad end", 0.25, "glint", 0.38, 0.2)
# rises, carries on
c("rises", 0.15, "cloth_rustle", 0.45); c("rises", 0.3, "sit_thump", 0.35); c("rises", 1.4, "shimmer", 0.42, 0.2); c("rises", 1.5, "bloom_pad", 0.4)
for k, dt in enumerate((0.1, 0.48, 0.86, 1.24)): c("carries on", dt, "footstep_dirt", 0.4, -0.2 + 0.1 * k, seed=k + 9)
c("carries on", 1.15, "glint", 0.42, 0.2)
for k, dt in enumerate((0.1, 0.48, 0.86)): c("left off", dt, "footstep_dirt", 0.42, 0.1 * k, seed=k + 15)
c("left off", 1.3, "chime_cloud", 0.34)
# meaning
c("ten minutes", 0.0, "swish_soft", 0.3, pan_from=-0.4, pan_to=0.4); c("ten minutes", 1.2, "bell_soft", 0.24)
c("yours", 0.3, "shimmer", 0.4, 0.1); c("yours", 1.0, "glint", 0.4)
c("phone again", 0.18, "phone_buzz", 0.5, 0.35); c("phone again", 0.2, "phone_ping", 0.45, 0.35); c("phone again", 0.6, "cloth_rustle", 0.35, 0.2)
c("phone again", 1.7, "sit_thump", 0.25, 0.3); c("phone again", 1.8, "bloom_pad", 0.34)
c("start there", 0.2, "cloth_rustle", 0.3); c("start there", 0.6, "bell_soft", 0.24)
c("every return", 0.0, "swish_long", 0.4, pan_from=0.3, pan_to=-0.3); c("every return", 0.6, "shimmer", 0.34, 0.5)
c("every return", 1.2, "glint", 0.4); c("every return", 1.7, "shimmer", 0.34, -0.5); c("every return", 2.3, "glint", 0.42)
# card + loop
c("card a", 0.0, "boom_sub", 0.32); c("card a", 0.1, "bloom_pad", 0.45); c("card a", 0.5, "bell_soft", 0.38)
c("card b", 0.1, "swish_soft", 0.3); c("card b", 0.6, "chime_cloud", 0.3)
c("loop", 0.0, "swish_soft", 0.28)
cues.sort(key=lambda q: q["t"])
(EP/"sfx_cues.json").write_text(json.dumps(cues, indent=1))
subprocess.run([sys.executable, str(Path(__file__).parent/"sfx.py"), str(EP/"sfx_cues.json"), str(EP/"sfx_master.wav"), "--duration", f"{D:.4f}"], check=True)
print("cues", len(cues))
