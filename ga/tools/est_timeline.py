#!/usr/bin/env python3
"""Silent-preview timing: script.json -> timeline.json with estimated word times (voice_fit.py replaces it once the voice exists).
usage: est_timeline.py episodes/sNNN [wps]"""
import json, re, sys
from pathlib import Path
ep = Path(sys.argv[1]); wps = float(sys.argv[2]) if len(sys.argv) > 2 else 2.7
sc = json.loads((ep / "script.json").read_text()); t = 0.12; out = []
for L in sc["lines"]:
    toks = re.findall(r"[\w'’]+[^\w\s]*", L["text"]); words = []
    for tok in toks:
        w = re.sub(r"[^\w'’]", "", tok); d = (0.16 + 0.055 * len(w)) * 2.7 / wps
        words.append(dict(text=w, start=round(t, 3), end=round(t + d, 3))); t += d
        if re.search(r"[.,:;!?…]$", tok): t += 0.28 if tok.endswith("...") or tok.endswith(".") else 0.16
    out.append(dict(id=L["id"], who=L.get("who", "N"), text=L["text"], start=words[0]["start"], end=words[-1]["end"], words=words)); t += L.get("gap", 0.2)
json.dump(dict(duration=round(t + 0.3, 2), lines=out, estimated=True), open(ep / "timeline.json", "w"), indent=1)
print("timeline ->", round(t + 0.3, 2), "s (estimated)")
