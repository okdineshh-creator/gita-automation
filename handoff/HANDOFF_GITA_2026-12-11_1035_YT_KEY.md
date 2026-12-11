# HANDOFF: Gita YouTube key (11 Dec 2026, 10:35 IST)

Newer than HANDOFF_GITA_2026-12-09_2210_YOUTUBE_STUDIO.md (still the reference for the Studio upload method).

## State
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
