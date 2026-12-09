#!/usr/bin/env python3
"""YouTube uploader for BhagavadGita Chronicles, same method as Umar's "Sunset Surahs Poster":
a Desktop OAuth client (client_secret JSON) + the YouTube Data API, signed in ONCE as the channel owner.
  yt_upload.py auth                     -> opens Google sign-in in the browser, saves the refresh token
  yt_upload.py up s003 [s004 ...]       -> uploads the English files in order (public, Shorts), then checks each is visible
Secrets live OUTSIDE the repo: ~/.gita_yt/client_secret.json and ~/.gita_yt/token.json (never commit them)."""
import json, subprocess, sys, time
from pathlib import Path
from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
SEC = Path.home() / ".gita_yt"; SCOPES = ["https://www.googleapis.com/auth/youtube.upload", "https://www.googleapis.com/auth/youtube.readonly"]
GA = Path(__file__).resolve().parents[1] / "ga"; TX = Path("/private/tmp/claude-501/s/380313010667/scratchpad/media_tx")
CHANNEL = "UCs1Nq_I62sP3B7MsMzjUE7A"   # BhagavadGita Chronicles
def creds():
    t = SEC / "token.json"; c = Credentials.from_authorized_user_file(str(t), SCOPES) if t.exists() else None
    if c and c.expired and c.refresh_token: c.refresh(Request())
    if not c or not c.valid:
        c = InstalledAppFlow.from_client_secrets_file(str(SEC / "client_secret.json"), SCOPES).run_local_server(port=0, prompt="consent")
    SEC.mkdir(exist_ok=True); t.write_text(c.to_json()); t.chmod(0o600); return c
def yt(): return build("youtube", "v3", credentials=creds(), cache_discovery=False)
def up(eids):
    y = yt(); me = y.channels().list(part="id,snippet", mine=True).execute()["items"][0]
    assert me["id"] == CHANNEL, f"signed in as the wrong channel: {me['snippet']['title']}"
    log = GA.parent / "queue/youtube_en.json"; done = json.loads(log.read_text()) if log.exists() else {}
    for e in eids:
        if e in done: print(e, "already uploaded", done[e]); continue
        m = json.loads((GA / f"episodes/{e}/meta.json").read_text(encoding="utf-8"))
        f = TX / "posts_en" / f"{e}_post.mp4"
        if not f.exists(): f = GA / f"episodes/{e}/out/{e}_post.mp4"
        body = {"snippet": {"title": m["yt_title"][:100], "description": m["yt_description"], "tags": m.get("yt_tags", [])[:30],
                            "categoryId": "27", "defaultLanguage": "en", "defaultAudioLanguage": "en"},
                "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}}
        r = y.videos().insert(part="snippet,status", body=body, media_body=MediaFileUpload(str(f), chunksize=-1, resumable=True)).execute()
        vid = r["id"]; time.sleep(20)
        st = y.videos().list(part="status,processingDetails", id=vid).execute().get("items", [])
        state = st[0]["status"] if st else {"visible": False}
        print(e, vid, state); done[e] = {"video_id": vid, "status": state}
        log.write_text(json.dumps(done, indent=1) + "\n")
        if not st or st[0]["status"].get("privacyStatus") != "public":
            sys.exit(f"STOP: {e} is not public after upload ({state}); not uploading the rest")
if __name__ == "__main__":
    {"auth": lambda: (creds(), print("signed in")), "up": lambda: up(sys.argv[2:])}[sys.argv[1]]()
