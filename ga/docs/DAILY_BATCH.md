# Daily batch: 4 story Shorts a day in the s903/s905 style (set 20 Dec 2026)

Owner: Dinesh (BhagavadGita Chronicles, YouTube channel id UCs1Nq_I62sP3B7MsMzjUE7A). Reply in short simple English.
Dinesh approved s905 (Abhimanyu) as the standard: "only use this type of animation style". He reviews nothing before posting.

## What one run does
Build 4 NEW Shorts, voice them, render, and upload them to YouTube as private with publishAt = the next free day's slots
**07:30, 13:00, 17:30, 20:00 IST**. YouTube publishes them itself. Then commit everything (no mp4/wav) to branch `story-kit`.

## Hard rules
1. Never repeat a story already on the channel. Before writing, list the channel's uploads (step 6 script, `check` + list) and
   also read `ga/docs/STORIES_DONE.md`. Add each new story there.
2. Story format like s903/s905: a character, a moment, a twist, tied to one Gita verse at the end (verse card word for word,
   Annie Besant 1905 translation; if unsure of the exact wording, paraphrase in narration only and put just the reference).
3. Never invent dialogue for Krishna or Arjuna. Popular traditions not in the epic are framed "Believers say...".
4. No verse numbers in titles/descriptions. English narration only.
5. Retention (viewers leave at 30-40%): line 1 = the strongest image + the payoff claim; every line answers the last and opens a
   new question; something changes every 2-3 s (cut, punch-in, action, sound hit); 40-55 s; tease at the middle; the last line
   repeats the hook and the last frame equals the first (loop shot replays the hook at t - D).
6. Variety: each Short needs at least one set or prop not used in the last 4 Shorts.

## How (copy s905 exactly)
- Kit: `ga/tools/build_s903.py` (puppets ash/person/woman/silhouette, krishna via `puppet(...,"krishna",...)`, 13 sets, horse,
  chariot, wheel, crow, diya, big_hand, streak) + `ga/tools/build_s905.py` (vyuha rings, spiral, runner, boy()). New Short =
  `ga/tools/build_sNNN.py` that does `from build_s905 import *` and writes `build(ep)` one block per line (see s905).
- Setup: `bash ga/tools/setup_session.sh` from the repo root (needs ffmpeg).
- script.json: lines with id/who/text/source + `cap` chunks (2-3 words, index of first word) + `verse_card` on the verse line
  (`ref_en`, `en`, `end_before`: the loop line). See `ga/episodes/s905/script.json`.
- Voice: ONE take of the whole script with the ElevenLabs connector `creative_generate_speech`, model `eleven_v4`,
  voice **dinesh2007 `XDHME09fRHRrwyhbMON6`**, generations_count 1 (about 330 credits). Never retry a generation call.
  Download the audio to `episodes/sNNN/voice.mp3`, then `tools/voice_fit.py` (or faster-whisper word times) -> `timeline.json`.
  Before voice exists, `tools/est_timeline.py episodes/sNNN` gives an estimated timeline for a silent check.
- Check: `--contact` then LOOK at contact.png; fix anything ugly, cut off or empty.
- Render: `build_sNNN.py episodes/sNNN --cues`, `tools/sfx.py episodes/sNNN/sfx_cues.json episodes/sNNN/sfx_master.wav --duration D`,
  `build_sNNN.py episodes/sNNN --fps 30 --jobs 2 --out episodes/sNNN/picture.mp4`,
  `tools/finish25.py episodes/sNNN --pic picture.mp4 --voice voice.wav --name sNNN.mp4`.
  Known sfx names only (sfx.py lists them). Confirm the voice is audible in the final mp4 (ffmpeg volumedetect, mean > -30 dB).
- Upload: on Dinesh's Mac (device tools; folders GitaFolder and ~/.gita_yt are granted). Copy the mp4 into
  GitaFolder/upload_tmp, run the stdlib uploader `GitaFolder/tools/yt_up.py <mp4> <YYYY-MM-DDTHH:MM IST> "<title>" "<description>"`
  (checks the channel id first, uploads private + publishAt). Then confirm each id is found and processed, and MOVE the temp mp4 to GitaFolder/_bin/<today YYYY-MM-DD>/ (never delete anything: the Mac's
  launchd job tools/bin_cleanup.sh empties bin folders older than 90 days).
  Never print token.json. If the Mac is offline, commit the finished mp4 to branch `media` and say so in the run summary.
- Log each upload in `queue/posted.json` on main (id, yt_id, slot).

## Cost target
About 40-60k tokens per Short. Do not read build_s903.py whole; grep for the function you need.

## Notes from the 21 Dec 2026 run
- Script spec -> script.json: `tools/mk_script.py episodes/specs/sNNN.json` (caps + verse_card). Avoid hyphenated words in narration
  ("fifty eight", "worn out"): el_timeline counts "fifty-eight" as two words and ElevenLabs as one.
- Voice: the connector result (creative_get_flow_run_status, saved to file) holds `media[0].words` (-> el_words.json) and a
  `generation_links[0].download_url` that curl can fetch from the cloud shell.
- New props/sets: build_s906.py (armor, sun_disc, priest, arrow_shot, drops, spear_light, cover, hero), build_s907.py (forest set,
  dog, clay idol, bow_in), build_s908.py (arrow_bed, spring), build_s909.py (pyre, comet, seated father). Later Shorts can import them.
- Getting the mp4 to the Mac: device_commit_files refuses a plain stagedPath; SendUserFile the mp4 first and commit by its fileUuid.
- The folder grant can arrive late: if device_bash says no folder is connected, render first and retry device_bash before giving up.

## 22 Dec 2026: this is now THE engine
- `main` holds only this story style. Keep working on branch `story-kit` as before; `.github/workflows/sync-main.yml` copies each push to `main`.
- If the Mac is offline at upload time: put the mp4 on branch `media` and add an approved + checked item (with sha256) to `queue/queue.json`
  on main. `poster/yt_own.py` on the Mac then schedules it by itself. Do not ALSO upload it with yt_up.py.
- The old cut-out style lives only on branch `archive/old-style`. Never build from it.

## Notes from the 22 Dec 2026 run (s910-s913)
- A take longer than 55 s: keep it (never regenerate). Rename to voice_raw.mp3 / el_words_raw.json, speed it with ffmpeg atempo (1.04-1.08),
  divide the word times by the same factor into el_words.json, then el_timeline.py. Used on s910 (1.04) and s911 (1.08).
- New kit: build_s910.py (three_arrows, army rows with target marks, head_on_pole; imports discus from s904), build_s911.py (lake set, crane,
  branch), build_s912.py (basket on the river, throne, lamps row), build_s913.py (Gandhari's blindfold, krishna() helper, flames100).
- The Mac went offline mid-batch (after two uploads): the rest went to branch media + queue/queue.json for poster/yt_own.py.

## Notes from the 23 Dec 2026 run (s914-s917)
- ElevenLabs sometimes returns a finished take WITHOUT `media[0].words` (s915, s917). Then use `tools/voice_fit.py ep voice_raw.mp3 --tempo 1.1 --gap 0.3 --maxgap 0.4`
  (faster-whisper word times; it also speeds and tightens the gaps). Takes ran 54-68 s for 720-880 characters: keep scripts near 750 characters.
- s917's take was 68 s; voice_fit at --tempo 1.12 brought it to 58.8 s (kept, never regenerated).
- New kit: build_s914.py (peaks set, old monkey with a tail that can end in a hand, mace, lotus, giant Hanuman, monkey flag, hands()),
  build_s915.py (varana town set, lac_house with burn/ruin/window shadow, under() earth cutaway with tunnel, glyphs, five(), duryo()),
  build_s916.py (boar, jata hair with moon/third eye/garland, hunter(), arjuna() with quiver, clay altar, trident),
  build_s917.py (hut, the Sun's copper pot with one grain, sages() rows that walk/wade/feel full, durvasa(), hermitage set).
- The mp4 that reaches the Mac through SendUserFile + device_commit_files gets a small extra metadata box, so its sha256 differs; duration and streams are the same.
- tools/render_short.sh sNNN does it all: cues -> sfx -> picture (fps 30, jobs 2) -> finish25 -> volumedetect. One Short at a time on 2 cores (~8 min each).
