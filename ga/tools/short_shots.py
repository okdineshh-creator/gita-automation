#!/usr/bin/env python3
"""Fail (exit 1) if any shot of an episode is shorter than MIN seconds (flash cuts read as glitches).
usage: short_shots.py sNNN [min_seconds=0.5]. Lesson 10 Dec 2026: English lines are shorter than Hindi ones,
so cuts anchored to Hindi word numbers left 0.02-0.48 s shots; re-anchor cuts to the new words."""
import sys
from pathlib import Path
T = Path(__file__).resolve().parent; sys.path.insert(0, str(T)); import ga_env
EP = T.parent / "episodes" / sys.argv[1]; MIN = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5
ga_env.setup(EP, 60, 1.0)
import render3
film, _ = render3.load_film(EP)
short = [(s.name, round(s.t1 - s.t0, 2)) for s in film.shots if s.t1 - s.t0 < MIN]
print(sys.argv[1], "shots", len(film.shots), "under", MIN, "s:", short)
sys.exit(1 if short else 0)
