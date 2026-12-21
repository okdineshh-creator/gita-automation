# Handoff 12 Dec 2026, 5:05 AM IST: s902 "The rat in the bucket" (Dinesh's own story)
Read with handoff/HANDOFF_GITA_2026-12-11_1425_TOTAL.md (channel rules, p25 kit, posting). Code is on branch `preview-s900-s901`.

## What this is
Dinesh's real night of 12 Dec (a rat drowning in the kitchen bucket; he first let it sink, then carried the bucket out and tipped it).
A personal Short in the well-video (s901 v4) style, narrated by Dinesh's OWN RECORDED voice. NOT posted. Channel for it not decided.

## State
- Latest file sent in chat: `Rat_in_the_bucket_PREVIEW_v5_more_music.mp4` (76 s, 1080x1920, 60 fps, -15.6 LUFS). Awaiting his verdict.
- Earlier own-voice mixes: v2 (first), v3 (voice louder, effects lower: he said effects too low), v4 (balanced: still wanted more music).
- v5 mix: voice_loud.wav -2 dB, sfx_master x1.9, light ducking (threshold 0.08, ratio 2), limiter 0.86, -0.8 dB.
- Offered, not yet asked for: a soft continuous music bed under the narration ("add a bed").
- Finished mp4s live only in the chat and the cloud container (ga/episodes/s902/out). Not on Drive.

## Files (ga/)
- tools/build_s902.py: the film (30 shots). New puppets: rat, bucket, watcher, mother. New sets: tank (inside the bucket), kitchen, yard, dawn temple.
- episodes/s902/script.json: 17 lines, captions, verse card (Gita 12.13 Sanskrit; English is a plain paraphrase, not Besant; "dear to Me" is from 12.14).
- episodes/s902/timeline.json: word times of Dinesh's take 11.
- tools/voice_fit.py: new flags `--raw` (no EQ/compressor, for real recordings) and `--maxgap` (shorten silences between lines); decodes audio itself.
- His recording: Mac `~/Music/GarageBand/rat_voiceover.band/Media/Audio Files/Untitled_1 #11.wav` (80 s, 44.1 kHz, 24-bit, peaks -15 dB: quiet).

## Rebuild commands (from ga/)
1. `python3 tools/voice_fit.py episodes/s902 <take.wav> --raw --maxgap 0.7 --gap 0.5 --pauses l13=0.9,l16=0.8 --card 5.5 --tail 1.1`
2. `python3 tools/build_s902.py episodes/s902 --check` (must print failing: 0), then `--fps 60 --out episodes/s902/picture_v2.mp4` (about 13 min), then `--cues`
3. `python3 tools/sfx.py episodes/s902/sfx_cues.json episodes/s902/sfx_master.wav --duration <D>`
4. `python3 tools/finish25.py episodes/s902 --pic picture_v2.mp4 --voice voice.wav --tail 1.1 --name <name>.mp4`
5. Audio-only changes: remux with `-c:v copy` (1 minute), do not re-render.

## What Dinesh said tonight (rules)
- Personal, a life story, must not look AI; his voice only.
- Clone takes: heavily acted = "not my voice"; calm = "like reading a literature book"; daya/ahimsa mispronounced. So he recorded it himself.
- Voice-overs he records from now on: give him the script first; he said make the video first and he will match its pace, then send the audio. Do not change the hook.
- His own-voice quality: leave it as recorded. (Levelling was needed only because the take was very quiet; ask him to record with the meter at two-thirds.)
- He wants music and effects strong next to his voice ("embarrassed by my own voice-over").
- God line is a question: "Maybe God tests us like that?" He must be shown in the water himself (up, under, angry, crying): done in "saw myself", "my life is hard" and "god tests" shots.

## Known flaws
- Verse card's last English line touches Krishna's raised hand (fix needs a re-render).
- Checked by frames, strips and the automatic picture check only; nobody has confirmed the audio by ear except Dinesh.
- 76 s is over the channel's usual 60 s.

## Posting status (from queue/posted.json, last updated 11 Dec afternoon; YouTube itself NOT checked)
- s002-s013, s017-s020: posted on YouTube and Instagram. s014-s016, s021, s022: YouTube uploaded, Instagram not.
- s023-s037: uploaded to YouTube as private, not published (Dinesh says s033 is posted, and that he removed the scheduled old-animation ones by hand).
- s038, s039, s041, s043, s045: not uploaded.
- Only s032 and s033 exist in the new p25 animation. The older Shorts were voiced through his ElevenLabs account (now out of credits); their voice-overs are already inside the finished videos.
- Nothing was posted in this chat. He was asked to choose: post old-animation ones 3 a day, remake first (picture only), or hold.

## Open questions for Dinesh
1. Verdict on v5, or "add a bed".
2. Does the rat video go on BhagavadGita Chronicles?
3. Which of the three posting options.
