#!/usr/bin/env python3
"""YouTube poster for BhagavadGita Chronicles using Dinesh's own Google key (no browser, no Claude clicks).

Uploads queue items that have no real YouTube id yet and schedules them on YouTube itself
(private + publishAt = the queue slot), then records the id in queue/posted.json.

  python poster/yt_api.py plan                 what would be uploaded now (no network)
  python poster/yt_api.py auth-url             print the Google consent link (needs the client secret file)
  python poster/yt_api.py exchange CODE        turn the code from the consent redirect into a refresh token
  python poster/yt_api.py run [--max N] [--hours H] [--only sNNN,...]
  python poster/yt_api.py check                confirm past scheduled API uploads really went public

Secrets live outside git: GITA_YT_OAUTH (default poster/.yt_oauth.json) holds
{"client_id","client_secret","refresh_token"}; GITA_YT_CLIENT (default poster/.yt_client_secret.json)
is the JSON downloaded from Google Cloud. Never print or commit either.
"""
import datetime as dt
import json
import os
import pathlib
import subprocess
import sys
import urllib.parse

import requests

ROOT = pathlib.Path(__file__).resolve().parent.parent
OAUTH = pathlib.Path(os.environ.get("GITA_YT_OAUTH", ROOT / "poster/.yt_oauth.json"))
CLIENT = pathlib.Path(os.environ.get("GITA_YT_CLIENT", ROOT / "poster/.yt_client_secret.json"))
REPO = "okdineshh-creator/gita-automation"
CHANNEL = "UCs1Nq_I62sP3B7MsMzjUE7A"
REDIRECT = "http://127.0.0.1:8765/"
SCOPES = "https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.readonly"
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
PLACEHOLDERS = (None, "", "YT_PENDING_OWN_PROJECT", "MANUAL_BY_DINESH")
FIRST_NATIVE_ENGLISH = 33  # s033 onward are built in English; earlier ids need EN_RENDERED


def load(name):
    return json.loads((ROOT / "queue" / name).read_text(encoding="utf-8"))


def is_english(eid):
    return int(eid[1:]) >= FIRST_NATIVE_ENGLISH or (ROOT / f"ga/episodes/{eid}/EN_RENDERED").exists()


def todo(hours=36.0, only=None):
    now = dt.datetime.now(IST)
    posted = {r["id"]: r for r in load("posted.json")}
    out = []
    for it in sorted(load("queue.json"), key=lambda i: i["slot_ist"]):
        eid = it["id"]
        if only and eid not in only:
            continue
        if not (it.get("approved") and it.get("checked")) or not is_english(eid):
            continue
        if (posted.get(eid, {}).get("youtube") or {}).get("video_id") not in PLACEHOLDERS:
            continue
        slot = dt.datetime.fromisoformat(it["slot_ist"]).replace(tzinfo=IST)
        if only or (now - dt.timedelta(hours=30) <= slot <= now + dt.timedelta(hours=hours)):
            out.append((it, slot))
    return out


def client():
    c = json.loads(CLIENT.read_text())
    c = c.get("installed") or c.get("web") or c
    return c["client_id"], c["client_secret"]


def access_token():
    o = json.loads(OAUTH.read_text())
    r = requests.post("https://oauth2.googleapis.com/token", timeout=30, data={
        "client_id": o["client_id"], "client_secret": o["client_secret"],
        "refresh_token": o["refresh_token"], "grant_type": "refresh_token"})
    if r.status_code != 200:
        sys.exit(f"STOP: Google refused the refresh token ({r.status_code} {r.json().get('error')}). Dinesh must sign in again.")
    return r.json()["access_token"]


def media_file(path, dest):
    url = subprocess.run(["gh", "api", f"repos/{REPO}/contents/{path}?ref=media", "--jq", ".download_url"],
                         capture_output=True, text=True, check=True).stdout.strip()
    with requests.get(url, stream=True, timeout=600) as r:
        r.raise_for_status()
        with open(dest, "wb") as f:
            for chunk in r.iter_content(1 << 20):
                f.write(chunk)
    size = os.path.getsize(dest)
    if size < 1_000_000:
        sys.exit(f"STOP: {path} downloaded as {size} bytes")
    return size


def upload(tok, it, slot, path):
    late = slot <= dt.datetime.now(IST) + dt.timedelta(minutes=10)
    status = {"privacyStatus": "public" if late else "private", "selfDeclaredMadeForKids": False}
    if not late:
        status["publishAt"] = slot.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    body = {"snippet": {"title": it["yt_title"][:100], "description": it["yt_description"][:4900],
                        "tags": it.get("yt_tags", []), "categoryId": "27"}, "status": status}
    h = {"Authorization": f"Bearer {tok}"}
    size = os.path.getsize(path)
    r = requests.post("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
                      headers={**h, "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)},
                      json=body, timeout=60)
    if r.status_code != 200:
        return None, f"{r.status_code} {r.text[:300]}"
    with open(path, "rb") as f:
        r = requests.put(r.headers["Location"], headers={**h, "Content-Type": "video/mp4"}, data=f, timeout=1800)
    if r.status_code not in (200, 201):
        return None, f"{r.status_code} {r.text[:300]}"
    return r.json(), ("public now (slot already passed)" if late else "scheduled")


def statuses(tok, ids):
    r = requests.get("https://www.googleapis.com/youtube/v3/videos", timeout=30, headers={"Authorization": f"Bearer {tok}"},
                     params={"part": "snippet,status", "id": ",".join(ids)})
    r.raise_for_status()
    return {v["id"]: v for v in r.json().get("items", [])}


def record(results):
    subprocess.run(["git", "-C", str(ROOT), "pull", "-q", "--rebase", "--autostash"], check=False)
    p = ROOT / "queue/posted.json"
    posted = json.loads(p.read_text(encoding="utf-8"))
    by = {r["id"]: r for r in posted}
    for eid, y, slot in results:
        r = by.get(eid)
        if r is None:
            r = {"id": eid, "slot_ist": slot, "status": "partial", "notes": []}
            posted.append(r)
        r["youtube"] = y
        r.setdefault("notes", []).append("YouTube: uploaded by poster/yt_api.py (own Google key); slot posters must not upload this id to YouTube")
        r["status"] = "posted" if (r.get("instagram") or {}).get("media_id") else "partial"
    p.write_text(json.dumps(posted, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    ids = " ".join(e for e, _, _ in results)
    subprocess.run(["git", "-C", str(ROOT), "add", "queue/posted.json"], check=True)
    subprocess.run(["git", "-C", str(ROOT), "commit", "-q", "-m", f"YouTube (own key): {ids}"], check=True)
    for _ in range(3):
        if subprocess.run(["git", "-C", str(ROOT), "push", "-q", "origin", "HEAD:main"]).returncode == 0:
            return
        subprocess.run(["git", "-C", str(ROOT), "pull", "-q", "--rebase", "--autostash"], check=False)
    print("WARNING: could not push queue/posted.json")


def main():
    a = sys.argv[1:]
    cmd = a[0] if a else "plan"
    opt = lambda k, d: a[a.index(k) + 1] if k in a else d
    only = set(opt("--only", "").split(",")) - {""}
    if cmd == "auth-url":
        cid, _ = client()
        q = {"client_id": cid, "redirect_uri": REDIRECT, "response_type": "code", "scope": SCOPES,
             "access_type": "offline", "prompt": "consent", "login_hint": "studio.dineshsalunke@gmail.com"}
        print("https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode(q))
    elif cmd == "exchange":
        cid, sec = client()
        r = requests.post("https://oauth2.googleapis.com/token", timeout=30, data={
            "code": a[1], "client_id": cid, "client_secret": sec, "redirect_uri": REDIRECT, "grant_type": "authorization_code"})
        j = r.json()
        if "refresh_token" not in j:
            sys.exit(f"STOP: no refresh token ({r.status_code} {j.get('error')}: {j.get('error_description')})")
        OAUTH.write_text(json.dumps({"client_id": cid, "client_secret": sec, "refresh_token": j["refresh_token"]}))
        os.chmod(OAUTH, 0o600)
        me = requests.get("https://www.googleapis.com/youtube/v3/channels", timeout=30, params={"part": "snippet", "mine": "true"},
                          headers={"Authorization": f"Bearer {j['access_token']}"}).json()
        ch = [(c["id"], c["snippet"]["title"]) for c in me.get("items", [])]
        print("token saved; channel:", ch, "OK" if any(c[0] == CHANNEL for c in ch) else "WRONG CHANNEL - do not upload")
    elif cmd == "plan":
        for it, slot in todo(float(opt("--hours", 36)), only):
            print(it["id"], slot.strftime("%d %b %H:%M"), "|", it["yt_title"])
    elif cmd == "check":
        tok = access_token()
        mine = {r["id"]: r["youtube"] for r in load("posted.json")
                if "yt_api" in str((r.get("youtube") or {}).get("via", "")) and (r["youtube"].get("scheduled_public_ist") or "") < dt.datetime.now(IST).strftime("%Y-%m-%dT%H:%M")}
        st = statuses(tok, [y["video_id"] for y in list(mine.values())[-20:]]) if mine else {}
        bad = [(e, y["video_id"]) for e, y in list(mine.items())[-20:] if st.get(y["video_id"], {}).get("status", {}).get("privacyStatus") != "public"]
        print("checked", len(st), "past API uploads;", "ALL PUBLIC" if not bad else f"NOT PUBLIC: {bad}")
        sys.exit(1 if bad else 0)
    elif cmd == "run":
        items = todo(float(opt("--hours", 36)), only)[: int(opt("--max", 6))]
        if not items:
            print("nothing to upload")
            return
        tok = access_token()
        done = []
        for it, slot in items:
            tmp = f"/tmp/{it['id']}_post.mp4"
            media_file(it["media_path"], tmp)
            v, note = upload(tok, it, slot, tmp)
            os.remove(tmp)
            if not v:
                print(f"{it['id']} FAILED: {note}")
                break
            s = statuses(tok, [v["id"]]).get(v["id"], {})
            ok = s.get("snippet", {}).get("channelId") == CHANNEL
            y = {"video_id": v["id"], "url": f"https://youtube.com/shorts/{v['id']}", "via": "poster/yt_api.py (own Google key)",
                 "at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "state": note,
                 "scheduled_public_ist": slot.strftime("%Y-%m-%dT%H:%M"), "privacy_now": s.get("status", {}).get("privacyStatus")}
            print(it["id"], v["id"], note, "| privacy:", y["privacy_now"], "| publishAt:", s.get("status", {}).get("publishAt"), "| channel ok:", ok)
            if not ok:
                sys.exit("STOP: upload landed on a different channel")
            done.append((it["id"], y, it["slot_ist"]))
        if done:
            record(done)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
