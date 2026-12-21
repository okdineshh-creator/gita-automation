#!/usr/bin/env python3
"""Compact story spec -> episodes/sNNN/script.json (cap chunks of 2-3 words, verse_card on the verse line).
usage: mk_script.py spec.json   (spec: id, title, story, verse{ref,card}, keywords[], lines[[id, text, source]], verse_line, loop_line)"""
import json, re, sys
from pathlib import Path
S = json.loads(Path(sys.argv[1]).read_text()); ep = Path(__file__).parent.parent / "episodes" / S["id"]; ep.mkdir(parents=True, exist_ok=True)
def caps(text):
    toks = re.findall(r"[\w'’]+[^\w\s]*", text); out = []; i = 0
    while i < len(toks):
        n = 3 if len(toks) - i not in (4,) else 2
        j = i
        while j < min(len(toks), i + n):
            j += 1
            if re.search(r"[.,:;!?…]$", toks[j - 1]): break
        out.append([" ".join(toks[i:j]), i]); i = j
    return out
lines = []
for lid, text, src in S["lines"]:
    L = dict(id=lid, who="N", text=text, source=src, cap=caps(text))
    if lid == S["verse_line"]: L["verse_card"] = dict(ref_en="Bhagavad Gita " + S["verse"]["ref"], en=S["verse"]["card"], end_before=S["loop_line"])
    lines.append(L)
out = dict(id=S["id"], fps=60, lang="en", word_aligned_captions=True, title=S["title"], story=S["story"],
           verse=dict(ref=S["verse"]["ref"], card=S["verse"]["card"], translation="Annie Besant (Besant 4th ed., checked 21 Dec 2026)"),
           caption_keywords=S["keywords"], description=S.get("description", ""), lines=lines)
(ep / "script.json").write_text(json.dumps(out, indent=1, ensure_ascii=False)); print(ep / "script.json", sum(len(l[1]) for l in S["lines"]) + len(S["lines"]), "chars")
