#!/usr/bin/env python3
"""English caption chunks (<=3-4 words) pinned to Hindi word times. Writes captions.json for finish3."""
import json, re, sys
from pathlib import Path
WEAK = {"the","a","an","to","of","in","and","by","is","it","this","your","as","what","just","my","his","its","on","at","or","but","so","with","for","gave","feels","can","be"}
def chunks(en, n=3, hard=5):
    """Short phrase chunks: break on punctuation, never leave a weak word dangling at the end of a chunk."""
    out=[]; cur=[]
    for w in en.split():
        cur.append(w)
        end = bool(re.search(r"[,.?!;:…]$", w))
        bare = re.sub(r"\W","",w).lower()
        if re.search(r"[.?!…]$", w) or (end and len(cur)>=2) or (len(cur)>=n and bare not in WEAK) or len(cur)>=hard: out.append(" ".join(cur)); cur=[]
    if cur:
        if out and (len(cur)==1 or len(out[-1].split())+len(cur)<=4): out[-1]+=" "+" ".join(cur)
        else: out.append(" ".join(cur))
    return out
def main(ep):
    ep=Path(ep); sc=json.loads((ep/"script.json").read_text(encoding="utf-8")); tl=json.loads((ep/"timeline.json").read_text(encoding="utf-8"))
    by={l["id"]:l for l in tl["lines"]}; caps={}
    for l in sc["lines"]:
        if l.get("verse_card"): continue
        cs=chunks(l["en"]); nh=len(by[l["id"]]["words"])
        idx=sorted({min(nh-1, round(i*nh/len(cs))) for i in range(len(cs))})
        while len(idx)<len(cs): cs[-2:]=[" ".join(cs[-2:])]          # fewer Hindi words than chunks: merge
        caps[l["id"]]=[[c,i] for c,i in zip(cs,idx)]
    for l in sc["lines"]:
        if l.get("verse_card"): caps[l["id"]]=[[c, min(len(by[l["id"]]["words"])-1, k)] for k,c in enumerate(["​"])]  # card shows the text; no caption
    (ep/"captions.json").write_text(json.dumps(caps,ensure_ascii=False,indent=1),encoding="utf-8"); print("captions", sum(len(v) for v in caps.values()))
if __name__=="__main__": main(sys.argv[1])
