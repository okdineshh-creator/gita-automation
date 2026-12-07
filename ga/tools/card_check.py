#!/usr/bin/env python3
"""Verse card must stay >= 7.45 s on screen (finish3 rule). Prints card span per episode."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
for e in sys.argv[1:]:
    ep = Path("episodes") / e; ga_env.setup(ep.resolve(), 60, 1.0)
    import importlib, render3; importlib.reload(render3)
    film, _ = render3.load_film(ep.resolve())
    sp = json.loads((ep / "shots.json").read_text())["shots"]
    cs = [(s.t0, s.t1) for s, d in zip(film.shots, sp) if d.get("verse_card")]
    tl = json.loads((ep / "timeline.json").read_text())
    span = cs[-1][1] - cs[0][0] if cs else 0
    print(e, "dur", round(tl["duration"], 2), "card", round(cs[0][0], 2) if cs else None, "->", round(cs[-1][1], 2) if cs else None, "span", round(span, 2), "OK" if span >= 7.5 else "SHORT")
