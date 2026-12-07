"""Quick stills: build a throwaway episode from a list of shot dicts and render chosen frames to a contact sheet."""
import sys, json, os, shutil
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
def film_for(shots, dur_each=4.0, scale=0.5, src="s001", name="_quick"):
    ep = ROOT/"episodes"/name; ep.mkdir(exist_ok=True)
    for f in ("timeline.json","script.json"): shutil.copy(ROOT/"episodes"/src/f, ep/f)
    S=[]
    for i,s in enumerate(shots):
        s=dict(s); s["at"]= round(i*dur_each*60)/60; S.append(s)
    S.append({"name":"loop","at":round(len(shots)*dur_each*60)/60,"loop":True})
    (ep/"shots.json").write_text(json.dumps({"shots":S},ensure_ascii=False))
    ga_env.setup(ep,60,scale); ga_env.patch_layout()
    import render3
    film,_=render3.load_film(ep); return film
def sheet(frames, out, cols=6, labels=None):
    from PIL import Image, ImageDraw
    h,w=frames[0].shape[:2]; rows=-(-len(frames)//cols)
    im=Image.new("RGB",(cols*(w+4),rows*(h+4)),(30,30,30)); d=ImageDraw.Draw(im)
    for n,f in enumerate(frames):
        x,y=(n%cols)*(w+4),(n//cols)*(h+4); im.paste(Image.fromarray(f),(x,y))
        if labels: d.text((x+6,y+6),str(labels[n]),fill=(255,255,0))
    im.save(out,quality=85)
