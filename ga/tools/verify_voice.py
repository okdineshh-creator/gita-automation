#!/usr/bin/env python3
"""Word check for an English Short's voice takes, BEFORE rendering (Dinesh: "no mistakes").
Transcribes every takes/<line>.mp3 with faster-whisper (CPU, tiny.en/base.en) and compares it to script "text".
Numbers are compared as words ("500" == "five hundred"). Exit 1 if any line scores under 0.9.
usage: verify_voice.py episodes/sNNN   (pip: faster-whisper; mac alternative: mlx-whisper)"""
import json, os, re, sys, difflib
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
    s = re.sub(r"\b(\d+)\.(\d+)\b", r" chapter \1 verse \2 ", s)   # Whisper writes "chapter two, verse three" as "2.3"
    s = s.lower().replace("₹", " rupees ").replace("-", " ").replace("geeta", "gita").replace("%", " percent ")
    s = re.sub(r"\brs\.?\s*(?=\d)", " rupees ", s)            # "Rs. 500" only (not "hours.")
    s = re.sub(r"\d+", lambda m: " " + say(m.group()) + " ", s)
    return [w for w in re.sub(r"[^a-z ]", " ", s).split() if w not in ("and",)]
def transcribe(paths, big=False):
    """small model for every line; big=True is the second opinion for flagged lines (free, local) before any paid re-take"""
    try:
        import mlx_whisper
        repo = "mlx-community/whisper-large-v3-turbo" if big else "mlx-community/whisper-small.en-mlx"
        return [mlx_whisper.transcribe(str(p), path_or_hf_repo=repo, language="en")["text"] for p in paths]
    except ImportError:
        from faster_whisper import WhisperModel
        m = WhisperModel("large-v3" if big else "base.en", device="cpu", compute_type="int8")
        return [" ".join(s.text for s in m.transcribe(str(p), language="en", beam_size=5)[0]) for p in paths]
def judge(text, h):
    a, b = norm(text), norm(h); sm = difflib.SequenceMatcher(None, a, b); r = sm.ratio()
    miss = [" ".join(a[i1:i2]) + "->" + " ".join(b[j1:j2]) for op, i1, i2, j1, j2 in sm.get_opcodes() if op in ("replace", "delete")]
    return r, miss
ep = Path(sys.argv[1]); sc = json.loads((ep / "script.json").read_text(encoding="utf-8")); bad = []
heard = transcribe([ep / "takes" / f"{l['id']}.mp3" for l in sc["lines"]])
res = {l["id"]: judge(l["text"], h) + (h,) for l, h in zip(sc["lines"], heard)}
flag = [l for l in sc["lines"] if res[l["id"]][1] or res[l["id"]][0] < 0.9]
if flag:   # second opinion from the large model: a small-model mishearing must not cost a paid re-take
    for l, h in zip(flag, transcribe([ep / "takes" / f"{l['id']}.mp3" for l in flag], big=True)):
        r2, m2 = judge(l["text"], h)
        if r2 >= 0.9 and not m2: res[l["id"]] = (r2, [], h + "   (small model misheard; large model confirms)")
        else: res[l["id"]] = (r2, m2, h)
for l in sc["lines"]:
    r, miss, h = res[l["id"]]; ok = r >= 0.9 and not miss
    print(("OK   " if ok else "CHECK"), l["id"], f"{r:.2f}", "|", h.strip(), ("| MISHEARD: " + "; ".join(miss)) if miss else "")
    if not ok: bad.append(l["id"])
(ep / "voice_check.txt").write_text(json.dumps({"bad": bad}) + "\n")
print("lines to re-take:", bad or "none")
if os.environ.get("VOICE_GATE"):   # cloud line: hold the Short (exit 3) only when a line is really wrong or missing
    low = [k for k, v in res.items() if v[0] < float(os.environ["VOICE_GATE"])]; print("held for:", low or "nothing"); sys.exit(3 if low else 0)
sys.exit(1 if bad else 0)
