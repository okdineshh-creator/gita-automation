#!/usr/bin/env python3
"""Posting slot (IST) for a Short id: s002 = 2026-12-08 07:30, then 6 a day at 07:30 10:30 13:00 17:30 20:00 22:00.
usage: slot_of.py s021  -> 2026-12-11T10:30"""
import sys, datetime as dt
SL = ["07:30", "10:30", "13:00", "17:30", "20:00", "22:00"]
def slot_of(eid):
    i = int(eid[1:]) - 2; d = dt.date(2026, 12, 8) + dt.timedelta(days=i // 6)
    return f"{d.isoformat()}T{SL[i % 6]}"
if __name__ == "__main__": print(slot_of(sys.argv[1]))
