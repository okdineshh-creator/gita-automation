#!/usr/bin/env python3
"""Variety ledger for the Shorts: so neighbouring videos do not look alike (scene, opening set, cast, idea-object, camera).
usage: variety_check.py --suggest [N=6]      what the NEXT episodes should use (sets/characters/objects to avoid or prefer)
       variety_check.py sNNN                 check one built episode against the 12 before it; exit 1 on a repeat
Reads only episodes/*/shots.json and the 'Idea-object:' line of tools/build_sNNN.py. No Claude needed."""
import json, re, sys, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
MAIN = {"arjuna", "krishna"}
def info(eid):
    f = ROOT / "episodes" / eid / "shots.json"
    if not f.exists(): return None
    S = json.loads(f.read_text(encoding="utf-8"))["shots"]
    sets = [s["set"] for s in S if s.get("set")]
    cast = collections.Counter(c.get("character") if isinstance(c, dict) else str(c) for s in S for c in (s.get("cast") or []))
    obj = ""
    b = ROOT / "tools" / f"build_{eid}.py"
    if b.exists():
        m = re.search(r"Idea-object:\s*(.+)", b.read_text(encoding="utf-8")[:3000])
        obj = (m.group(1).strip()[:70] if m else "")
    cam = [json.dumps(s.get("camera"))[:30] for s in S if s.get("camera")]
    return {"id": eid, "open": sets[0] if sets else "", "sets": sorted(set(sets) - {"cosmic"}), "guests": sorted(set(cast) - MAIN), "obj": obj, "cam": cam[:1]}
def ids(): return sorted(p.parent.name for p in (ROOT / "episodes").glob("s0*/shots.json"))
def suggest(n):
    L = [i for i in (info(e) for e in ids()[-12:]) if i]
    allsets = {"dwaraka", "forest_ashram", "forest_clearing", "palace_night", "battlefield", "gold_army", "seaside_army", "bedchamber", "split"}
    allguests = {"bhishma", "drona", "duryodhana", "sanjaya", "dhrishtadyumna", "dog"}
    recent_open = [i["open"] for i in L[-3:]]; seen_sets = collections.Counter(s for i in L[-6:] for s in i["sets"])
    seen_guests = {g for i in L for g in i["guests"]}
    print("last 12 episodes:"); [print(f"  {i['id']} open={i['open']:14s} guests={','.join(i['guests']) or '-':20s} object={i['obj']}") for i in L]
    print(f"\nNEXT {n} Shorts:")
    print("  opening set: NOT", recent_open, "| prefer", sorted(allsets - set(recent_open), key=lambda s: seen_sets[s])[:4])
    print("  guest character (at least 1 of every 3 Shorts):", sorted(allguests - seen_guests) or sorted(allguests))
    print("  idea-object: must be different from every object listed above (new shape, new action: lifts, carries, pours, climbs, falls, opens, ties, weighs...)")
    print("  never two Shorts in a row with the same opening set, guest or idea-object")
def check(eid):
    ids_ = ids(); me = info(eid)
    if not me: sys.exit(f"{eid}: no shots.json (build it first)")
    prev = [i for i in (info(e) for e in [x for x in ids_ if x < eid][-12:]) if i]
    bad = []
    if me["open"] in [i["open"] for i in prev[-3:]]: bad.append(f"opening set {me['open']} was used in the last 3 episodes")
    if me["obj"] and any(me["obj"][:30].lower() == i["obj"][:30].lower() for i in prev if i["obj"]): bad.append("idea-object repeats one of the last 12")
    if prev and me["guests"] and me["guests"] == prev[-1]["guests"]: bad.append("same guest cast as the episode before")
    print(eid, me); print("VARIETY FAIL: " + "; ".join(bad) if bad else "variety ok"); sys.exit(1 if bad else 0)
if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--suggest": suggest(int(a[1]) if len(a) > 1 else 6)
    elif a: check(a[0])
    else: print(__doc__)
