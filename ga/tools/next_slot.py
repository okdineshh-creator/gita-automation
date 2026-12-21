#!/usr/bin/env python3
"""Next free posting slot (IST) that is at least N minutes ahead (default 20) and not already in queue/queue.json.
Slots: 07:30 13:00 17:30 20:00 (4 a day from 20 Dec). usage: next_slot.py [minutes_ahead]  -> 2026-12-20T07:30"""
import datetime as dt, json, sys
from pathlib import Path
IST = dt.timezone(dt.timedelta(hours=5, minutes=30)); SL = ["07:30", "13:00", "17:30", "20:00"]
q = Path(__file__).resolve().parents[2] / "queue" / "queue.json"
used = {x["slot_ist"] for x in json.loads(q.read_text())} if q.exists() else set()
p = q.with_name("posted.json")   # slots of videos scheduled outside the queue
used |= {x["slot_ist"] for x in json.loads(p.read_text()) if x.get("slot_ist") and x.get("state") in ("scheduled", "pending_upload")} if p.exists() else set()
now = dt.datetime.now(IST).replace(tzinfo=None) + dt.timedelta(minutes=int(sys.argv[1]) if len(sys.argv) > 1 else 20)
for d in range(40):
    day = now.date() + dt.timedelta(days=d)
    for s in SL:
        t = dt.datetime.combine(day, dt.time.fromisoformat(s)); iso = t.strftime("%Y-%m-%dT%H:%M")
        if t >= now and iso not in used: print(iso); sys.exit(0)
sys.exit("no free slot in 40 days")
