#!/usr/bin/env python3
"""Short s019 shot plan: guilt over one old mistake -> Gita 4.36-4.37 (even the most sinful crosses over on the raft of wisdom).
Idea-object: a RAFT OF LIGHT, a thin white crescent (an arc of small white points) floating on dark red glints.
Frame 1: Arjuna sits up in bed, dark red glints rise around the bed like water; he stares into them. The crescent
appears under him, carries him across, and the red sinks behind. No boat hull, no props (glints only).
The man he apologises to is an unnamed modern illustration, not a Mahabharata event. Voice recorded first."""
import json, sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s019"
FEET = 1425; HEAD = 262
SEA, BED, ASH, COS = 1460, 1470, 1450, 1450          # floors: seaside_army, bedchamber, forest_ashram, cosmic
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
M = lambda **k: {"character":"dhrishtadyumna","scale":2.0,"speech":False, **k}    # the unnamed man he hurt
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
HEADIN = {"arm_near":[120,150],"hn":4,"nod":18,"lean":5,"brow":1.0}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
RED = (0.86, 0.10, 0.07); DRED = (0.62, 0.05, 0.05); WHITE = (1.0, 0.97, 0.92); COOL = (0.80, 0.93, 1.0); WARM = (1.0, 0.72, 0.34)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6}, **k)
def water(x0, x1, y, n=7, rows=2, rise=0.0, size=60, gain=1.2, off=None, dy=34, **k):
    """the dark red water of guilt: rows of red points shimmering; with rise>0 each higher row appears later (water rising);
    off=t makes every point sink away from t (staggered)."""
    out = []
    for r in range(rows):
        for i in range(n):
            u = i / max(1, n - 1); px = x0 + (x1 - x0) * u + (17 if r % 2 else 0); py = y - r * dy + 6 * math.sin(i * 1.7 + r)
            g = {"world":[round(px), round(py)],"size":1.35 * size * (1 - 0.12 * r),"base":1.0,"peak":0.6,"period":1.6 + 0.37 * ((i + r) % 4),
                 "phase":((i * 0.29 + r * 0.41) % 1),"color":RED if (i + r) % 3 else DRED,"gain":gain * 1.6}
            a = rise * r + 0.05 * i * (rise > 0)
            b = 99 if off is None else off + 0.06 * i + 0.1 * r
            if a > 0 or off is not None: g["on"] = [a, b]
            g.update(k); out.append(g)
    return out
def raft(cx, cy, w=200, n=9, on=0.0, step=0.06, size=34, who=None, **k):
    """the raft of light: a thin white crescent (ends a little higher than the middle). who=... tracks it under that figure."""
    out = []
    for i in range(n):
        u = 2 * i / (n - 1) - 1; px = cx + u * w / 2; py = cy - 22 * u * u
        g = {"size":size * (1.15 - 0.35 * abs(u)),"base":1.0,"peak":0.3,"period":2.8,"phase":(i * 0.13) % 1,"color":WHITE,"gain":1.7}
        if who: g.update({"who":who,"joint":"heart","dx":round(px),"dy":round(py)})
        else: g["world"] = [round(px), round(py)]
        if on > 0: g["on"] = [on + step * abs(u) * (n // 2), 99]
        g.update(k); out.append(g)
    return out
def fire(x, y, g=None, size=90, **k):
    d = {"shape":"flame","size":size,"flutter":1.2,"orbit":0,"trail":0.06,"color":WARM,"path":[[0,x,y],[30,x,y]]}
    if g: d["gkeys"] = g
    d.update(k); return d
def drift(path, **k):
    d = {"size":24,"flutter":2,"trail":0.5,"color":WHITE,"path":path}; d.update(k); return d
KH = lambda dx=30, dy=-44: {"who":"krishna","joint":"hand","dx":dx,"dy":dy}
CX = 560; CY = 1383                                   # couch: lying / sitting-up Arjuna
BX = 820; BHY = 1225; BST = ["stool", BX, 1412, 74]   # sitting on the bed end (s007 geometry)
SIT = lambda **k: A(x=BX, support="stool", pose="sit", speech=False, **k)
FTX = 0   # raft under a standing figure: heart -> feet offset (set below after debug)
RF = 205

# ============ HOOK: sits up in bed, the red rises ============
OPEN_CAM = [[0,548,1340,2.9,1100,"lin"],[1,556,1340,3.05,1100,"inout"]]
OPEN_CAST = lambda: [A(x=CX, support="couch", y=CY, pose="lie", speech=False, adjust={"eye":1.0,"brow":2.0},
                       actions=[["sit_up",0.05,0.7,{},"big"],["pose",0.8,0.5,dict(WORRY, nod=14, brow=2.5),"soft"]] + BLINK(1.6))]
OPEN_FX = lambda: water(440, 740, 1445, n=6, rows=3, rise=0.3, size=80, gain=1.5, dy=40)
shot("sits up", 0, "bedchamber", OPEN_CAST(), cam=OPEN_CAM, fx={"glints":OPEN_FX()}, size="medium")
shot("every night", at("l01",3), "bedchamber",
     [A(x=CX, support="couch", y=CY, pose="sit_up", speech=False, adjust=dict(SAD, eye=1.0))],
     cam=[[0,640,BED,1.2,FEET+60,"lin"],[1,600,BED,1.1,FEET+60,"out"]],
     fx={"glints":water(250, 1000, 1455, n=10, rows=3, size=90, gain=1.4, dy=46)})
shot("same reel", at("l01",6), "bedchamber",
     [A(x=CX, support="couch", y=CY, pose="sit_up", speech=False, adjust=dict(TENSE, eye=1.0), actions=[["pose",0.3,0.4,{"nod":16}]] + BLINK(0.9))],
     cam=[[0,560,1220,4.4,900,"lin"],[1,560,1220,4.9,900,"inout"]], size="medium",
     fx={"glints":water(470, 680, 1330, n=4, rows=2, size=40, gain=1.3, dy=40)})
shot("krishna said", at("l01",12), "cosmic",
     [K(x=540, pose="stand", actions=[["pose",0.1,0.6,{"smile":0.8,"nod":4},"soft"]] + BLINK(1.2))],
     cam=[[0,540,COS-200,2.4,900,"lin"],[1,540,COS-215,2.8,900,"inout"]], size="medium",
     fx={"glints":[crown("krishna", color=COOL, at=[0.5])] + raft(540, COS-120, w=170, on=0.4, size=30)},
     after=[["bloom",0.4,1.2,540,1000,460,0.18]])
shot("cross over", at("l01",16), "seaside_army",
     [A(x=480, pose="stand", speech=False, adjust=dict(WORRY, nod=-6), actions=[["pose",1.4,0.6,{"nod":-12,"brow":0.3,"smile":0.3},"soft"]])],
     cam=[[0,500,SEA,1.5,FEET,"lin"],[1,500,SEA,1.3,FEET,"out"]],
     fx={"glints":water(260, 760, SEA+10, n=8, rows=2, size=70, gain=1.3) + raft(0, RF, w=230, who="arjuna", on=1.45, size=40)})
# ============ eyes closed, that day again ============
shot("close eyes", at("l02",0), "bedchamber",
     [A(x=CX, support="couch", y=CY, pose="lie", speech=False, adjust={"eye":1.0,"brow":1.5}, actions=[["pose",0.4,0.5,{"eye":0.0,"brow":2.5},"soft"]])],
     cam=[[0,480,1340,3.0,1120,"lin"],[1,470,1345,3.3,1120,"inout"]], size="medium",
     fx={"glints":water(380, 640, 1420, n=6, rows=2, rise=0.5, size=50, gain=1.4)})
shot("that day", at("l02",4), "forest_ashram",
     [A(x=520, face=-1, pose="stand", speech=False, adjust=TENSE, actions=[["pose",0.2,0.5,{"lean":7,"nod":16},"soft"]])],
     cam=[[0,520,ASH-150,3.0,1000,"lin"],[0.25,525,ASH-150,2.6,1000,"whip_out"],[1,525,ASH-150,2.5,1000,"inout"]],
     fx={"blur_q":1,"glints":water(330, 720, ASH+5, n=6, rows=2, size=64, gain=1.5)})
shot("never good", at("l02",9), "bedchamber",
     [SIT(adjust=dict(HEADIN, nod=14), actions=[["pose",0.3,1.0,{"nod":22,"lean":6},"soft"]])],
     cam=[[0,760,BED,1.6,FEET,"lin"],[1,790,BED,1.75,FEET,"inout"]], before=[BST],
     fx={"glints":water(600, 1020, 1450, n=7, rows=3, rise=0.25, size=64, gain=1.4)})
# ============ listen ============
shot("listen", at("l03",0), "bedchamber",
     [SIT(adjust=dict(HEADIN, nod=20), actions=[["pose",0.2,0.8,{"nod":-4,"arm_near":[40,40],"hn":1,"lean":0,"brow":0.8},"soft"]] + BLINK(1.2))],
     cam=[[0,BX+6,BHY,4.6,860,"lin"],[1,BX+6,BHY,5.2,860,"inout"]], size="medium",
     fx={"glints":water(BX-90, BX+120, BHY+90, n=4, rows=1, size=40, gain=1.0) + [{"world":[BX+120,BHY-40],"size":70,"base":0.2,"peak":0.9,"period":9,"at":[0.6],"flash":1.0,"color":WHITE}]})
shot("told arjuna", at("l03",3), "seaside_army",
     [A(x=380, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.4,0.6,{"nod":2},"soft"]]),
      K(x=640, face=-1, pose="stand", speech=False, actions=[["pose",0.3,0.6,{"smile":0.8,"nod":4},"soft"]])],
     cam=[[0,520,SEA,1.05,FEET+40,"lin"],[1,510,SEA,1.15,FEET+40,"inout"]],
     fx={"glints":water(150, 900, SEA+20, n=10, rows=2, size=80, gain=1.3) + [crown("krishna", color=COOL, size=110, at=[0.5])]})
# ============ Krishna 4.36 ============
shot("even if", at("l04",0), "seaside_army",
     [K(x=560, face=-1, pose="stand", actions=[["open_palms",0.2,0.8,{},"soft"],["pose",1.2,0.5,{"smile":0.7,"nod":-3}]])],
     cam=[[0,570,SEA-190,2.6,940,"lin"],[1,575,SEA-200,2.95,940,"inout"]], size="medium",
     fx={"glints":[crown("krishna", color=COOL, at=[0.5])] + raft(560, SEA-110, w=150, on=0.6, size=26)})
shot("worst sinner", at("l04",5), "seaside_army",
     [A(x=420, pose="stand", speech=False, adjust=dict(WORRY, eye=1.0, brow=2.0), actions=[["pose",0.4,0.5,{"nod":14,"brow":2.6},"soft"]] + BLINK(1.0))],
     cam=[[0,428,SEA-HEAD+4,5.6,820,"lin"],[1,428,SEA-HEAD+4,6.2,820,"inout"]], size="medium",
     fx={"glints":water(330, 520, SEA-HEAD+130, n=4, rows=1, size=34, gain=1.2)})
shot("raft of wisdom", at("l04",12), "seaside_army",
     [A(x=480, pose="stand", speech=False, adjust=dict(WORRY, nod=10), actions=[["pose",0.5,0.8,{"nod":-10,"brow":0.2,"smile":0.4},"soft"]])],
     cam=[[0,480,SEA,1.25,FEET+60,"lin"],[0.35,480,SEA-60,2.0,FEET-20,"whip_in"],[1,480,SEA-60,2.2,FEET-20,"inout"]],
     fx={"blur_q":1,"glints":water(200, 780, SEA+15, n=9, rows=2, size=80, gain=1.3) + raft(0, RF, w=250, who="arjuna", on=0.45, size=46)},
     after=[["bloom",0.5,1.2,480,1300,420,0.2]])
shot("carried", at("l04",16), "seaside_army",
     [A(x=360, pose="stand", speech=False, adjust=CALM, actions=[["walk",0.0,1.4,{"from":360,"to":600}],["pose",1.3,0.5,{"smile":0.9,"nod":-4},"soft"]])],
     cam=[[0,380,SEA-120,2.1,1100,"lin"],[1,600,SEA-120,2.1,1100,"inout"]], size="medium",
     fx={"glints":water(240, 760, SEA+12, n=9, rows=1, size=56, gain=1.2, off=0.6) + raft(0, RF, w=220, who="arjuna", size=42)})
# ============ Krishna 4.37: fire turns wood to ash ============
FIREX = 700
shot("burning fire", at("l05",0), "forest_ashram",
     [K(x=500, pose="stand", actions=[["pose",0.1,0.6,{"smile":0.6,"nod":4},"soft"]] + BLINK(1.4))],
     cam=[[0,560,ASH,1.6,FEET,"lin"],[1,590,ASH,1.75,FEET,"inout"]],
     fx={"spark":fire(FIREX, ASH-30, [[0,1.0],[1.0,1.4]], size=100), "glints":[crown("krishna", color=COOL, at=[0.6])]},
     after=[["bloom",0.0,1.2,FIREX,1380,320,0.2]])
shot("wood to ash", at("l05",3), "forest_ashram",
     [K(x=500, pose="stand", speech=False)],
     cam=[[0,FIREX,ASH-40,4.6,1000,"lin"],[1,FIREX,ASH-40,5.2,1000,"inout"]], size="medium",
     fx={"spark":fire(FIREX, ASH-30, [[0,1.3],[1.6,0.5]], size=64),
         "glints":water(FIREX-70, FIREX+70, ASH-10, n=5, rows=1, size=26, gain=1.1, off=0.9)})
shot("fire of wisdom", at("l05",9), "cosmic",
     [K(x=540, pose="stand", actions=[["open_palms",0.2,0.8,{},"soft"],["pose",1.3,0.5,{"nod":-4,"smile":0.7}]])],
     cam=[[0,540,COS,1.15,FEET+120,"lin"],[1,540,COS,1.35,FEET+120,"inout"]],
     fx={"spark":fire(540, COS-150, [[0,0.4],[1.0,1.5]], size=56, color=WHITE), "glints":[crown("krishna", color=COOL, at=[0.4])]},
     after=[["bloom",0.0,1.4,540,1100,520,0.18]])
shot("all ash", at("l05",14), "bedchamber",
     [SIT(adjust=dict(SAD, nod=10), actions=[["pose",0.5,1.0,{"nod":-8,"brow":0.2,"smile":0.3,"lean":0},"soft"]])],
     cam=[[0,700,BED,1.15,FEET+60,"lin"],[1,690,BED,1.25,FEET+60,"inout"]], before=[BST],
     fx={"glints":water(400, 1080, 1455, n=10, rows=3, size=76, gain=1.3, off=0.2) + raft(BX-20, 1440, w=240, on=0.9, size=40)})
# ============ understanding, not forgetting ============
shot("notice", at("l06",0), "forest_ashram",
     [A(x=480, pose="stand", speech=False, adjust=dict(WORRY, eye=1.0), actions=[["pose",0.3,0.6,{"brow":0.4,"nod":-3},"soft"]] + BLINK(1.4))],
     cam=[[0,486,ASH-HEAD+4,5.4,820,"lin"],[1,486,ASH-HEAD+4,6.0,820,"inout"]], size="medium",
     fx={"glints":[{"world":[560,ASH-HEAD-30],"size":60,"base":0.5,"peak":0.6,"period":2.2,"color":WHITE}] + water(400, 560, ASH-HEAD+150, n=3, rows=1, size=30, gain=1.0)})
shot("understanding", at("l06",6), "seaside_army",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.3,0.8,{"nod":-6,"smile":0.6},"soft"]])],
     cam=[[0,600,SEA-150,2.6,1040,"lin"],[1,600,SEA-160,2.85,1040,"inout"]], size="medium",
     fx={"glints":water(420, 800, SEA+12, n=6, rows=1, size=44, gain=0.9) + raft(0, RF, w=240, who="arjuna", size=44)})
# ============ repair: ask forgiveness, fix it ============
shot("you hurt", at("l07",0), "forest_ashram",
     [A(x=400, pose="stand", speech=False, adjust=dict(WORRY, nod=10), actions=[["namaste",0.6,0.9,{},"soft"]]),
      M(x=660, face=-1, pose="stand", adjust={"brow":1.5,"smile":-0.4}, actions=[["pose",1.6,0.6,{"brow":0.4,"smile":0.2},"soft"]])],
     cam=[[0,530,ASH-170,2.0,1000,"lin"],[1,530,ASH-180,2.2,1000,"inout"]], size="medium",
     fx={"glints":[{"world":[530,ASH-150],"size":70,"base":0.6,"peak":0.5,"period":1.8,"color":RED,"on":[0,1.4]},
                   {"world":[530,ASH-150],"size":70,"base":0.8,"peak":0.4,"period":2.6,"color":WHITE,"on":[1.3,99]}]})
shot("fix it", at("l07",6), "forest_ashram",
     [M(x=420, pose="stand", adjust=HAPPY, actions=[["pose",0.3,0.6,{"nod":6},"soft"]]),
      A(x=700, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["open_palms",0.2,0.8,{},"soft"]])],
     cam=[[0,560,ASH,1.3,FEET+40,"lin"],[1,600,ASH,1.4,FEET+40,"out"]],
     fx={"glints":raft(560, ASH-10, w=260, on=0.3, size=40)})
shot("reel off", at("l07",10), "bedchamber",
     [SIT(adjust=dict(WORRY, nod=12), actions=[["pose",0.4,0.8,{"nod":-6,"brow":0.2,"smile":0.4,"lean":0},"soft"]])],
     cam=[[0,800,1300,2.5,1060,"lin"],[1,795,1300,2.7,1060,"inout"]], before=[BST], size="medium",
     fx={"glints":water(640, 980, 1440, n=6, rows=2, size=60, gain=1.4, off=0.35) + raft(BX-10, 1445, w=260, on=0.6, size=44)})
# ============ one day, not the whole story ============
shot("one day", at("l08",0), "seaside_army",
     [A(x=360, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.4,0.8,{"nod":-8,"smile":0.9},"soft"]])],
     cam=[[0,560,SEA,1.15,FEET+90,"lin"],[1,600,SEA,1.0,FEET+90,"out"]],
     fx={"glints":raft(0, RF, w=250, who="arjuna", size=52) + water(560, 900, SEA+15, n=4, rows=1, size=40, gain=0.6)})
shot("whole story", at("l08",6), "forest_ashram",
     [A(x=500, pose="stand", speech=False, adjust=dict(CALM, smile=1.0), actions=[["pose",0.1,0.5,{"nod":-4}]] + BLINK(0.8))],
     cam=[[0,506,ASH-HEAD+4,5.8,820,"lin"],[1,506,ASH-HEAD+4,6.4,820,"inout"]], size="medium",
     fx={"glints":[{"world":[580,ASH-HEAD+120],"size":50,"base":0.7,"peak":0.4,"period":2.4,"color":WHITE}]})
# ============ verse card (one dark shot) + loop ============
shot("card", at("l09",0,0.86), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,COS,1.5,FEET+170,"lin"],[1,540,COS,1.62,FEET+170,"inout"]], verse_card="l09",
     fx={"glints":raft(0, RF, w=230, who="arjuna", size=40, gain=0.8), "spark":drift([[0,560,1150],[7.5,600,900,{"ease":"inout"}]], size=20)},
     after=[["bloom",0.0,3.2,540,1100,520,0.16]])
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,560,1340,3.2,1100,"lin"],[0.9,548,1340,2.9,1100,"inout"],[1,548,1340,2.9,1100,"lin"]], "glints":OPEN_FX()}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
