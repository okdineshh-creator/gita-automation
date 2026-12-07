#!/usr/bin/env python3
"""Draft timeline from script lines (no voice yet): ~2.6 Hindi words/s, so shots can be built frame-first.
Replaced by the real word timings once the voice-over exists."""
import json, sys, math, unicodedata
from pathlib import Path
def toks(text):
    out=[]
    for raw in text.replace("…","… ").split():
        w="".join(c for c in raw if not unicodedata.category(c).startswith("P"))
        if w: out.append((w, raw))
    return out
def main(ep):
    ep=Path(ep); sc=json.loads((ep/"script.json").read_text(encoding="utf-8"))
    t=0.30; lines=[]
    for i,l in enumerate(sc["lines"]):
        ws=[]; t0=t
        for w,raw in toks(l["text"]):
            d=0.20+0.045*len(w)
            ws.append({"text":w,"start":round(t,3),"end":round(t+d,3)}); t+=d+0.05
            if raw.endswith(("।","?","…",",","—")): t+=0.22
        lines.append({"id":l["id"],"who":l["who"],"text":l["text"],"start":round(t0,3),"end":round(ws[-1]["end"],3),"words":ws})
        gap=l.get("gap",0.35)
        if l.get("verse_card"): gap=max(gap, 7.8-(t-t0))
        t+=gap if i<len(sc["lines"])-1 else max(0.0, (9.0-(t-t0)) if l.get("verse_card") else 0)
    total=math.ceil((t+0.9)*30)/30
    (ep/"timeline.json").write_text(json.dumps({"duration":total,"lines":lines,"note":"DRAFT timing"},ensure_ascii=False,indent=1),encoding="utf-8")
    print("draft duration",total)
if __name__=="__main__": main(sys.argv[1])
