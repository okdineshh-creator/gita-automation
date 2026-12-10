#!/usr/bin/env python3
"""Short s044 (ENGLISH): Day three at the gym, and you quit? -> Gita 18.8 (giving up an action as "painful", from fear of
bodily suffering, is a giving up of passion and gains no fruit of giving up).
Idea-object: a HEDGE OF SPARKS: a low band of prickling red sparks at knee height across Arjuna's path. He stops at it and
turns back twice (each time from farther away); on "keep going" he walks straight through and it turns gold behind him.
Sets: seaside_army (opening + loop + walk-through), palace_night (blue, early and after 60%), battlefield, cosmic.
Shot setups copied from build_s037.py (same seaside_army opening grammar). The gym is the narrator's picture."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s044"
FEET = 1425; HEAD = 262
SEA, PAL, BF, CO = 1460, 1470, 1462, 1450            # floors: seaside_army palace_night battlefield cosmic
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
def rel(cl, cw, line, word, lead=0.06): return round(W[line][word] - (W[cl][cw] - lead), 2)
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
FLINCH = {"brow":2.8,"smile":-0.6,"nod":6,"lean":-6}; DET = {"brow":1.2,"smile":0.3,"nod":-2,"lean":3}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
DOWN = {"arm_near":[6,10],"hn":1}; KOPEN = {"arm_near":[60,40],"hn":1}; GUARD = {"arm_near":[-10,140],"hn":2}
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
RED = (1.0, 0.30, 0.22); HOT = (1.0, 0.50, 0.30); GOLD = (1.0, 0.82, 0.45); COOL = (0.80, 0.93, 1.0)
def hedge(x0, x1, y, size=46, step=24, col=RED, gain=2.2, base=0.55, per=0.36, on=None, at_=(), halo=True):
    """the hedge of sparks: a low band of prickling sparks (fast jittery twinkle) + soft halos that make it read as one band"""
    out = []; size = size * 1.9
    n = max(2, int((x1 - x0) / step))
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        out.append({"world":[round(x), y - (i * 37 % 5 - 2) * 7],"size":round(size * (0.8 + 0.4 * ((i * 53) % 7) / 6)),"base":base,
                    "peak":0.9,"period":per * (0.8 + 0.5 * ((i * 31) % 5) / 4),"phase":(i * 0.137) % 1,"color":col,"gain":gain})
    if halo:
        for i in range(0, n + 1, 3):
            x = x0 + (x1 - x0) * i / n
            out.append({"world":[round(x), y],"size":round(size * 3.4),"base":0.34,"peak":0.10,"period":1.7,"phase":i*0.2,"color":col,"gain":1.5})
    for g in out:
        if on: g["on"] = list(on)
        if at_: g["at"] = list(at_); g["flash"] = 0.8
    return out
def crown(who, **k): return dict({"who":who,"joint":"crown","size":100,"base":0.16,"peak":0.6,"period":2.6,"color":COOL}, **k)
KN = 58                                                     # knee height above the floor

# ============ HOOK (seaside_army): he strides up to the hedge, stops, flinches back ============
OPEN_CAST = lambda: [A(x=400, pose="stand", speech=False, adjust=DET,
                      actions=[["walk",0.0,0.9,{"from":400,"to":470}],["pose",0.95,0.35,dict(FLINCH, **GUARD),"soft"]] + BLINK(1.6))]
OPEN_CAM = [[0,520,SEA-190,3.1,920,"lin"],[1,525,SEA-190,3.35,920,"inout"]]
OPEN_FX = lambda: {"glints":hedge(530, 720, SEA - KN, size=56, at_=[1.0])}
shot("day three", 0, "seaside_army", OPEN_CAST(), cam=OPEN_CAM, fx=OPEN_FX(), size="medium")
shot("you quit", at("l01",6), "seaside_army",
     [A(x=470, pose="stand", speech=False, adjust=dict(FLINCH, **GUARD), actions=BLINK(0.4) + [["pose",0.6,0.4,{"brow":3.0,"nod":10},"soft"]])],
     cam=[[0,484,SEA-HEAD+20,5.8,860,"lin"],[1,484,SEA-HEAD+20,6.2,860,"inout"]],
     fx={"glints":hedge(500, 640, SEA - 120, size=60, step=20)}, size="closeup")
# ============ everything aches; it hurts; so you stopped going ============
shot("aches", at("l02",0), "palace_night",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=dict(SAD, **DOWN), actions=[["pose",0.4,0.8,{"nod":16,"brow":-1.2},"soft"]] + BLINK(1.4))],
     cam=[[0,570,PAL,2.3,1560,"lin"],[1,585,PAL-10,2.45,1560,"inout"]],
     fx={"glints":hedge(470, 700, PAL - KN, size=50)}, size="full")
shot("it hurts", at("l02",2), "palace_night",
     [A(x=560, face=-1, pose="stand", speech=False, adjust=dict(TENSE, **DOWN))],
     cam=[[0,560,PAL-90,5.4,960,"lin"],[1,562,PAL-90,5.9,960,"inout"]],
     fx={"glints":hedge(470, 650, PAL - KN, size=58, step=18, at_=[0.2])}, size="insert")
shot("stopped going", at("l02",4), "seaside_army",
     [A(x=560, face=-1, pose="stand", speech=False, adjust=SAD, actions=[["walk",0.1,1.6,{"from":560,"to":400}]])],
     cam=[[0,560,SEA,2.3,1560,"lin"],[1,540,SEA-10,2.4,1560,"inout"]],
     fx={"glints":hedge(600, 790, SEA - KN, size=64)}, size="wide")
# ============ Krishna described this exact quitting; he even quoted the excuse ============
shot("described", at("l03",0), "battlefield",
     [K(x=640, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["open_palms",0.3,0.8,{},"soft"]] + BLINK(1.4))],
     cam=[[0,600,BF-200,3.0,940,"lin"],[1,604,BF-205,3.2,940,"inout"]],
     fx={"glints":hedge(470, 580, BF - KN, size=56) + [crown("krishna", at=[0.4])]}, size="medium")
shot("exact quitting", at("l03",3), "battlefield",
     [A(x=400, pose="stand", speech=False, adjust=dict(WORRY, **DOWN), actions=BLINK(0.6)),
      K(x=740, face=-1, pose="stand", speech=False, adjust=CALM)],
     cam=[[0,570,BF,2.25,1580,"lin"],[1,570,BF-10,2.35,1580,"inout"]],
     fx={"glints":hedge(470, 660, BF - KN, size=60)}, size="wide")
shot("quoted", at("l04",0), "battlefield",
     [K(x=600, face=-1, pose="stand", speech=False, adjust=dict(CALM, **KOPEN), actions=[["pose",0.5,0.5,{"smile":0.9,"nod":-3},"soft"]] + BLINK(1.0))],
     cam=[[0,592,BF-HEAD+10,5.4,840,"lin"],[1,592,BF-HEAD+10,5.8,840,"inout"]],
     fx={"glints":hedge(470, 560, BF - 130, size=52, step=18)}, size="closeup")
# ============ 18.8a: one who gives up an action, saying "it is painful", from fear of bodily suffering ============
PA = rel("l05",0,"l05",7)
shot("one who gives up", at("l05",0), "cosmic",
     [K(x=600, face=-1, pose="stand", actions=[["open_palms",0.2,0.8,{},"soft"]] + BLINK(2.0))],
     cam=[[0,560,CO-200,2.5,960,"lin"],[1,560,CO-200,2.4,960,"out"]],
     fx={"glints":hedge(400, 520, CO - KN, size=60, at_=[PA]) + [crown("krishna", at=[0.3])]}, size="medium")
shot("painful", at("l05",7), "battlefield",
     [A(x=480, pose="stand", speech=False, adjust=dict(FLINCH, **GUARD), actions=[["pose",0.15,0.3,{"brow":3.2,"lean":-8},"soft"]] + BLINK(0.9))],
     cam=[[0,494,BF-HEAD+20,5.6,860,"lin"],[1,494,BF-HEAD+20,5.2,860,"out"]],
     fx={"glints":hedge(500, 640, BF - 125, size=66, step=18, at_=[0.15], gain=2.6)}, size="closeup")
shot("out of fear", at("l06",0), "battlefield",
     [A(x=520, face=-1, pose="stand", speech=False, adjust=dict(WORRY, **GUARD), actions=[["walk",0.2,1.3,{"from":520,"to":380}]]),
      K(x=760, face=-1, pose="stand", speech=False, adjust=CALM, actions=BLINK(1.2))],
     cam=[[0,560,BF,2.3,1560,"lin"],[1,550,BF-10,2.4,1560,"inout"]],
     fx={"glints":hedge(560, 700, BF - KN, size=60)}, size="full")
shot("bodily suffering", at("l06",3), "seaside_army",
     [A(x=480, pose="stand", speech=False, adjust=dict(TENSE, **DOWN))],
     cam=[[0,540,SEA-80,4.2,1100,"lin"],[1,550,SEA-80,4.5,1100,"inout"]],
     fx={"glints":hedge(520, 660, SEA - KN, size=64, step=16, at_=[0.4], gain=2.6)}, size="insert")
# ============ 18.8b: that giving up is of passion, and he does not gain the fruit of giving up ============
shot("of passion", at("l07",0), "palace_night",
     [A(x=440, pose="stand", speech=False, adjust=dict(TENSE, **DOWN), actions=BLINK(1.0))],
     cam=[[0,500,PAL-190,3.2,920,"lin"],[1,505,PAL-190,3.45,920,"inout"]],
     fx={"glints":hedge(500, 640, PAL - KN, size=60, col=HOT, at_=[rel("l07",0,"l07",5)])}, size="medium")
shot("not gain", at("l08",0), "battlefield",
     [K(x=620, face=-1, pose="stand", adjust=dict(CALM, **KOPEN), actions=BLINK(0.9) + [["pose",1.0,0.5,{"nod":5},"soft"]])],
     cam=[[0,600,BF-HEAD+40,4.2,900,"lin"],[1,604,BF-HEAD+40,4.5,900,"inout"]],
     fx={"glints":hedge(470, 560, BF - 150, size=46, gain=1.6) + [crown("krishna", size=80, base=0.12)]}, size="medium")
FR = rel("l08",5,"l08",6)
shot("the fruit", at("l08",5), "cosmic",
     [A(x=430, pose="stand", speech=False, adjust=dict(SAD, **DOWN), actions=[["pose",FR + 0.3,0.6,{"nod":14,"brow":-1.0},"soft"]])],
     cam=[[0,520,CO-170,2.7,960,"lin"],[1,520,CO-170,2.85,960,"inout"]],
     fx={"glints":hedge(470, 560, CO - KN, size=54) +
         [{"world":[640, CO - 230],"size":220,"base":0.9,"peak":0.3,"period":2.0,"color":GOLD,"gain":2.4,"on":[0.0, FR + 0.9]},
          {"world":[640, CO - 230],"size":560,"base":0.30,"peak":0.1,"period":2.0,"color":GOLD,"gain":1.6,"on":[0.0, FR + 0.9]}]}, size="medium")
# ============ notice the excuse: "it is painful" -- the same words as yours ============
shot("notice", at("l09",0), "seaside_army",
     [A(x=440, pose="stand", speech=False, adjust=dict(WORRY, **DOWN), actions=[["pose",0.6,0.5,{"nod":3,"brow":1.6},"soft"]] + BLINK(1.3))],
     cam=[[0,520,SEA-200,3.3,900,"lin"],[1,516,SEA-200,3.05,900,"out"]],
     fx={"glints":hedge(500, 690, SEA - KN, size=58, at_=[rel("l09",0,"l09",3)])}, size="medium")
shot("same words", at("l09",6), "palace_night",
     [A(x=560, face=-1, pose="stand", speech=False, adjust=dict(CALM, **DOWN), actions=BLINK(0.4) + [["pose",0.6,0.6,{"smile":0.8,"nod":-3},"soft"]])],
     cam=[[0,548,PAL-HEAD+10,5.8,840,"lin"],[1,548,PAL-HEAD+10,6.3,840,"inout"]],
     fx={"glints":hedge(400, 520, PAL - 140, size=50, step=18)}, size="closeup")
# ============ just sore? my reading: that is the moment... (still breath) ...to keep going: BIG MOMENT ============
shot("just sore", at("l10",0), "seaside_army",
     [A(x=360, pose="stand", speech=False, adjust=dict(CALM, **DOWN), actions=BLINK(1.2))],
     cam=[[0,520,SEA,2.25,1580,"lin"],[1,530,SEA-10,2.35,1580,"inout"]],
     fx={"glints":hedge(540, 760, SEA - KN, size=64)}, size="wide")
KG = rel("l10",4,"l10",9)                                       # "keep", shot-relative
GO = [KG - 0.25, 99]
shot("keep going", at("l10",4), "seaside_army",
     [A(x=420, pose="stand", speech=False, adjust=dict(DET, **DOWN),
        actions=[["walk",KG - 0.55,1.7,{"from":420,"to":680}],["pose",KG + 0.4,0.6,dict(HAPPY, **DOWN),"soft"]])],
     cam=[[0,520,SEA-120,2.6,1100,"lin"],[1,600,SEA-120,2.75,1100,"inout"]],
     fx={"glints":hedge(470, 640, SEA - KN, size=64, on=[0, KG + 0.05]) + hedge(470, 640, SEA - KN, size=70, col=GOLD, gain=2.4, on=GO, at_=[KG + 0.1])},
     size="full", after=[["bloom",KG,1.8,540,1100,700,0.30]])
# ============ honesty: a real injury or illness is different; rest for that ============
shot("real injury", at("l11",0), "palace_night",
     [A(x=440, pose="stand", speech=False, adjust=dict(CALM, **DOWN), actions=[["pose",0.6,0.5,{"nod":-2},"soft"]] + BLINK(1.8))],
     cam=[[0,520,PAL-150,2.6,1040,"lin"],[1,510,PAL-150,2.8,1040,"inout"]],
     fx={"glints":hedge(520, 640, PAL - KN, size=46, col=GOLD, gain=1.6, base=0.35)}, size="medium")
shot("rest", at("l11",7), "palace_night",
     [A(x=560, face=-1, pose="stand", speech=False, adjust=dict(CALM, eye=1.0), actions=BLINK(0.5) + [["pose",0.7,0.6,{"smile":0.8,"nod":-3},"soft"]])],
     cam=[[0,546,PAL-HEAD+6,5.6,820,"lin"],[1,546,PAL-HEAD+6,6.1,820,"inout"]],
     fx={"glints":hedge(420, 520, PAL - 120, size=44, col=GOLD, gain=1.4, base=0.3)}, size="closeup")
# ============ tomorrow, ten minutes, walk through the ache (resolved: gold, small, dim) ============
shot("tomorrow", at("l12",0), "battlefield",
     [A(x=500, pose="stand", speech=False, adjust=dict(DET, **DOWN), actions=[["pose",0.5,0.7,dict(HAPPY, **DOWN),"soft"]] + BLINK(1.1))],
     cam=[[0,506,BF-HEAD+40,4.4,900,"lin"],[1,506,BF-HEAD+40,4.7,900,"inout"]],
     fx={"glints":hedge(560, 640, BF - 150, size=44, col=GOLD, gain=1.6)}, size="medium")
shot("walk through", at("l12",6), "seaside_army",
     [A(x=380, pose="stand", speech=False, adjust=dict(HAPPY, **DOWN), actions=[["walk",0.1,2.0,{"from":380,"to":620}]])],
     cam=[[0,460,SEA,2.4,1560,"lin"],[1,560,SEA-10,2.5,1560,"inout"]],
     fx={"glints":hedge(470, 600, SEA - KN, size=48, col=GOLD, gain=1.3, base=0.3)}, size="full")
# ============ verse card (plain dark, >= 7.5 s) + loop ============
shot("card", at("l13",0,0.3), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,FEET+170,"lin"],[1,540,CO,1.62,FEET+170,"inout"]], verse_card="l13",
     fx={"spark":{"size":22,"color":GOLD,"flutter":2,"trail":0.2,"gain":0.8,"path":[[0,560,1150],[7.5,600,900,{"ease":"inout"}]]}}, after=[["bloom",0.0,3.2,540,1100,520,0.14]])
S.append({"name":"loop","at": round((TL["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,525,SEA-190,3.35,920,"lin"],[0.9,520,SEA-190,3.1,920,"inout"],[1,520,SEA-190,3.1,920,"lin"]],
              "glints":hedge(530, 720, SEA - KN, size=56)}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
