#!/usr/bin/env python3
"""Queue each finished Short at its slot once its automatic checks pass. Runs until all are shipped."""
import json, subprocess, time, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SLOTS = {"s004":"2026-12-08T13:00","s005":"2026-12-08T17:30","s006":"2026-12-08T20:00","s007":"2026-12-08T22:00",
         "s008":"2026-12-09T07:30","s009":"2026-12-09T10:30","s010":"2026-12-09T13:00","s011":"2026-12-09T17:30",
         "s012":"2026-12-09T20:00","s013":"2026-12-09T22:00","s014":"2026-12-10T07:30","s015":"2026-12-10T10:30","s016":"2026-12-10T13:00","s017":"2026-12-10T17:30","s018":"2026-12-10T20:00","s019":"2026-12-10T22:00","s020":"2026-12-11T07:30"}
done = set(); log = ROOT / "ship.log"
def note(s): log.open("a").write(time.strftime("%H:%M ") + s + "\n")
while len(done) < len(SLOTS):
    for e, slot in SLOTS.items():
        ep = ROOT / "episodes" / e
        if e in done or not (ep / "DONE").exists(): continue
        done.add(e)
        try:
            c = json.loads((ep / "check.txt").read_text().strip().splitlines()[-1])
            size = int((ep / "out/post_probe.txt").read_text().split(",")[1])
            I = float(re.search(r"I:\s*(-?[\d.]+)", (ep / "out/loudness.txt").read_text()).group(1))
            ok = (not c["black"]) and (not c["pops"]) and c["frames"] == c["expected"] and size < 95e6 and -16.5 < I < -13
            if not ok: note(f"{e} HELD: checks failed {c} size {size} I {I}"); continue
            r = subprocess.run([str(ROOT / ".venv/bin/python"), str(ROOT / "tools/queue_add.py"), e, slot, "--checked"], capture_output=True, text=True)
            note(f"{e} " + (r.stdout.strip() or r.stderr.strip()[-300:]))
        except Exception as x: note(f"{e} ERROR {x!r}")
    time.sleep(60)
