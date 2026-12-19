#!/usr/bin/env python3
"""Make takes/<line>.align.json (ElevenLabs-style character alignment) for voice takes that were made WITHOUT timestamps
(e.g. through the ElevenLabs connector). Word times come from faster-whisper; characters are spread inside each word.
usage: align_takes.py episodes/sNNN"""
import json, sys, re, unicodedata, difflib
from pathlib import Path
from faster_whisper import WhisperModel
ep = Path(sys.argv[1]); sc = json.loads((ep / "script.json").read_text(encoding="utf-8"))
model = WhisperModel("base.en", device="cpu", compute_type="int8")
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
for l in sc["lines"]:
    mp3, al = ep / "takes" / f"{l['id']}.mp3", ep / "takes" / f"{l['id']}.align.json"
    if al.exists(): continue
    segs, info = model.transcribe(str(mp3), language="en", word_timestamps=True, beam_size=1)
    ww = [(norm(w.word), w.start, w.end) for s in segs for w in s.words if norm(w.word)]
    text = l["text"].replace("…", "… "); toks = text.split()
    sn = [norm(t) for t in toks]; wn = [x[0] for x in ww]
    sm = difflib.SequenceMatcher(None, sn, wn, autojunk=False); t0 = [None] * len(toks); t1 = [None] * len(toks)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n): t0[a + k], t1[a + k] = ww[b + k][1], ww[b + k][2]
    dur = info.duration; first = ww[0][1] if ww else 0.0; last = ww[-1][2] if ww else dur
    # fill gaps by interpolation between known neighbours
    known = [i for i in range(len(toks)) if t0[i] is not None]
    for i in range(len(toks)):
        if t0[i] is None:
            p = max([k for k in known if k < i], default=None); n = min([k for k in known if k > i], default=None)
            lo = t1[p] if p is not None else first; hi = t0[n] if n is not None else last
            gap = [j for j in range(len(toks)) if t0[j] is None and (p is None or j > p) and (n is None or j < n)]
            step = (hi - lo) / max(len(gap), 1); r = gap.index(i); t0[i], t1[i] = lo + r * step, lo + (r + 1) * step
    chars, cs, ce = [], [], []
    for n, t in enumerate(toks):
        for k, c in enumerate(t):
            chars.append(c); cs.append(round(t0[n] + (t1[n] - t0[n]) * k / len(t), 3)); ce.append(round(t0[n] + (t1[n] - t0[n]) * (k + 1) / len(t), 3))
        if n < len(toks) - 1: chars.append(" "); cs.append(round(t1[n], 3)); ce.append(round(t1[n], 3))
    al.write_text(json.dumps({"characters": chars, "character_start_times_seconds": cs, "character_end_times_seconds": ce}))
    heard = " ".join(w[0] for w in ww); ok = difflib.SequenceMatcher(None, sn, wn).ratio()
    print(l["id"], f"match {ok:.2f}", "|", heard)
