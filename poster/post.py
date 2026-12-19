#!/usr/bin/env python3
"""BhagavadGita Chronicles cloud poster (GitHub Actions + Composio SDK).

Modes
  prep     : YouTube upload (private + scheduled publishAt) for every approved+checked
             item whose slot is ahead, and pre-create the Instagram Reel container
             for items due within the next 3 hours (not published yet).
  publish  : at slot time: publish the due Instagram Reel (slot <= now <= slot+3h),
             and make sure the due YouTube video is live (fallbacks).
  all      : prep then publish.
  --dry-run: auth/read checks only (YouTube channel, IG account, Drive metadata) and
             prints what it would do. No upload, no container, no publish, no commit.

Safety
  - an item is touched only if item["approved"] is True and item["checked"] is True
  - posted.json is the log; every state change is committed and pushed immediately
  - before an IG publish, recent IG media are checked for the same caption (no doubles)
  - before a YouTube upload, the uploads playlist is checked for the same title
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import subprocess
import sys
import time
import ssl
import urllib.parse
import urllib.request

# python.org builds of Python on macOS ship without CA certificates: use certifi's bundle (Composio installs it) for every download
try:
    import certifi
    os.environ.setdefault("SSL_CERT_FILE", certifi.where())
    _SSL = ssl.create_default_context(cafile=certifi.where())
except Exception:
    _SSL = ssl.create_default_context()

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUEUE = os.path.join(ROOT, "queue", "queue.json")
POSTED = os.path.join(ROOT, "queue", "posted.json")

# ---- Mac mode (set by poster/mac/mac_run.sh): state lives in a tiny local folder, the queue is read from GitHub,
# ---- the video is streamed from the 'media' branch into Composio storage IN MEMORY (nothing is written to disk).
STATE_DIR = os.environ.get("GITA_STATE_DIR")
REPO_RAW = os.environ.get("GITA_REPO_RAW", "https://raw.githubusercontent.com/okdineshh-creator/gita-automation")
MEDIA_BASE = os.environ.get("GITA_MEDIA_BASE", REPO_RAW + "/media/")
PLATFORMS = {p.strip() for p in os.environ.get("POST_PLATFORMS", "youtube,instagram").split(",") if p.strip()}
if STATE_DIR:
    os.makedirs(STATE_DIR, exist_ok=True)
    POSTED = os.path.join(STATE_DIR, "posted.json")

IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
UTC = dt.timezone.utc

# Composio connected accounts (word ids as shown by the Composio MCP) and identity checks
ACCOUNTS = {
    "youtube": os.environ.get("CA_YOUTUBE", "youtube_buriti-kayo"),
    "instagram": os.environ.get("CA_INSTAGRAM", "instagram_kruman-lane"),
    "googledrive": os.environ.get("CA_DRIVE", "googledrive_gail-lusory"),
}
EXPECT_YT_CHANNEL_ID = "UCs1Nq_I62sP3B7MsMzjUE7A"
EXPECT_YT_TITLE = "BhagavadGita Chronicles"
IG_USER_ID = "28691924473843088"
EXPECT_DRIVE_EMAIL = "okdineshh@gmail.com"
YT_UPLOADS_PLAYLIST = "UU" + EXPECT_YT_CHANNEL_ID[2:]
YT_API = "https://www.googleapis.com/youtube/v3"

LATE_WINDOW = dt.timedelta(hours=float(os.environ.get("GITA_LATE_HOURS", "3")))  # publish only if slot <= now <= slot + window
YT_MIN_LEAD = dt.timedelta(minutes=10)   # publishAt must be at least this far ahead
YT_HORIZON = dt.timedelta(hours=48)      # pre-upload items whose slot is within 48h
IG_PREP_HORIZON = dt.timedelta(hours=3)  # create IG container up to 3h before slot (containers expire in 24h)


def log(*a):
    print(dt.datetime.now(IST).strftime("%H:%M:%S IST"), *a, flush=True)


# ---------------------------------------------------------------- state files
def load(path):
    if path.startswith("http"):
        req = urllib.request.Request(path + ("&" if "?" in path else "?") + f"t={int(time.time())}", headers={"User-Agent": "gita-poster"})
        with urllib.request.urlopen(req, timeout=60, context=_SSL) as r:
            return json.loads(r.read().decode("utf-8"))
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_posted(posted):
    with open(POSTED, "w", encoding="utf-8") as f:
        json.dump(posted, f, indent=2, ensure_ascii=False)
        f.write("\n")


def git_commit(msg, dry):
    if dry or os.environ.get("NO_COMMIT") == "1":
        return
    subprocess.run(["git", "add", "queue/posted.json"], cwd=ROOT, check=True)
    if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ROOT).returncode == 0:
        return
    subprocess.run(["git", "commit", "-q", "-m", msg], cwd=ROOT, check=True)
    for attempt in range(5):
        if subprocess.run(["git", "push", "-q"], cwd=ROOT).returncode == 0:
            return
        subprocess.run(["git", "pull", "-q", "--rebase"], cwd=ROOT)
        time.sleep(2 + attempt * 3)
    raise RuntimeError("git push failed 5 times; posted.json NOT saved remotely")


def rec(posted, item_id):
    for r in posted:
        if r.get("id") == item_id:
            return r
    r = {"id": item_id}
    posted.append(r)
    return r


def slot_utc(item):
    s = dt.datetime.fromisoformat(item["slot_ist"])
    if s.tzinfo is None:
        s = s.replace(tzinfo=IST)
    return s.astimezone(UTC)


def eligible(item):
    return item.get("approved") is True and item.get("checked") is True and bool(item.get("drive_file_id") or item.get("media_path"))


def validate(item):
    errs = []
    t = item.get("yt_title", "")
    if not t or len(t) > 100:
        errs.append("yt_title must be 1-100 chars")
    if "<" in t or ">" in t or "<" in item.get("yt_description", "") or ">" in item.get("yt_description", ""):
        errs.append("YouTube rejects < or > in title/description")
    if len(item.get("yt_description", "")) > 5000:
        errs.append("yt_description > 5000 chars")
    if sum(len(x) + 1 for x in item.get("yt_tags", [])) > 480:
        errs.append("yt_tags total too long (>480 chars)")
    if len(item.get("ig_caption", "")) > 2200:
        errs.append("ig_caption > 2200 chars")
    try:
        slot_utc(item)
    except Exception:
        errs.append("bad slot_ist (want 2026-12-08T07:30)")
    return errs


# ---------------------------------------------------------------- Composio
class Engine:
    def __init__(self, dry):
        from composio import Composio
        if not os.environ.get("COMPOSIO_API_KEY"):
            sys.exit("COMPOSIO_API_KEY secret is missing (repo Settings > Secrets > Actions)")
        self.c = Composio()  # reads COMPOSIO_API_KEY; auto file upload/download stays OFF (we pass s3keys)
        self.dry = dry
        self.ca = {}

    def resolve(self, toolkit):
        if toolkit in self.ca:
            return self.ca[toolkit]
        want = ACCOUNTS[toolkit]
        seen, cursor = [], None
        while True:
            kw = {"toolkit_slugs": [toolkit], "statuses": ["ACTIVE"], "limit": 100}
            if cursor:
                kw["cursor"] = cursor
            resp = self.c.connected_accounts.list(**kw)
            for it in resp.items:
                wid = getattr(it, "word_id", None) or (getattr(it, "model_extra", None) or {}).get("word_id")
                seen.append(f"{wid}|{it.id}")
                if want in (wid, it.id, getattr(it, "alias", None)):
                    self.ca[toolkit] = (it.id, it.user_id)
                    return self.ca[toolkit]
            cursor = getattr(resp, "next_cursor", None)
            if not cursor:
                break
        raise RuntimeError(f"{toolkit}: connected account '{want}' not visible to this API key. Seen: {seen}. "
                           "The API key must belong to the Composio project that owns the MCP connections.")

    def run(self, toolkit, slug, args):
        ca_id, user_id = self.resolve(toolkit)
        r = self.c.tools.execute(slug, args, connected_account_id=ca_id, user_id=user_id,
                                 dangerously_skip_version_check=True)
        if not r.get("successful"):
            raise RuntimeError(f"{slug} failed: {r.get('error')} | {json.dumps(r.get('data'))[:600]}")
        return r.get("data") or {}

    def yt_proxy(self, method, path, params=None, body=None):
        ca_id, user_id = self.resolve("youtube")
        p = [{"name": k, "value": str(v), "type": "query"} for k, v in (params or {}).items()]
        r = self.c.tools.proxy(endpoint=YT_API + path, method=method, body=body,
                               connected_account_id=ca_id, parameters=p)
        status = getattr(r, "status", None)
        data = getattr(r, "data", None)
        return status, data

    # -------- reads
    def check_youtube(self):
        d = self.run("youtube", "YOUTUBE_LIST_CHANNELS", {"mine": True, "part": "snippet"})
        items = d.get("items") or (d.get("response_data") or {}).get("items") or []
        ch = [(i.get("id"), i.get("snippet", {}).get("title")) for i in items]
        log("YouTube channel(s):", ch)
        if not any(cid == EXPECT_YT_CHANNEL_ID for cid, _ in ch):
            raise RuntimeError(f"YouTube account is not {EXPECT_YT_TITLE} ({EXPECT_YT_CHANNEL_ID})")

    def check_instagram(self):
        d = self.run("instagram", "INSTAGRAM_GET_USER_INFO", {"ig_user_id": "me", "fields": "id,username,account_type"})
        log("Instagram:", d.get("id"), d.get("username"), d.get("account_type"))
        if str(d.get("id")) != IG_USER_ID:
            raise RuntimeError(f"Instagram account mismatch: {d.get('id')}")

    def drive_meta(self, file_id):
        return self.run("googledrive", "GOOGLEDRIVE_GET_FILE_METADATA",
                        {"fileId": file_id, "fields": "id,name,mimeType,size,md5Checksum,owners(emailAddress),trashed"})

    def check_drive(self, queue):
        ids = [i["drive_file_id"] for i in queue if i.get("drive_file_id")]
        if ids:
            for fid in ids[:6]:
                m = self.drive_meta(fid)
                log("Drive file:", fid, m.get("name"), m.get("mimeType"), m.get("size"),
                    [o.get("emailAddress") for o in m.get("owners", [])], "trashed" if m.get("trashed") else "")
        else:
            d = self.run("googledrive", "GOOGLEDRIVE_FIND_FILE",
                         {"q": "mimeType contains 'video/' and trashed = false", "pageSize": 1})
            files = d.get("files") or []
            log("Drive reachable; newest video sample:", [(f.get("id"), f.get("name")) for f in files[:1]])

    # -------- file staging
    def stage_media(self, item, toolkit, tool):
        """Stream the finished Short from the GitHub 'media' branch into Composio storage, IN MEMORY (no file on disk)."""
        cache = self.__dict__.setdefault("_mem", {})
        data = cache.get(item["id"])
        if data is None:
            req = urllib.request.Request(MEDIA_BASE + item["media_path"], headers={"User-Agent": "gita-poster"})
            with urllib.request.urlopen(req, timeout=300, context=_SSL) as resp:
                data = resp.read()
            if len(data) < 100_000:
                raise RuntimeError(f"media file for {item['id']} looks too small ({len(data)} bytes)")
            if item.get("sha256") and hashlib.sha256(data).hexdigest().lower() != item["sha256"].lower():
                raise RuntimeError(f"sha256 mismatch for {item['id']}")
            cache.clear()
            cache[item["id"]] = data
        from composio.core.models import _files as F
        name = f"{item['id']}.mp4"
        key = F._upload_bytes_to_s3(client=self.c._client, filename=name, content=data, mimetype="video/mp4", tool=tool, toolkit=toolkit)
        return {"name": name, "mimetype": "video/mp4", "s3key": key}

    def stage(self, item, toolkit="youtube", tool="YOUTUBE_UPLOAD_VIDEO"):
        """Drive file (old path) or media branch (new path); returns {name,mimetype,s3key}."""
        if not item.get("drive_file_id"):
            return self.stage_media(item, toolkit, tool)
        d = self.run("googledrive", "GOOGLEDRIVE_DOWNLOAD_FILE", {"fileId": item["drive_file_id"]})
        fc = d.get("downloaded_file_content") or {}
        url = fc.get("s3url")
        if not url:
            raise RuntimeError(f"Drive download gave no s3url: {json.dumps(d)[:400]}")
        if item.get("sha256"):
            h = hashlib.sha256()
            with urllib.request.urlopen(url, timeout=300, context=_SSL) as resp:
                for chunk in iter(lambda: resp.read(1 << 20), b""):
                    h.update(chunk)
            if h.hexdigest().lower() != item["sha256"].lower():
                raise RuntimeError(f"sha256 mismatch for {item['id']}: got {h.hexdigest()}")
            log("sha256 ok", item["id"])
        s3key = urllib.parse.urlparse(url).path.lstrip("/")
        return {"name": f"{item['id']}.mp4", "mimetype": "video/mp4", "s3key": s3key}


def find_id(obj, kind=None):
    """Find a YouTube video id anywhere in a nested response."""
    if isinstance(obj, dict):
        if obj.get("kind") == "youtube#video" and isinstance(obj.get("id"), str):
            return obj["id"]
        for k in ("id", "video_id", "videoId"):
            v = obj.get(k)
            if isinstance(v, str) and len(v) == 11:
                return v
        for v in obj.values():
            r = find_id(v)
            if r:
                return r
    elif isinstance(obj, list):
        for v in obj:
            r = find_id(v)
            if r:
                return r
    return None


# ---------------------------------------------------------------- YouTube
def yt_existing_by_title(eng, title):
    st, data = eng.yt_proxy("GET", "/playlistItems", {"part": "snippet,status", "playlistId": YT_UPLOADS_PLAYLIST, "maxResults": 25})
    if st != 200 or not isinstance(data, dict):
        return None
    for it in data.get("items", []):
        if it.get("snippet", {}).get("title", "").strip() == title.strip():
            return it["snippet"]["resourceId"]["videoId"]
    return None


def yt_set_status(eng, vid, privacy, publish_at=None):
    status = {"privacyStatus": privacy, "selfDeclaredMadeForKids": False,
              "embeddable": True, "license": "youtube", "publicStatsViewable": True}
    if publish_at:
        status["publishAt"] = publish_at
    st, data = eng.yt_proxy("PUT", "/videos", {"part": "status"}, {"id": vid, "status": status})
    if st != 200:
        raise RuntimeError(f"videos.update {st}: {json.dumps(data)[:400]}")
    return data


def yt_upload(eng, item, privacy):
    f = eng.stage(item, "youtube", "YOUTUBE_UPLOAD_VIDEO")
    d = eng.run("youtube", "YOUTUBE_UPLOAD_VIDEO", {
        "title": item["yt_title"], "description": item.get("yt_description", ""),
        "tags": item.get("yt_tags", []), "categoryId": str(item.get("yt_category", "27")),
        "privacyStatus": privacy, "videoFilePath": f})
    vid = find_id(d)
    if not vid:
        raise RuntimeError(f"upload returned no video id: {json.dumps(d)[:500]}")
    return vid


def do_youtube_prep(eng, item, r, now, dry):
    y = r.get("youtube", {})
    if y.get("video_id") and y.get("state") in ("scheduled", "public", "private_unscheduled", "found_existing"):
        return
    slot = slot_utc(item)
    publish_at = slot.strftime("%Y-%m-%dT%H:%M:%SZ")
    if slot - now < YT_MIN_LEAD:
        return  # too close / past: handled by publish mode
    y = r.setdefault("youtube", {})
    if dry:
        log(f"[dry] would upload {item['id']} PRIVATE to YouTube, publishAt {publish_at}")
        return
    existing = yt_existing_by_title(eng, item["yt_title"])
    if existing:
        log("YouTube already has a video with this title:", existing, "- recording, not re-uploading")
        y.update(video_id=existing, state="found_existing", at=now.isoformat())
        return
    vid = yt_upload(eng, item, "private")
    y.update(video_id=vid, url=f"https://youtu.be/{vid}", state="uploaded_private", uploaded_at=now.isoformat())
    try:
        yt_set_status(eng, vid, "private", publish_at)
        y.update(state="scheduled", publish_at=publish_at)
        log("YouTube scheduled", item["id"], vid, publish_at)
    except Exception as e:
        y.update(state="private_unscheduled", schedule_error=str(e)[:300])
        log("WARN could not set publishAt; will go public at slot:", e)


def do_youtube_publish(eng, item, r, now, dry):
    y = r.setdefault("youtube", {})
    slot = slot_utc(item)
    if y.get("state") in ("scheduled", "public", "found_existing", "public_failed"):
        if y.get("state") == "scheduled" and now >= slot:
            y["state"] = "public"  # YouTube flips it itself at publishAt
        return
    if dry:
        log(f"[dry] would make YouTube {item['id']} public now (slot {item['slot_ist']})")
        return
    if y.get("video_id") and y.get("state") in ("private_unscheduled", "uploaded_private"):
        try:
            yt_set_status(eng, y["video_id"], "public")
            y.update(state="public", public_at=now.isoformat())
            log("YouTube made public", y["video_id"])
            return
        except Exception as e:
            log("WARN cannot flip to public, uploading a public copy:", e)
    existing = yt_existing_by_title(eng, item["yt_title"]) if not y.get("video_id") else None
    if existing:
        y.update(video_id=existing, state="found_existing")
        return
    try:
        vid = yt_upload(eng, item, "public")
        y.update(video_id=vid, url=f"https://youtu.be/{vid}", state="public", public_at=now.isoformat())
        log("YouTube uploaded public", vid)
    except Exception as e:
        y.update(state="public_failed", error=str(e)[:300])
        raise


# ---------------------------------------------------------------- Instagram
def ig_recent_dupe(eng, caption, since):
    try:
        d = eng.run("instagram", "INSTAGRAM_GET_IG_USER_MEDIA",
                    {"ig_user_id": IG_USER_ID, "fields": "id,caption,permalink,timestamp", "limit": 10})
    except Exception as e:
        log("WARN IG recent-media check failed:", e)
        return None
    head = (caption or "").strip()[:80]
    for m in d.get("data", []) or []:
        ts = m.get("timestamp", "")
        try:
            t = dt.datetime.strptime(ts, "%Y-%m-%dT%H:%M:%S%z")
        except Exception:
            continue
        if t >= since and head and (m.get("caption") or "").strip()[:80] == head:
            return m
    return None


def ig_container(eng, item):
    f = eng.stage(item, "instagram", "INSTAGRAM_POST_IG_USER_MEDIA")
    d = eng.run("instagram", "INSTAGRAM_POST_IG_USER_MEDIA", {
        "ig_user_id": IG_USER_ID, "media_type": "REELS", "share_to_feed": True,
        "video_file": f, "caption": item.get("ig_caption", "")})
    cid = d.get("id") or d.get("creation_id")
    if not cid:
        raise RuntimeError(f"no container id: {json.dumps(d)[:300]}")
    return str(cid)


def do_instagram_prep(eng, item, r, now, dry):
    g = r.get("instagram", {})
    if g.get("state") in ("published", "container_ready"):
        return
    slot = slot_utc(item)
    if not (dt.timedelta(0) < slot - now <= IG_PREP_HORIZON):
        return
    g = r.setdefault("instagram", {})
    if dry:
        log(f"[dry] would pre-create IG Reel container for {item['id']} (not published)")
        return
    cid = ig_container(eng, item)
    g.update(state="container_ready", creation_id=cid, container_at=now.isoformat())
    log("IG container ready", item["id"], cid)


def do_instagram_publish(eng, item, r, now, dry):
    g = r.setdefault("instagram", {})
    if g.get("state") == "published":
        return
    slot = slot_utc(item)
    if dry:
        log(f"[dry] would publish IG Reel {item['id']} now (slot {item['slot_ist']})")
        return
    dupe = ig_recent_dupe(eng, item.get("ig_caption", ""), slot - dt.timedelta(hours=1))
    if dupe:
        g.update(state="published", media_id=dupe.get("id"), permalink=dupe.get("permalink"), note="found existing")
        log("IG already posted (found by caption):", dupe.get("permalink"))
        return
    cid = g.get("creation_id")
    fresh = False
    if not cid:
        cid, fresh = ig_container(eng, item), True
    try:
        d = eng.run("instagram", "INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH",
                    {"ig_user_id": IG_USER_ID, "creation_id": cid, "max_wait_seconds": 200})
    except Exception as e:
        if fresh:
            raise
        log("WARN stored container failed, making a fresh one:", e)
        cid = ig_container(eng, item)
        d = eng.run("instagram", "INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH",
                    {"ig_user_id": IG_USER_ID, "creation_id": cid, "max_wait_seconds": 200})
    mid = str(d.get("id") or "")
    g.update(state="published", media_id=mid, published_at=dt.datetime.now(UTC).isoformat())
    try:
        m = eng.run("instagram", "INSTAGRAM_GET_IG_MEDIA", {"ig_media_id": mid, "fields": "id,permalink,timestamp"})
        g["permalink"] = m.get("permalink")
    except Exception as e:
        log("WARN permalink lookup failed:", e)
    log("IG published", item["id"], g.get("permalink") or mid)


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["prep", "publish", "all"])
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--now", help="override current time (ISO, for tests)")
    a = ap.parse_args()
    dry = a.dry_run
    now = dt.datetime.fromisoformat(a.now).astimezone(UTC) if a.now else dt.datetime.now(UTC)

    if STATE_DIR:
        queue = load(REPO_RAW + "/main/queue/queue.json")
        posted = load(POSTED)
        have = {p.get("id") for p in posted}
        try:  # ids already posted by hand or by another poster are never touched again
            for p in load(REPO_RAW + "/main/queue/posted.json"):
                if p.get("id") not in have and p.get("status") == "posted":
                    posted.append({"id": p["id"], "status": "posted", "youtube": {"state": "public"}, "instagram": {"state": "published"}, "from": "repo"})
        except Exception as e:
            log("WARN could not read repo posted.json:", e)
    else:
        queue, posted = load(QUEUE), load(POSTED)
    log(f"mode={a.mode} dry={dry} now={now.astimezone(IST):%Y-%m-%d %H:%M} IST, queue={len(queue)} items")

    eng = Engine(dry)
    if dry:
        if "youtube" in PLATFORMS:
            eng.check_youtube()
        if "instagram" in PLATFORMS:
            eng.check_instagram()
        if any(i.get("drive_file_id") for i in queue):
            eng.check_drive(queue)

    failures = 0
    for item in sorted(queue, key=lambda i: i.get("slot_ist", "")):
        iid = item.get("id")
        if not iid or not eligible(item):
            continue
        errs = validate(item)
        if errs:
            log("SKIP", iid, errs)
            continue
        slot = slot_utc(item)
        if slot > now + YT_HORIZON or now - slot > LATE_WINDOW:
            continue  # too far ahead, or missed window (never post stale)
        r = next((p for p in posted if p.get("id") == iid), None)
        if r is not None and r.get("status") == "posted":
            continue  # done (by hand or earlier)
        if r is None:
            r = {"id": iid, "slot_ist": item["slot_ist"]}
        due = slot <= now <= slot + LATE_WINDOW
        steps = []
        if a.mode in ("prep", "all"):
            steps += [("yt-prep", do_youtube_prep), ("ig-prep", do_instagram_prep)]
        if a.mode in ("publish", "all") and due:
            steps += [("ig-publish", do_instagram_publish), ("yt-publish", do_youtube_publish)]
        steps = [(n, f) for n, f in steps if n.split("-")[0] == "yt" and "youtube" in PLATFORMS or n.split("-")[0] == "ig" and "instagram" in PLATFORMS]
        for name, fn in steps:
            before = json.dumps(r, sort_keys=True)
            try:
                fn(eng, item, r, now, dry)
            except Exception as e:
                failures += 1
                log(f"ERROR {name} {iid}: {e}")
            if not dry and json.dumps(r, sort_keys=True) != before:
                if not any(p is r for p in posted):
                    posted.append(r)
                save_posted(posted)
                git_commit(f"poster: {name} {iid}", dry)
    log("done, failures:", failures)
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
