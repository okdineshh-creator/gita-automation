# GROWTH PLAN: read this first (Dinesh, 25 Dec 2026)

Newest rules win. This replaces the slots, style and batch size written in PLAYBOOK.md.

## Goal
1,000 subscribers AND 4,000 public watch hours, with the application sent by **31 January 2027**. From 1 February 2027 new channels need 8,000 hours (or 20 million Shorts views in 90 days).

**Shorts watched in the Shorts feed do not count toward those hours.** Shorts bring subscribers. Only long videos bring hours.

| One long video gets | If people watch | Hours |
|---|---|---|
| 10,000 views | 10 min each | about 1,700 |
| 25,000 views | 10 min each | about 4,200 |

## Do
- **2 Shorts a day, fixed times: 8:30 AM and 8:00 PM IST.** Dinesh approves each one first.
- The two Shorts of a day must be about completely different things: a time, a job, a place, a "what if". Never two of one kind.
- Ideas: "You wake up in...", "Your job is...", "What if this happens to you...". One line everybody has always heard, then our own twist on it.
- **2 long videos a week** (Wednesday and Sunday, 9 PM), about 13 minutes, brisk (about 135 words a minute). Dinesh says when each one is posted.
- Every Short is linked to a long video in Studio (Content > the Short > Related video). It is the only link people can tap.
- If a Short gets twice its usual views in 48 hours, its Part 2 comes next.
- Look: leather shadow puppets (`tholu/`), strong colours, the original characters. Smooth transitions between shots.
- New Shorts: simple English words. Voice soft, calm and clean (`tholu/say_soft.py`).

## How a Short must feel (Dinesh, 25 Dec 2026, evening)
- Slow, with real pauses. The first two English Shorts felt like "speedrunning the whole video".
- The story itself is the hook. Someone comes and speaks to you; what do you reply? Real dialogue, a voice for each character.
- Characters react: shocked, eyes blown wide, startled, then calm. More feeling and expression.
- A glow in the background, better camera moves and transitions, 60 fps.
- The modern man has no earphones.
- No glitches: weapons properly held; check fingers, hands, arms and heads.
- Run `python tholu/draw/autocheck.py EPISODE [final.mp4]` before looking at any picture. It finds these mistakes from the puppets' joints and costs no tokens.
- New sound effects are previewed and approved by Dinesh first. The first set of 14 (`sfx_new.py`) was rejected.
- One Sonnet 5.6 for research, one Opus 5.6 to make the video. Never a swarm.

## Do not
- No more than 2 Shorts a day. On days with 14 uploads the last ones got 17 to 51 views.
- Do not redesign the characters. Dinesh tried a cuter version on 25 Dec and said no.
- No slow, padded long videos: the 34-minute cut (97 words a minute) was too slow.
- No names, places or dates in the first 10 seconds unless the name IS the hook.
- No bought or exchanged views, likes or subscribers.
- Never post, delete or change anything on the channel without Dinesh's yes.
- Nothing invented for Krishna, Ram or Shiva. Verses word for word.

## What the numbers said
| Short | Result |
|---|---|
| "The Gods Owed Him a Wish. He Asked for Sleep." (first puppet Short, 25 Dec 8:30 AM) | 2.8k views and 182 likes in 11 hours; 1:23 watched on average out of 2:09 (Studio, from Dinesh) |
| 4 Shorts about a restless mind, sleep, phone | 8.4 new subscribers per 1,000 views |
| Other daily-life Shorts | 3.3 per 1,000 |
| English epic stories | about 1 per 1,000 |

Average views by slot, 21 to 24 Dec (small sample, different topics): 8:00 PM 2,692; 7:30 AM 1,700; 5:30 PM 1,593; 1:00 PM 1,106. So the 1 PM slot is dropped.

Not proven yet: that colour alone caused the jump. That Short also had a sleep hook, Hindi voice and a new story. Keep the look fixed and vary the topic; then the numbers will tell.

## Quality checks before any render
1. `python draw/edgecheck.py`: no puppet part may touch the edge of its canvas. On 25 Dec the head canvas was too short and cut Krishna's feathers and 10 other crowns. Fixed in `cast.py` and `cast2.py` (top edge -460 to -640).
2. After changing a puppet, move `silent.mp4.parts` to `old/` before rendering, or the old pictures are reused.
3. Look at one sheet per Short, then only at changed shots.

## Voice quality
The files were never low bitrate (48 kHz voice, 320 kbps sound in the film). The limit is the recording the clone copies: 24 kHz, so nothing above 12 kHz. Best fix: Dinesh records 15 to 20 calm seconds at 48 kHz, saved as `voice/dinesh_ref_hq.wav`.

## Tokens
- Read this file and `tholu/HOW_TO_MAKE.md`. Nothing else at the start.
- A new chat for each work session. Re-reading a long chat is the biggest cost.
- Reuse `tholu/draw/extra.py`: elephants, chariot, spear, throne, Sanjaya, the blind king, Vyasa, Drona, Duryodhana, transitions. New art only when the story needs it.
- Voice, drawing, music and joining are scripts on the Mac and cost nothing.
