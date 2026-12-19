#!/usr/bin/env python3
"""Gate for a rendered Short. Exit 0 = PASS (may be posted), exit 1 = HOLD. usage: qc_gate.py sNNN
Checks: picture (frames complete, no black frames, no pops), post file (size < 95 MB, duration <= 59.7 s),
loudness (-16.5 .. -13 LUFS)."""
import json, re, sys
from pathlib import Path
ep = Path(__file__).resolve().parents[1] / "episodes" / sys.argv[1]; out = ep / "out"; why = []
try:
    c = json.loads((ep / "check.txt").read_text().strip().splitlines()[-1])
    if c.get("frames") != c.get("expected"): why.append(f"frames {c.get('frames')} != expected {c.get('expected')}")
    for k in ("black", "pops"):
        if c.get(k): why.append(f"{k}: {c[k]}")
except Exception as e: why.append(f"check.txt unreadable: {e}")
try:
    a, b = (float(x) for x in (out / "post_probe.txt").read_text().strip().split(",")[:2])
    size, dur = max(a, b), min(a, b)
    if size >= 95e6: why.append(f"post file too big: {size / 1e6:.1f} MB")
    if dur > 59.7: why.append(f"too long for a Short: {dur:.1f} s")
except Exception as e: why.append(f"post_probe.txt unreadable: {e}")
try:
    m = re.search(r"I:\s*(-?\d+(?:\.\d+)?)\s*LUFS", (out / "loudness.txt").read_text())
    lufs = float(m.group(1))
    if not -16.5 <= lufs <= -13: why.append(f"loudness {lufs} LUFS out of range")
except Exception as e: why.append(f"loudness.txt unreadable: {e}")
print(sys.argv[1], "QC PASS" if not why else "QC HOLD: " + "; ".join(why))
sys.exit(1 if why else 0)
