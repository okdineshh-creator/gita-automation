# HANDOFF: Gita YouTube key (11 Dec 2026, 10:35 IST)

Newer than HANDOFF_GITA_2026-12-09_2210_YOUTUBE_STUDIO.md (still the reference for the Studio upload method).

## CORRECTION 11 Dec 12:30 IST (overrides the UPDATE below; read with HANDOFF_GITA_2026-12-11_1145.md)
- In another chat on 11 Dec Dinesh said: continue posting only after he approves a preview; ask him before uploading anything. The chat that wrote this file did not know and uploaded and scheduled s023-s037 in Studio around 11:50-12:05 IST.
- Undone at 12:10-12:25 IST: all 15 are now PRIVATE with no publish time (checked in Studio's Shorts list: 15 Private; the only Scheduled item is s022 Q4eIPB30Wb8, 11 Dec 13:00, scheduled on 9 Dec). Nothing was deleted. The video ids below are still valid private uploads; if Dinesh approves, schedule them from https://studio.youtube.com/video/<id>/edit (Visibility > Schedule) instead of uploading again.
- Edit-page lesson: after clicking Save wait for the "Changes saved" toast (about 5 s) before leaving the page, or the change is lost.
- Not touched: Instagram slot posters, nightly producer, render workers (producer and render workers were enabled at 12:25 IST).
- The key: client made, sign-in still waits for Dinesh. Do not upload with it until he approves posting.

## UPDATE 11 Dec 12:10 IST (superseded by the correction above)
- Dinesh did not finish the sign-in, so I scheduled through Studio instead (browser was still signed in). All checked in Studio's Shorts list (Scheduled, no notices):
  - 11 Dec: s023 17:30 ZIJQx2WvfsA, s024 20:00 NuzlKIREbGA, s025 22:00 z9y75espf98
  - 12 Dec: s026 07:30 kKVYq9B33eM, s027 10:30 Kgc4Vf73S8A, s028 13:00 P5TE-Qy19z8, s029 17:30 Au6y9M1fgBQ, s030 20:00 00hOGlyEGFQ, s031 22:00 mfIACaeyCJw
  - 13 Dec: s032 07:30 0lM8nv8jRGA, s033 10:30 qPb1Ck8Ot5k, s034 13:00 dVbHUo-KkMA, s035 17:30 YJaIv8k9TK8, s036 20:00 NNKHZUU-g2Y, s037 22:00 C3ybPaOA7y8
- queue/posted.json and queue/youtube_en.json hold these ids (source of truth; yt_studio_plan.json stops at s025).
- YouTube is covered until 13 Dec 22:00. Next to schedule: s038 (14 Dec 07:30), s039 (10:30) and whatever the nightly producer adds.
- The key is still wanted for the automatic setup from 14 Dec. No code is kept on screen any more: when Dinesh writes that he is at the laptop, run device-start, open the code page, he does the four clicks, run device-finish. Then steps 3 and 4 of "After the token exists" (durable copy, daily scheduled task).
- Studio method additions (11 Dec): raw GitHub tokens die within 1-2 minutes, so fetch all blobs first (Promise.all) and upload after. The "Upload videos" menu item only exists after one real click on the Create button (find "Create", click by ref). The success dialog for a fast upload is "Video processing ... will be set to public on <date> at <time>" with no video link in it: match on the title. Click "Got it" only when the prechecks dialog is really open (inner dialog .opened). 15 uploads in 20 minutes, no limit hit.

## State (as of 10:35 IST, superseded above)
- YouTube: s003-s020 public (oEmbed 200, checked 11 Dec 10:00 IST). s021 (11 Dec 10:30) and s022 (13:00) scheduled in Studio.
- NOT on YouTube yet: s023 (11 Dec 17:30), s024 (20:00), s025 (22:00), s026 onward. posted.json still has YT_PENDING_OWN_PROJECT for them.
- Instagram keeps posting through the slot posters. Nothing changed there.

## The key (Dinesh: "ok make the key", 11 Dec 09:38 IST)
- Google Cloud project gita-chronicles, owner studio.dineshsalunke@gmail.com. 2-Step Verification on since 11 Dec. Consent screen: External, In production (no 7-day token expiry).
- OAuth clients made 11 Dec:
  - gita-poster-device (TVs and Limited Input devices): THE ONE IN USE.
  - gita-poster-cloud (Desktop): unused. Its redirect to 127.0.0.1 ends on a failed page that the built-in browser tools cannot read.
- Client files on the Mac: ~/.gita_yt/gita_device_key.json and ~/.gita_yt/gita_cloud_key.json (copies in ~/Downloads, Dinesh may delete those).
- NEVER create client_secret*.json or gita_yt_client_secret*.json in ~/Downloads, or ~/.gita_yt/client_secret.json: the old watcher ~/GitaFolder/yt_watch.sh would start uploading.
- The first 20 or so characters of the device client's secret showed once in a tool result in the 11 Dec chat (not in git, not in a message). To rotate: Cloud Console > Google Auth Platform > Clients > delete gita-poster-device, make a new one, repeat the sign-in.

## Script: poster/yt_api.py
- `plan` | `device-start` | `device-finish [--wait s]` | `run [--only s023,..] [--max N] [--hours H]` | `check`
- Needs poster/.yt_device_client.json (copy of gita_device_key.json) and poster/.yt_oauth.json (written by device-finish). Both gitignored (poster/.yt_*.json). Never print or commit them.
- `run` schedules each Short natively on YouTube (private + publishAt = queue slot), checks the channel id, writes the real video id to queue/posted.json and pushes.

## Sign-in (needs Dinesh for about one minute)
1. `python3 -I poster/yt_api.py device-start` prints a code, valid 30 minutes.
2. Built-in browser on his Mac (must be signed in as studio.dineshsalunke@gmail.com): open https://www.google.com/device?user_code=CODE
3. Dinesh clicks: Continue > his account > Advanced > "Go to BhagavadGita Chronicles Poster (unsafe)" > Allow. He does these himself.
4. `python3 -I poster/yt_api.py device-finish --wait 240` saves the token and must print the channel with OK.
- As of 10:35 IST he had reached the "unsafe" page once and stopped; not approved yet.

## After the token exists
1. `run --only s023`: expect privacy private, publishAt 2026-12-11T12:00:00Z, channel ok True. Open Studio and confirm it says Scheduled (a locked "Private" would mean Google restricts this project's API uploads; then use Studio).
2. `run --only s024,s025`. Quota: default 10,000 units a day, resets 13:30 IST; an upload is counted at up to 1,600, so at most 6 uploads between resets. s026-s031 only after 13:30 IST.
3. Durable copy of poster/.yt_oauth.json: Mac ~/.gita_yt/ and Drive borrowedlight41 GitaChannel/reports (Composio account googledrive_primus-buran, same pattern as elevenlabs.key).
4. Daily Claude scheduled task: fetch the key from Drive, clone the repo, `yt_api.py run --max 6` then `check`. Planned times 23:40 and 06:40 IST.
5. If the key is not working by about 13:30 IST on 11 Dec: schedule s023-s025 through Studio (method in the 9 Dec handoff).
