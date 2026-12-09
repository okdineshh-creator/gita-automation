# HANDOFF 9 Dec 2026 22:10 IST: YouTube is posting again (through YouTube Studio)

Read with handoff/handoff-gita-channel.md (channel state) and HANDOFF_GITA_2026-12-09_1510_ENGLISH.md (English recipe).

## State
- s003 is PUBLIC on YouTube: https://youtube.com/shorts/CiYtEMtDAXw (checked in Studio: Public, published 9 Dec).
- Scheduled natively on YouTube (private until the time, IST), all checked in Studio's Shorts list:
  9 Dec: s004 22:15, s005 23:15.
  10 Dec: s006 06:30, s007 07:45, s008 09:00, s009 10:15, s010 11:30, s011 12:45, s012 14:00, s013 15:15, s014 16:30, s015 17:45, s016 19:00, s017 20:15, s018 21:30, s019 22:30.
  11 Dec: s020 07:30, s021 10:30, s022 13:00.
- Video ids are in queue/posted.json (youtube.video_id) and queue/youtube_en.json. Plan with titles/times: queue/yt_studio_plan.json.
- NOT on YouTube yet: s023-s025 (11 Dec 17:30, 20:00, 22:00), s026 onward. Schedule them the same way once their English file is on the media branch, or with the key (below).
- Instagram keeps posting from the cloud slot posters. posted.json entries with a real youtube.video_id make the posters skip YouTube.
- s004 has no tags (first run); every other upload has title, description, tags, "not made for kids".
- Dead Composio uploads ("Processing abandoned", "Uploading 0%") are in Studio > Content > Videos. Only Dinesh deletes them.
- The Mac watcher ~/GitaFolder/yt_watch.sh still waits for ~/Downloads/client_secret*.json. queue/youtube_en.json makes its uploader skip s003-s022 once the Mac working copy has pulled main.

## Why YouTube was empty
The Mac uploader waited from 18:46 IST for a key file (Umar's client secret) that never arrived. Composio uploads are broken (Studio shows them as "Processing abandoned"). Nothing had a working route to the channel.

## The route that works: Studio in Claude's built-in browser (no key needed)
Needs: Mac awake, Claude desktop app open, built-in browser signed in to studio.dineshsalunke@gmail.com (Dinesh signs in himself; Google timed out the password page after ~20 min idle).
1. Open https://studio.youtube.com/channel/UCs1Nq_I62sP3B7MsMzjUE7A/videos/upload?d=ud (upload dialog). Later dialogs: click the hidden menu item `tp-yt-paper-item` whose text is "Upload videos" with JS (the Create button ignores JS clicks).
2. File: in the cloud container `gh api "repos/okdineshh-creator/gita-automation/contents/<media_path>?ref=media" --jq .download_url` gives a raw URL with a token that lasts about 5 minutes (an expired one returns 14 bytes). In the page: fetch(url) -> blob -> new File -> DataTransfer -> `ytcp-uploads-dialog input[type=file][name=Filedata]`.files, then dispatch a bubbling `change`. A 55 MB file takes 1-3 min to download on Dinesh's line.
3. Title / description: `ytcp-social-suggestions-textbox#title-textarea #textbox` and `#description-textarea #textbox`. execCommand('insertText') stops working when the page is in the background: set `el.textContent = text` and dispatch `new InputEvent('input', {bubbles:true, composed:true})`. Check the dialog header shows the title. Wait ~1 s after the form appears, or Studio's default title overwrites yours.
4. Not made for kids: click `tp-yt-paper-radio-button[name="VIDEO_MADE_FOR_KIDS_NOT_MFK"]`. Altered-content radios are left unanswered (Dinesh's 23 Nov answer: no AI label; open question in the older handoff).
5. Tags: click `#toggle-button` (Show more), set the tag input's value with the native HTMLInputElement value setter to "a,b,c,", dispatch `input`, then a synthetic Enter keydown. Chips appear.
6. `#next-button` three times -> Visibility. Click `#second-container-expand-button`; ready when `#done-button` says "Schedule".
7. Date (only if not tomorrow, the default): click `#datepicker-trigger`, set the `ytcp-date-picker input` value (native setter + input event) to e.g. "Dec 11, 2026", then `ytcp-date-picker form`.requestSubmit(). Synthetic Enter does NOT work for the date.
8. Time: click the time input (`#time-of-day-container input`), then click the option in `ytcp-time-of-day-picker tp-yt-paper-listbox tp-yt-paper-item` whose text is the time (15-minute steps; the text has a narrow no-break space, compare with \s). Setting the input value directly shows the time but schedules 12:00 AM (that is how s006 went wrong; fixed on its edit page).
9. Click `#done-button`. If `ytcp-prechecks-warning-dialog` opens, click its `#primary-action-button` ("Got it"). Success = an open `ytcp-dialog` whose text has "Video scheduled" or "Video processing ... will be set to public on <date> at <time>". Always compare that date and time with the plan.
10. Publish now instead of schedule: wait for "Checks complete", choose `tp-yt-paper-radio-button[name="PUBLIC"]`, click `#done-button`.
- When the Mac's screen sleeps the page is throttled (one task every ~2 s, no layout, stale screenshots, real key presses and coordinate clicks miss). Fix used: a 20 Hz oscillator at gain 0.02 in an AudioContext (inaudible) lifts the throttling; use DOM events only, never coordinates.
- 20 uploads in one evening did not hit an upload limit.
- Fix a schedule later: https://studio.youtube.com/video/<id>/edit -> `ytcp-video-metadata-visibility #select-button` -> same date/time controls -> popup `#save-button` (Done) -> page `ytcp-button#save`.

## Next
1. As English files for s023-s033 (and tonight's s034-s039) reach the media branch, schedule them on YouTube at their queue slots (add them to queue/yt_studio_plan.json first).
2. The key Dinesh asked for ("as Umar made on the laptop"): his own Google Cloud Desktop OAuth client so a script posts with no browser and no tokens spent. The built-in browser is now signed in to studio.dineshsalunke, so check whether console.cloud.google.com opens (it was blocked on 2-Step Verification on 9 Dec afternoon). Old project: "gita-chronicles" (its client secret was lost when the Mac was wiped on 7 Dec; the Drive backup has no secret or token). poster/yt_upload.py expects ~/.gita_yt/client_secret.json and token.json. Dinesh must click Allow himself.
3. Lid: a closed MacBook sleeps. Renders, the watcher and the browser route all stop. Dinesh was told to keep it open and plugged in.
