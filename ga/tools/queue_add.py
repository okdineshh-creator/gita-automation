#!/usr/bin/env python3
"""Ship a finished Short to the posting queue: push out/<id>_post.mp4 to branch 'media' (posts/<id>_post.mp4)
and add/update its item in queue/queue.json on 'main' (approved+checked only when --checked is given).
usage: queue_add.py <id> <slot_ist e.g. 2026-12-08T07:30> [--checked]"""
import json, os, shutil, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; REPO = Path(os.environ.get("GA_REPO", "/home/claude/gita-automation")); TX = Path(os.environ.get("GA_MEDIA_TX", "/home/claude/media_tx"))
def git(d, *a): r = subprocess.run(["git", "-C", str(d), "-c", "user.email=bot@gita-automation", "-c", "user.name=Gita Automation", *a], capture_output=True, text=True); \
    (r.returncode and sys.exit(f"git {a} failed: {r.stderr[-400:]}")); return r.stdout
eid, slot = sys.argv[1], sys.argv[2]; checked = "--checked" in sys.argv
_pp = REPO / "queue/posted.json"
if _pp.exists() and any(x.get("id") == eid and x.get("status") == "posted" for x in json.loads(_pp.read_text())): print(eid, "already posted - not queued"); sys.exit(0)
ep = ROOT / "episodes" / eid; mp4 = ep / "out" / f"{eid}_post.mp4"; meta = json.loads((ep / "meta.json").read_text(encoding="utf-8"))
assert mp4.exists() and mp4.stat().st_size < 95e6, ("post file missing or too big", mp4)
# media branch (append-only)
if not (TX / ".git").exists():
    TX.mkdir(parents=True, exist_ok=True); subprocess.run(["git", "init", "-q", "-b", "media", str(TX)], check=True)
    git(TX, "remote", "add", "origin", "https://github.com/okdineshh-creator/gita-automation")
git(TX, "fetch", "--depth", "1", "origin", "media"); git(TX, "reset", "--hard", "origin/media")
(TX / "posts").mkdir(exist_ok=True); shutil.copy2(mp4, TX / "posts" / mp4.name)
for junk in TX.glob("test_*"): junk.unlink()
git(TX, "add", "-A")
if git(TX, "status", "--porcelain").strip(): git(TX, "commit", "-qm", f"media {eid}"); git(TX, "push", "origin", "HEAD:media")
# queue on main
git(REPO, "pull", "-q", "--rebase", "--autostash", "origin", "main")
q = json.loads((REPO / "queue/queue.json").read_text()); q = [x for x in q if x["id"] != eid]
q.append({"id": eid, "slot_ist": slot, "media_path": f"posts/{mp4.name}", "yt_title": meta["yt_title"], "yt_description": meta["yt_description"],
          "yt_tags": meta["yt_tags"], "ig_caption": meta["ig_caption"], "sha256": __import__("hashlib").sha256(mp4.read_bytes()).hexdigest(), "approved": checked, "checked": checked})
q.sort(key=lambda x: x["slot_ist"]); (REPO / "queue/queue.json").write_text(json.dumps(q, ensure_ascii=False, indent=2) + "\n")
git(REPO, "add", "queue/queue.json")
if not git(REPO, "status", "--porcelain", "queue/queue.json").strip(): print("queued", eid, slot, "(unchanged)"); sys.exit(0)
git(REPO, "commit", "-qm", f"queue {eid} @ {slot}" + (" (checked)" if checked else " (held)")); git(REPO, "-c", "push.negotiate=true", "push", "origin", "HEAD:main")
print("queued", eid, slot, "checked" if checked else "HELD (not postable yet)")
