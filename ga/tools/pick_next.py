#!/usr/bin/env python3
"""Pick the next episode the cloud should produce (voice -> build -> render -> queue). Prints 'id=sNNN' or 'id=' (nothing to do).
Rules: id must be higher than every posted id; script.json + build_sNNN.py must exist; not already queued; not in jobs/skip.txt;
stop when the queue already holds HORIZON unposted checked Shorts (default 12 = two days of 6/day)."""
import json, os, sys, datetime as dt
from pathlib import Path
R = Path(__file__).resolve().parents[2]
HORIZON = int(os.environ.get("QUEUE_HORIZON", "12"))
posted = json.loads((R / "queue/posted.json").read_text()); queue = json.loads((R / "queue/queue.json").read_text())
done = {p["id"] for p in posted}; qids = {q["id"] for q in queue}
floor = max([i for i in done if i[:2] == "s0"], default="s000")
skip = set((R / "ga/jobs/skip.txt").read_text().split()) if (R / "ga/jobs/skip.txt").exists() else set()
IST = dt.timezone(dt.timedelta(hours=5, minutes=30)); now = dt.datetime.now(IST)
def ready(q):
    s = dt.datetime.fromisoformat(q["slot_ist"]).replace(tzinfo=IST)
    return q.get("approved") and q.get("checked") and q["id"] not in done and s > now - dt.timedelta(hours=6)
waiting = sum(1 for q in queue if ready(q))
if waiting >= HORIZON: print(f"# queue full ({waiting} ready)", file=sys.stderr); print("id="); sys.exit(0)
for d in sorted((R / "ga/episodes").glob("s[0-9][0-9][0-9]")):
    e = d.name
    if e <= floor or e in qids or e in skip: continue
    if (d / "script.json").exists() and (R / f"ga/tools/build_{e}.py").exists() and (R / f"ga/tools/cues_{e}.py").exists():
        print(f"id={e}"); sys.exit(0)
print("# no built episode left: write more scripts", file=sys.stderr); print("id=")
