#!/usr/bin/env python3
"""Word check for an English Short's voice takes, BEFORE rendering (Dinesh: "no mistakes").
Transcribes every takes/<line>.mp3 with faster-whisper (CPU, tiny.en/base.en) and compares it to script "text".
Numbers are compared as words ("500" == "five hundred"). Exit 1 if any line scores under 0.9.
usage: verify_voice.py episodes/sNNN   (pip: faster-whisper; mac alternative: mlx-whisper)"""
import json, re, sys, difflib
from pathlib import Path
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
def say(n):
    n = int(n)
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ("" if n % 10 == 0 else " " + ONES[n % 10])
    if n < 1000: return ONES[n // 100] + " hundred" + ("" if n % 100 == 0 else " " + say(n % 100))
    if n < 100000: return say(n // 1000) + " thousand" + ("" if n % 1000 == 0 else " " + say(n % 1000))
    return str(n)
def norm(s):
    s = s.lower().replace("₹", " rupees ").replace("rs.", " rupees ").replace("-", " ")
    s = re.sub(r"\d+", lambda m: " " + say(m.group()) + " ", s)
    return [w for w in re.sub(r"[^a-z ]", " ", s).split() if w not in ("and",)]
def transcribe(paths):
    try:
        import mlx_whisper
        return [mlx_whisper.transcribe(str(p), path_or_hf_repo="mlx-community/whisper-small.en-mlx", language="en")["text"] for p in paths]
    except ImportError:
        from faster_whisper import WhisperModel
        m = WhisperModel("base.en", device="cpu", compute_type="int8")
        return [" ".join(s.text for s in m.transcribe(str(p), language="en", beam_size=5)[0]) for p in paths]
ep = Path(sys.argv[1]); sc = json.loads((ep / "script.json").read_text(encoding="utf-8")); bad = []
heard = transcribe([ep / "takes" / f"{l['id']}.mp3" for l in sc["lines"]])
for l, h in zip(sc["lines"], heard):
    r = difflib.SequenceMatcher(None, norm(l["text"]), norm(h)).ratio()
    print(("OK   " if r >= 0.9 else "CHECK"), l["id"], f"{r:.2f}", "|", h.strip())
    if r < 0.9: bad.append(l["id"])
(ep / "voice_check.txt").write_text(json.dumps({"bad": bad}) + "\n")
print("lines to re-take:", bad or "none"); sys.exit(1 if bad else 0)
