#!/usr/bin/env python3
"""script.json -> meta.json (title, description, tags) for queue_add.py.
--check-new = stop if this story is already queued or posted. usage: story_meta.py episodes/sNNN [--check-new]"""
import json, sys
from pathlib import Path
ep = Path(sys.argv[1]).resolve(); sc = json.loads((ep / "script.json").read_text(encoding="utf-8")); Q = Path(__file__).resolve().parents[2] / "queue"
if "--check-new" in sys.argv:
    k = lambda s: " ".join((s or "").lower().split()).rstrip(".!? ")
    for x in json.loads((Q / "queue.json").read_text()) + json.loads((Q / "posted.json").read_text()):
        if x["id"] == ep.name or k(x.get("yt_title") or x.get("title")) == k(sc["title"]): sys.exit(f"{ep.name} is already in the queue or posted")
    print("new story"); sys.exit(0)
(ep / "meta.json").write_text(json.dumps(dict(yt_title=sc["title"], yt_description=sc.get("description") or sc["title"], ig_caption=sc.get("description", ""),
                                              yt_tags=["BhagavadGita", "Gita", "Krishna", "Mahabharata", "Shorts"]), indent=1, ensure_ascii=False)); print("meta ok")
