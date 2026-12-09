#!/usr/bin/env python3
"""Render + ship the English re-edits of finished Hindi Shorts, one at a time, as soon as each is voiced.
A Short is picked up when episodes/<id>/EN_VOICED exists (written by the converting agent after verify_voice passed).
  render: tools/finish_ep.sh <id>  -> gate on check.txt + loudness  -> EN_RENDERED (or EN_FAIL with the reason)
  ship:   not yet on Instagram -> tools/queue_add.py <id> <its slot> --checked (the English file replaces the Hindi one)
          already on Instagram -> media branch posts_en/<id>_post.mp4 (YouTube backlog, uploaded in order later)
          then the English sources are committed to main -> EN_SHIPPED
usage: en_rollout.py s011 s012 ... [--hours 8]     (env GA_REPO, GA_MEDIA_TX as for queue_add.py)"""
import json, os, re, shutil, subprocess, sys, time
from pathlib import Path
GA = Path(__file__).resolve().parents[1]; REPO = Path(os.environ["GA_REPO"]); TX = Path(os.environ["GA_MEDIA_TX"])
PY = str(GA / ".venv/bin/python"); LOG = GA / "en_rollout.log"
def log(*a):
    s = time.strftime("%H:%M:%S ") + " ".join(map(str, a)); print(s, flush=True); LOG.open("a").write(s + "\n")
def git(d, *a, check=True):
    r = subprocess.run(["git", "-C", str(d), "-c", "user.email=bot@gita-automation", "-c", "user.name=Gita Automation", *a], capture_output=True, text=True)
    if check and r.returncode: raise RuntimeError(f"git {a}: {r.stderr[-300:]}")
    return r.stdout
def on_instagram(eid):
    git(REPO, "fetch", "-q", "origin", "main")
    p = json.loads(git(REPO, "show", "origin/main:queue/posted.json"))
    return any(x["id"] == eid and (x.get("instagram") or {}).get("media_id") for x in p)
def slot(eid):
    q = json.loads(git(REPO, "show", "origin/main:queue/queue.json"))
    return next(x["slot_ist"] for x in q if x["id"] == eid)
def gate(ep):
    c = json.loads((ep / "check.txt").read_text().strip().splitlines()[-1])
    pops = [p[1] if isinstance(p, (list, tuple)) else p for p in c.get("pops", [])]
    bad = []
    if c["frames"] != c["expected"]: bad.append(f"frames {c['frames']}/{c['expected']}")
    if c["black"]: bad.append(f"black {c['black'][:3]}")
    if any(float(v) >= 15 for v in pops if isinstance(v, (int, float))): bad.append(f"pops {c['pops'][:3]}")
    if c.get("frozen"): bad.append(f"frozen {c['frozen']}")
    r = subprocess.run([PY, "tools/short_shots.py", ep.name, "0.5"], cwd=GA, capture_output=True, text=True)
    if r.returncode: bad.append("flash shot " + r.stdout.strip()[-160:])
    lu = (ep / "out/loudness.txt").read_text(); i = float(re.search(r"I:\s*(-?[\d.]+)", lu)[1])
    if not -16.0 <= i <= -13.0: bad.append(f"loudness {i}")
    return bad, c
def render(eid):
    ep = GA / "episodes" / eid; (ep / "DONE").unlink(missing_ok=True)
    env = dict(os.environ, PATH="/opt/homebrew/opt/ffmpeg-full/bin:/opt/homebrew/bin:" + os.environ["PATH"])
    t = time.time(); r = subprocess.run(["bash", "tools/finish_ep.sh", eid], cwd=GA, env=env, capture_output=True, text=True)
    if r.returncode: (ep / "EN_FAIL").write_text("finish_ep failed: " + r.stderr[-400:]); log(eid, "RENDER FAILED", r.stderr[-200:]); return False
    bad, c = gate(ep)
    if bad: (ep / "EN_FAIL").write_text("; ".join(bad)); log(eid, "GATE FAILED", bad); return False
    (ep / "EN_RENDERED").touch(); log(eid, f"rendered {time.time()-t:.0f}s", c); return True
def ship(eid):
    ep = GA / "episodes" / eid; env = dict(os.environ)
    if on_instagram(eid):
        git(TX, "fetch", "-q", "--depth", "1", "origin", "media"); git(TX, "reset", "-q", "--hard", "origin/media")
        (TX / "posts_en").mkdir(exist_ok=True); shutil.copy2(ep / "out" / f"{eid}_post.mp4", TX / "posts_en" / f"{eid}_post.mp4")
        git(TX, "add", "-A")
        if git(TX, "status", "--porcelain").strip(): git(TX, "commit", "-qm", f"media en {eid}"); git(TX, "push", "-q", "origin", "HEAD:media")
        where = f"posts_en/{eid}_post.mp4 (YouTube backlog)"
    else:
        r = subprocess.run([PY, "tools/queue_add.py", eid, slot(eid), "--checked"], cwd=GA, env=env, capture_output=True, text=True)
        if r.returncode: raise RuntimeError(r.stdout[-200:] + r.stderr[-300:])
        where = "queue " + r.stdout.strip().splitlines()[-1]
    rel = f"ga/episodes/{eid}"
    git(REPO, "add", "-A", rel, f"ga/tools/build_{eid}.py", f"ga/tools/build_{eid}_hi.py")
    for f in (f"ga/tools/cues_{eid}.py", f"ga/tools/cues_{eid}_hi.py"):
        if (REPO / f).exists(): git(REPO, "add", f)
    git(REPO, "add", "-f", f"{rel}/voice.wav")
    if git(REPO, "diff", "--cached", "--name-only").strip():
        git(REPO, "commit", "-qm", f"{eid} English re-edit (same shots; Dinesh (English) voice, new hook)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>")
        git(REPO, "pull", "-q", "--rebase", "--autostash", "origin", "main"); git(REPO, "push", "-q", "origin", "HEAD:main")
    (ep / "EN_SHIPPED").touch(); log(eid, "shipped ->", where)
def main():
    ids = [a for a in sys.argv[1:] if re.fullmatch(r"s\d{3}", a)]
    hours = float(sys.argv[sys.argv.index("--hours") + 1]) if "--hours" in sys.argv else 8
    end = time.time() + hours * 3600; log("start", ids)
    while time.time() < end:
        todo = [e for e in ids if not any((GA / "episodes" / e / m).exists() for m in ("EN_SHIPPED", "EN_FAIL"))]
        if not todo: break
        ready = [e for e in todo if (GA / "episodes" / e / "EN_VOICED").exists()]
        if not ready: time.sleep(45); continue
        e = ready[0]
        try:
            if (GA / "episodes" / e / "EN_RENDERED").exists() or render(e): ship(e)
        except Exception as x:
            (GA / "episodes" / e / "EN_FAIL").write_text(f"ship error: {x}"); log(e, "SHIP ERROR", x)
    log("stop; shipped:", [e for e in ids if (GA / "episodes" / e / "EN_SHIPPED").exists()],
        "failed:", {e: (GA / "episodes" / e / "EN_FAIL").read_text()[:120] for e in ids if (GA / "episodes" / e / "EN_FAIL").exists()})
if __name__ == "__main__": main()
