#!/usr/bin/env python3
"""Convert a finished Hindi Short to the English recipe WITHOUT rebuilding it: same shots, same sets, same acting;
only the voice (Dinesh (English)), the captions and the word positions the cuts hang on change.

  en_convert.py prep  sNNN            -> prints what a writer needs: every line (Hindi words with indices, the existing
                                         English 'en'), and every Hindi word the shot/cue files cut on (line, index, word)
  en_convert.py apply sNNN plan.json  -> backs up the Hindi files once (*_hi), writes the English script.json, remaps
                                         every word reference in tools/build_sNNN.py + tools/cues_sNNN.py, updates meta.json

plan.json = {"lines": {"l01": {"text": "...", "tts": "[curious] ..."}, ...every line...},
             "map":   {"l01": {"4": 3, ...}, ...every referenced Hindi index -> English word index with the same meaning...},
             "patches": [["exact old text in build/cues file", "new text"], ...]   (optional: references the regex can't map)
             "meta":  {"yt_title": "...", "yt_description": "...", "yt_tags": [...], "ig_caption": "..."}  (optional)
             "cap":   {"l01": [["Only ₹500?", 0], ...]}  (optional; otherwise captions are chunked automatically)}
English word index = position among whitespace tokens of "text" (after "…" -> "… "), punctuation-only tokens skipped."""
import json, re, shutil, sys, unicodedata
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
VOICES = {"N": "PiugkJEYUcLFTilZkV22", "krishna": "m5qndnI7u4OAdXhH0Mr5", "arjuna": "3Wxdd5OOkNks1q9m8yFK"}
CONNECT = {"a", "an", "and", "the", "to", "of", "your", "so", "but", "what", "that", "in", "with", "for", "on", "my", "his",
           "her", "their", "our", "is", "was", "are", "at", "by", "or", "if", "as", "from", "who", "whoever", "this", "its", "it's"}
R_AT = re.compile(r'\bat\(\s*"(l\d\d)"\s*,\s*(\d+)')
R_REL = re.compile(r'\brel\(\s*"(l\d\d)"\s*,\s*(\d+)\s*,\s*"(l\d\d)"\s*,\s*(\d+)')
R_RL = re.compile(r'\brl\(\s*"([^"]*)"\s*,\s*"(l\d\d)"\s*,\s*(\d+)')
R_ANY = re.compile(r'\b(at|rel|rl)\([^)]*"(l\d\d)"[^)]*\)')

def toks(text):
    out = []
    for raw in text.replace("…", "… ").split():
        w = "".join(c for c in raw if not unicodedata.category(c).startswith("P"))
        if w: out.append(raw)
    return out

def files(eid):
    return [p for p in (ROOT / f"tools/build_{eid}.py", ROOT / f"tools/cues_{eid}.py") if p.exists()]

def src_files(eid):   # the Hindi originals (backups once apply has run), so prep/apply can be re-run safely
    return [p.with_name(p.stem + "_hi" + p.suffix) if p.with_name(p.stem + "_hi" + p.suffix).exists() else p for p in files(eid)]

def refs(eid):
    """literal (line, idx) references, plus source lines with references the regexes can't map (variables)."""
    lit, manual = set(), []
    for p in src_files(eid):
        for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            for m in R_AT.finditer(line): lit.add((m[1], int(m[2])))
            for m in R_REL.finditer(line): lit.add((m[1], int(m[2]))); lit.add((m[3], int(m[4])))
            for m in R_RL.finditer(line): lit.add((m[2], int(m[3])))
            for m in R_ANY.finditer(line):
                s = m[0]
                if not (R_AT.search(s) or R_REL.search(s) or R_RL.search(s)) or re.search(r'"l\d\d"\s*,\s*[a-zA-Z_]', s):
                    manual.append(f"{p.name}:{n}: {line.strip()[:160]}")
    return lit, manual

def prep(eid):
    ep = ROOT / "episodes" / eid
    sc = json.loads(((ep / "script_hi.json") if (ep / "script_hi.json").exists() else (ep / "script.json")).read_text(encoding="utf-8"))
    lit, manual = refs(eid)
    print(f"# {eid}  title: {sc.get('title')}")
    for l in sc["lines"]:
        hw = toks(l["text"]); used = sorted(i for (lid, i) in lit if lid == l["id"])
        print(f"\n{l['id']} {l['who']}" + ("  [VERSE CARD LINE]" if l.get("verse_card") else "") + (f"  source: {l.get('source','')[:90]}" if l["who"] != "N" else ""))
        print("  HI: " + " ".join(f"{i}:{w}" for i, w in enumerate(hw)))
        print("  EN: " + l.get("en", ""))
        print("  cut on HI words: " + (", ".join(f"{i}={hw[i] if i < len(hw) else '?'}" for i in used) or "none"))
    if manual:
        print("\nREFERENCES WITH VARIABLES (give exact 'patches' for these, or confirm they need none):")
        for m in manual: print("  " + m)

def auto_cap(text, card):
    t = toks(text); caps = []; i = 0
    if card:   # verse-card line: no caption over the "Gita, chapter x, verse y." part (the card shows it)
        j = next((k for k, w in enumerate(t) if w.rstrip("”\"'").endswith(".")), -1) + 1
        caps.append(["​", 0]); i = j
    while i < len(t):
        n = 1
        while n < 4 and i + n < len(t) and not re.search(r"[,.?!:;…]$", t[i + n - 1]): n += 1
        if n < len(t) - i and len(t) - i - n == 1 and not re.search(r"[,.?!:;…]$", t[i + n - 1]): n += 1   # no 1-word orphan
        while n > 1 and t[i + n - 1].lower().strip(",.?!:;…") in CONNECT and not re.search(r"[,.?!:;…]$", t[i + n - 1]): n -= 1
        caps.append([" ".join(t[i:i + n]), i]); i += n
    return caps

def apply(eid, plan_path):
    ep = ROOT / "episodes" / eid; plan = json.loads(Path(plan_path).read_text(encoding="utf-8"))
    for p in [ep / "script.json", ep / "meta.json", ep / "timeline.json", ep / "captions.json", *files(eid)]:
        b = p.with_name(p.stem + "_hi" + p.suffix)
        if p.exists() and not b.exists(): shutil.copy2(p, b)
    sc = json.loads((ep / "script_hi.json").read_text(encoding="utf-8")); err = []
    nwords = {}
    for l in sc["lines"]:
        pl = plan["lines"].get(l["id"])
        if not pl: err.append(f"no English line for {l['id']}"); continue
        l["hi"] = l["text"]; l["text"] = l["en"] = pl["text"].strip(); l["tts"] = pl.get("tts", pl["text"]).strip()
        l["cap"] = plan.get("cap", {}).get(l["id"]) or auto_cap(l["text"], bool(l.get("verse_card")))
        nwords[l["id"]] = len(toks(l["text"]))
    sc["lang"] = "en"; sc["voices"] = VOICES; sc.pop("sound", None) if not sc.get("sound", {}).get("cues") else None
    lit, manual = refs(eid); mp = plan.get("map", {})
    for lid, i in sorted(lit):
        e = mp.get(lid, {}).get(str(i))
        if e is None: err.append(f"map missing {lid} word {i}")
        elif not (0 <= int(e) < nwords.get(lid, 0)): err.append(f"map {lid} {i}->{e} out of range (line has {nwords.get(lid)} words)")
    if err: sys.exit("NOT APPLIED:\n  " + "\n  ".join(err))
    f = lambda lid, i: str(mp[lid][str(i)])
    for p in files(eid):
        src = (p.with_name(p.stem + "_hi" + p.suffix)).read_text(encoding="utf-8")
        for old, new in plan.get("patches", []):
            if old in src: src = src.replace(old, new)
        src = R_AT.sub(lambda m: f'at("{m[1]}",{f(m[1], m[2])}', src)
        src = R_REL.sub(lambda m: f'rel("{m[1]}",{f(m[1], m[2])},"{m[3]}",{f(m[3], m[4])}', src)
        src = R_RL.sub(lambda m: f'rl("{m[1]}", "{m[2]}", {f(m[2], m[3])}', src)
        p.write_text(src, encoding="utf-8")
    missed = [old for old, new in plan.get("patches", []) if not any(new in p.read_text(encoding="utf-8") for p in files(eid))]
    if missed: print("WARNING patches not found:", missed)
    (ep / "script.json").write_text(json.dumps(sc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    if (ep / "meta.json").exists() and plan.get("meta"):
        m = json.loads((ep / "meta.json").read_text(encoding="utf-8")); m.update(plan["meta"])
        m["yt_tags"] = [t for t in m.get("yt_tags", []) if "hindi" not in t.lower()]
        (ep / "meta.json").write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for d in ("timeline_draft.json",):
        if (ep / d).exists(): (ep / d).unlink()
    print(f"applied {eid}: {len(sc['lines'])} lines, {len(lit)} word references remapped" + (f", {len(manual)} variable refs (patched: {len(plan.get('patches', []))})" if manual else ""))

if __name__ == "__main__":
    {"prep": lambda: prep(sys.argv[2]), "apply": lambda: apply(sys.argv[2], sys.argv[3])}[sys.argv[1]]()
