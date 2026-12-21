#!/usr/bin/env python3
"""Mac poster using Dinesh's OWN Google sign-in (~/.gita_yt/token.json, own daily quota). No Composio, no AI tokens.
Run every 5 minutes by mac_run.sh. Every approved+checked queue item is uploaded PRIVATE with publishAt, so YouTube
itself publishes it: the Mac only has to be awake for a few minutes at any time before the slot.
Safety: never uploads a title already on the channel; never uses a slot that already has a scheduled video
(moves to the next free slot instead); checks sha256; checks the channel. usage: yt_own.py [--dry-run]"""
import datetime as dt, hashlib, json, os, sys
from pathlib import Path
import requests
RAW = "https://raw.githubusercontent.com/okdineshh-creator/gita-automation"
CHANNEL = "UCs1Nq_I62sP3B7MsMzjUE7A"; API = "https://www.googleapis.com/youtube/v3/"
SLOTS = ["07:30", "13:00", "17:30", "20:00"]
IST = dt.timezone(dt.timedelta(hours=5, minutes=30)); UTC = dt.timezone.utc
STATE = Path(os.environ.get("GITA_STATE_DIR", Path.home() / ".gita-poster/state")) / "yt_own.json"
DRY = "--dry-run" in sys.argv
now = dt.datetime.now(IST)
def log(*a): print(dt.datetime.now(IST).strftime("%d %b %H:%M:%S IST"), *a, flush=True)
def raw(p):
    r = requests.get(f"{RAW}/{p}", params={"t": int(now.timestamp())}, timeout=60); r.raise_for_status(); return r.json()
def norm(s): return " ".join(s.lower().split()).rstrip(".!? ")
def slot_of(s): return dt.datetime.fromisoformat(s).replace(tzinfo=IST)
def save(st):
    STATE.parent.mkdir(parents=True, exist_ok=True); t = STATE.with_suffix(".tmp"); t.write_text(json.dumps(st, indent=1)); t.replace(STATE)
def token():
    o = json.loads((Path.home() / ".gita_yt/token.json").read_text())
    r = requests.post("https://oauth2.googleapis.com/token", timeout=30, data={"client_id": o["client_id"], "client_secret": o["client_secret"],
                      "refresh_token": o["refresh_token"], "grant_type": "refresh_token"})
    if r.status_code != 200: sys.exit(f"STOP: YouTube sign-in refused ({r.json().get('error')}). Dinesh must sign in again.")
    return {"Authorization": "Bearer " + r.json()["access_token"]}
def get(h, ep, **p):
    r = requests.get(API + ep, headers=h, params=p, timeout=60)
    if r.status_code != 200: sys.exit(f"STOP: YouTube {ep} {r.status_code}: {r.text[:200]}")
    return r.json()
def channel(h):
    """titles already on the channel, and slots that already have a video"""
    if CHANNEL not in [c["id"] for c in get(h, "channels", part="id", mine="true").get("items", [])]: sys.exit("STOP: signed in to the wrong channel")
    ids = [i["snippet"]["resourceId"]["videoId"] for i in get(h, "playlistItems", part="snippet", playlistId="UU" + CHANNEL[2:], maxResults=50).get("items", [])]
    titles, taken = {}, set()
    for v in (get(h, "videos", part="snippet,status", id=",".join(ids)).get("items", []) if ids else []):
        titles[norm(v["snippet"]["title"])] = v["id"]
        if v["status"].get("publishAt"): taken.add(dt.datetime.fromisoformat(v["status"]["publishAt"].replace("Z", "+00:00")).astimezone(IST))
    return titles, taken
def free_slot(want, taken):
    lead = now + dt.timedelta(minutes=20)
    if want >= lead and want not in taken: return want
    for d in range(60):
        for s in SLOTS:
            t = dt.datetime.combine(now.date() + dt.timedelta(days=d), dt.time.fromisoformat(s), IST)
            if t >= lead and t >= min(want, t) and t not in taken: return t
    sys.exit("STOP: no free slot")
def upload(h, it, slot):
    r = requests.get(f"{RAW}/media/{it['media_path']}", timeout=600); r.raise_for_status(); data = r.content   # in memory, nothing stays on disk
    if it.get("sha256") and hashlib.sha256(data).hexdigest() != it["sha256"]: raise RuntimeError("sha256 mismatch")
    body = {"snippet": {"title": it["yt_title"][:100], "description": it["yt_description"][:4900], "tags": it.get("yt_tags", []), "categoryId": "27"},
            "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "publishAt": slot.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%S.000Z")}}
    r = requests.post("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status", json=body, timeout=60,
                      headers={**h, "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(len(data))})
    if r.status_code != 200: raise RuntimeError(f"start {r.status_code} {r.text[:200]}")
    r = requests.put(r.headers["Location"], headers={**h, "Content-Type": "video/mp4"}, data=data, timeout=1800)
    if r.status_code not in (200, 201): raise RuntimeError(f"upload {r.status_code} {r.text[:200]}")
    return r.json()["id"]
def main():
    st = json.loads(STATE.read_text()) if STATE.exists() else {}
    posted = raw("main/queue/posted.json")
    gone = {p["id"] for p in posted if p.get("yt_id") or p.get("status") == "posted" or (p.get("youtube") or {}).get("video_id")}
    todo = [q for q in raw("main/queue/queue.json") if q.get("approved") and q.get("checked") and q["id"] not in gone
            and not st.get(q["id"], {}).get("video_id") and slot_of(q["slot_ist"]) > now - dt.timedelta(hours=36)
            and st.get(q["id"], {}).get("retry_after", "") <= now.isoformat()]
    if not todo: log("nothing to upload"); return
    h = token(); titles, taken = channel(h)
    for it in sorted(todo, key=lambda q: q["slot_ist"]):
        eid = it["id"]
        if norm(it["yt_title"]) in titles:
            log(eid, "already on the channel:", titles[norm(it["yt_title"])], "- not uploading again")
            if not DRY: st[eid] = {"video_id": titles[norm(it["yt_title"])], "state": "found_existing"}; save(st)
            continue
        slot = free_slot(slot_of(it["slot_ist"]), taken); taken.add(slot)
        if slot != slot_of(it["slot_ist"]): log(eid, "slot", it["slot_ist"], "is taken or past, using", slot.strftime("%Y-%m-%dT%H:%M"))
        if DRY: log("[dry] would schedule", eid, slot.strftime("%d %b %H:%M"), "|", it["yt_title"]); continue
        try:
            vid = upload(h, it, slot); st[eid] = {"video_id": vid, "slot_ist": slot.strftime("%Y-%m-%dT%H:%M"), "state": "scheduled"}; save(st)
            v = (get(h, "videos", part="status", id=vid).get("items") or [{}])[0].get("status", {})
            log("SCHEDULED", eid, vid, slot.strftime("%d %b %H:%M IST"), "| privacy", v.get("privacyStatus"), "| publishAt", v.get("publishAt"))
        except Exception as e:
            n = st.get(eid, {}).get("fails", 0) + 1; log("ERROR", eid, str(e)[:300], f"(try {n}, next in 30 min)")
            st[eid] = {"fails": n, "retry_after": (now + dt.timedelta(minutes=30)).isoformat()}; save(st)
if __name__ == "__main__": main()
