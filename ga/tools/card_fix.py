#!/usr/bin/env python3
"""After build_sNNN.py: if the verse card would be on screen < 7.55 s (finish3 needs 7.45), start the first card shot
earlier by shortening the shot before it (kept >= 1.0 s). usage: card_fix.py sNNN"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
e = sys.argv[1]; ep = (Path(__file__).resolve().parents[1] / "episodes" / e)
ga_env.setup(ep, 60, 1.0); import render3
film, _ = render3.load_film(ep); p = ep / "shots.json"; S = json.loads(p.read_text(encoding="utf-8"))
idx = [i for i, d in enumerate(S["shots"]) if d.get("verse_card")]
if not idx: sys.exit("no card")
a, b = film.shots[idx[0]].t0, film.shots[idx[-1]].t1
if b - a >= 7.55: print(e, "card ok", round(b - a, 2)); sys.exit()
i = idx[0]; new = max(b - 7.6, film.shots[i - 1].t0 + 1.0)
S["shots"][i]["at"] = round(new * 60) / 60
p.write_text(json.dumps(S, ensure_ascii=False, indent=1), encoding="utf-8")
print(e, "card moved", round(a, 2), "->", round(new, 2), "span", round(b - new, 2), "OK" if b - new >= 7.45 else "STILL SHORT")
