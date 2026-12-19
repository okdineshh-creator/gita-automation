#!/usr/bin/env python3
"""Short s047 (ENGLISH): Two hours later, and you're still fuming? -> Gita 5.20 (one whose understanding is firm and
undeluded, a knower of Brahman resting in Brahman, does not rejoice on getting the pleasant nor grieve on the unpleasant).
Idea-object: TWO MOTES, one gold (the pleasant) at his shoulder, one red burr (the unpleasant) on his chest. The red one
lands and swells as he stares at it; the gold one lifts him; through the middle they arrive in turn and he swings with
each; on "unpleasant" both land together, he looks once, and both slide off. The cab, wifi and queue are modern
illustration, not a Mahabharata event; the man who cuts in is unnamed. Sets: dwaraka (opening + loop), seaside_army,
forest_clearing, cosmic. Structure copied from build_s045.py / build_s046.py."""
import json, sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s047"
FEET = 1425; HEAD = 262
FL = {"split":1462,"battlefield":1458,"dwaraka":1458,"bedchamber":1470,"palace_night":1470,"gold_army":1470,"seaside_army":1460,
      "cosmic":1450,"forest_clearing":1450,"forest_ashram":1450}     # floors as used by build_s037..s045
TLP = EP/"timeline.json"
if not TLP.exists(): TLP = EP/"timeline.draft.json"          # draft timing until the voice exists
TL = json.loads(TLP.read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
def at(line, word=0, lead=0.06): return {"line": line, "word": min(word, len(W[line]) - 1), "lead": lead}
def rel(cl, cw, line, word, lead=0.06): return round(W[line][min(word, len(W[line]) - 1)] - (W[cl][min(cw, len(W[cl]) - 1)] - lead), 2)
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
G = lambda who, **k: {"character":who,"scale":2.0,"speech":False, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
SHAME = {"brow":1.4,"smile":-0.7,"nod":16,"lean":3}; PROUD = {"smile":0.9,"nod":-6,"brow":0.2,"lean":-2}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
PALM = {"arm_near":[38,92],"hn":1}; SIDE = {"arm_near":[6,10],"hn":1}; BACK = {"arm_near":[-40,-20],"hn":0}
KPALM = {"arm_near":[80,16],"hn":1}; ASK = {"arm_near":[60,40],"hn":1}; CHEST = {"arm_near":[-10,150],"hn":1}
REACH = {"arm_near":[70,60],"hn":2}; FIST = {"arm_near":[20,40],"hn":0}
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
def cam_med(x, set_, z=4.4, dz=0.3, dx=4, sy=960, fy=235):   # medium: waist-up framing on a standing figure
    f = FL[set_]; return [[0,x,f-fy,z,sy,"lin"],[1,x+dx,f-fy-2,z+dz,sy,"inout"]]
def cam_cu(x, set_, z=5.8, dz=0.4, sy=860):           # true face close-up (standing figure)
    f = FL[set_]; return [[0,x,f-HEAD+30,z,sy,"lin"],[1,x,f-HEAD+30,z+dz,sy,"inout"]]
def cam_full(x, set_, z=2.35, dz=0.1, dx=-5):         # full figure / two-shot
    f = FL[set_]; return [[0,x,f,z,FEET,"lin"],[1,x+dx,f-8,z+dz,FEET,"inout"]]
def cam_wide(x, set_, z=2.2, dz=0.1, dx=10):          # wide: zoom >= 2.2, floor at ~78-85%
    f = FL[set_]; return [[0,x,f,z,FEET+20,"lin"],[1,x+dx,f-8,z+dz,FEET+20,"inout"]]
def cam_ins(x, y, z=9.0, dz=0.4):                     # insert on a world point
    return [[0,x,y,z,960,"lin"],[1,x,y,z+dz,960,"inout"]]
def halo(src, size, col, base=0.5, gain=1.4, **k):
    g = dict(src); g.update(size=size, base=base, peak=0.15, period=2.2, color=col, gain=gain, **k); return g
def orb(src, r, col, base=0.95, gain=2.6, on=None, at_=(), core=True):
    """ONE big solid light: a hot core + two soft halos (radius r world px)."""
    out = []
    if core: out.append(dict(src, size=round(r*4.8), base=base, peak=0.35, period=1.6, color=(1.0,1.0,0.97), gain=gain))
    out.append(dict(src, size=round(r*7.8), base=0.75, peak=0.2, period=1.9, color=col, gain=gain*0.8))
    out.append(dict(src, size=round(r*15.0), base=0.30, peak=0.1, period=2.6, color=col, gain=1.2))
    for g in out:
        if on: g["on"] = list(on)
        if at_: g["at"] = list(at_); g["flash"] = 0.9
    return out
def crown(who, **k): return dict({"who":who,"joint":"crown","size":100,"base":0.16,"peak":0.6,"period":2.6,"color":(0.80,0.93,1.0)}, **k)
def card_and_loop(card_line, last_line, last_word, set_card, loop_cam, loop_fx):
    shot("card", at(last_line, last_word, 0.3), set_card,
         [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
         cam=[[0,540,FL[set_card],1.5,FEET+170,"lin"],[1,540,FL[set_card],1.62,FEET+170,"inout"]], verse_card=card_line,
         fx={"spark":{"size":20,"color":(1.0,0.86,0.55),"flutter":1.5,"trail":0.4,"gain":0.7,"path":[[0,480,1150],[7.5,600,1100,{"ease":"inout"}]]}},
         after=[["bloom",0.0,3.2,540,1100,520,0.14]])
    S.append({"name":"loop","at": round((TL["duration"]-1.4)*60)/60, "loop": True})
    FX["loop"] = dict(loop_fx, cam=loop_cam)
def save():
    (EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
    (EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(S), "shots")

RED = (1.0, 0.30, 0.24); GOLD = (1.0, 0.86, 0.45)
CH = {"who":"arjuna","joint":"heart","dx":14,"dy":-6}
SHO = {"who":"arjuna","joint":"crown","dx":-58,"dy":70}
def red(r=34, **k): return orb(CH, r, RED, **k)
def gold(r=34, **k): return orb(SHO, r, GOLD, **k)
DW, SA, FC, CO = "dwaraka", "seaside_army", "forest_clearing", "cosmic"

# ============ HOOK (dwaraka): a big red burr on his chest, he glares down at it ============
OPEN_CAM = cam_med(470, DW, z=4.2, dz=0.3)
shot("still fuming", 0, DW,
     [A(x=470, pose="stand", speech=False, adjust=dict(TENSE, **FIST), actions=[["pose",0.4,0.5,{"nod":16,"brow":3.2},"soft"]] + BLINK(1.3))],
     cam=OPEN_CAM, fx={"glints":red(46, at_=[0.5])}, size="medium")
shot("fuming face", at("l01",4), DW,
     [A(x=470, pose="stand", speech=False, adjust=dict(TENSE, **FIST), actions=BLINK(0.6) + [["pose",0.3,0.4,{"brow":3.4,"nod":6},"soft"]])],
     cam=cam_cu(470, DW, z=6.0), fx={"glints":[dict(CH, size=420, base=0.55, peak=0.1, period=1.2, color=RED, gain=1.3)]}, size="closeup")
CC = rel("l02",0,"l02",3)                                   # "cancelled": the red burr lands
shot("walks in", at("l02",0), DW,
     [A(x=320, pose="stand", speech=False, adjust=dict(HAPPY, **SIDE), actions=[["walk",0.0,CC,{"from":320,"to":470}],["pose",CC,0.3,dict(TENSE, **FIST),"soft"]])],
     cam=cam_full(420, DW, z=2.35, dx=30), fx={"glints":gold(34, on=[-1, CC+0.4]) + red(30, on=[CC, 99], at_=[CC])}, size="full")
WD = rel("l02",4,"l02",7)
shot("wifi dropped", at("l02",4), DW,
     [A(x=470, pose="stand", speech=False, adjust=dict(TENSE, **FIST))],
     cam=cam_ins(484, FL[DW]-HEAD+120, z=9.0), fx={"glints":red(22, on=[-1, WD]) + red(34, on=[WD, 99], at_=[WD])}, size="insert")
CQ = rel("l03",0,"l03",2)
shot("cut the queue", at("l03",0), SA,
     [A(x=480, pose="stand", speech=False, adjust=dict(WORRY, **SIDE), actions=[["pose",CQ+0.2,0.4,dict(TENSE, **FIST),"soft"]]),
      G("duryodhana", x=700, face=-1, pose="stand", actions=[["walk",0.0,CQ+0.6,{"from":720,"to":580}]])],
     cam=cam_wide(560, SA, z=2.25), fx={"glints":red(34, on=[-1, CQ+0.2]) + red(48, on=[CQ+0.2, 99], at_=[CQ+0.2])}, size="wide")
shot("evening gone", at("l03",4), SA,
     [A(x=480, pose="stand", speech=False, adjust=dict(SAD), actions=[["pose",0.4,0.6,{"nod":18},"soft"]] + BLINK(0.9))],
     cam=cam_cu(480, SA, z=5.8), fx={"glints":[dict(CH, size=300, base=0.5, peak=0.1, period=1.4, color=RED, gain=1.3)]}, size="closeup")
GH = rel("l04",0,"l04",6)
shot("lifts you", at("l04",0), SA,
     [A(x=470, pose="stand", speech=False, adjust=dict(WORRY, **SIDE), actions=[["pose",GH,0.5,dict(HAPPY, nod=-10),"soft"]])],
     cam=cam_med(470, SA, z=4.0), fx={"glints":gold(26, on=[-1, GH]) + gold(44, on=[GH, 99], at_=[GH])}, size="medium")
# ============ forest_clearing / cosmic: Krishna's verse ============
shot("krishna described", at("l05",0), FC,
     [K(x=600, face=-1, pose="stand", speech=False, adjust=dict(CALM, **KPALM), actions=BLINK(0.8))],
     cam=cam_med(590, FC, z=4.2), fx={"glints":[crown("krishna", size=110, base=0.2)] + orb({"world":[480, FL[FC]-330]}, 12, GOLD, base=0.5) + orb({"world":[480, FL[FC]-200]}, 12, RED, base=0.5)}, size="medium")
SW = rel("l05",4,"l05",6)
shot("neither jumps", at("l05",4), FC,
     [A(x=400, pose="stand", speech=False, adjust=dict(HAPPY, **SIDE), actions=[["pose",SW,0.4,dict(SAD),"soft"]]),
      K(x=640, face=-1, pose="stand", speech=False, adjust=dict(CALM, **KPALM), actions=BLINK(1.0))],
     cam=cam_full(520, FC, z=2.35), fx={"glints":gold(30, on=[-1, SW]) + red(30, on=[SW, 99], at_=[SW]) + [crown("krishna", size=80, base=0.12)]}, size="full")
shot("firm and undeluded", at("l06",0), CO,
     [K(x=540, face=-1, pose="stand", adjust=CALM, actions=[["open_palms",0.2,0.8,{},"soft"]] + BLINK(1.4))],
     cam=cam_full(540, CO, z=2.6), fx={"glints":[crown("krishna", at=[0.3])]}, size="full")
shot("knower of brahman", at("l07",0), FC,
     [K(x=560, face=-1, pose="stand", adjust=dict(CALM), actions=BLINK(0.8) + [["pose",1.0,0.6,{"nod":5},"soft"]])],
     cam=cam_cu(560, FC, z=5.4), fx={"glints":[crown("krishna", size=120, base=0.2)]}, size="closeup")
PL = rel("l08",0,"l08",6)
shot("the pleasant", at("l08",0), DW,
     [A(x=480, pose="stand", speech=False, adjust=dict(CALM, **SIDE), actions=BLINK(PL+0.3))],
     cam=cam_med(480, DW, z=4.3), fx={"glints":gold(40, on=[PL-0.1, 99], at_=[PL])}, size="medium")
# BIG MOMENT "unpleasant": the red lands beside the gold, he looks once; both slide off
shot("pleasant insert", at("l08",5), DW,
     [A(x=480, pose="stand", speech=False, adjust=dict(CALM, **SIDE))],
     cam=cam_ins(440, FL[DW]-HEAD+70, z=8.4), fx={"glints":gold(30)}, size="insert")
UP = rel("l09",0,"l09",7)
shot("the unpleasant", at("l09",0), SA,
     [A(x=470, pose="stand", speech=False, adjust=dict(CALM, **SIDE), actions=[["pose",UP-0.5,0.4,{"nod":14},"soft"],["pose",UP+0.3,0.6,{"nod":-4,"smile":0.6},"soft"]])],
     cam=cam_med(470, SA, z=4.0, dz=0.2),
     fx={"glints":gold(34, on=[-1, UP+0.5]) + red(40, on=[0.3, UP+0.5], at_=[0.35]) + orb(dict(CH, dy=120), 26, GOLD, base=0.5, on=[UP+0.5, UP+1.3], core=False)
                 + orb(dict(CH, dy=140), 26, RED, base=0.5, on=[UP+0.5, UP+1.3], core=False)},
     size="medium", after=[["bloom",UP+0.4,1.4,470,700,520,0.22]])
shot("feel nothing", at("l10",0), FC,
     [A(x=470, face=-1, pose="stand", speech=False, adjust=dict(CALM), actions=BLINK(0.5) + [["pose",0.9,0.5,{"smile":0.8},"soft"]])],
     cam=cam_cu(470, FC, z=5.8), fx={"glints":[dict(SHO, size=60, base=0.4, peak=0.2, period=2.0, color=GOLD)]}, size="closeup")
shot("steady", at("l11",0), CO,
     [A(x=540, pose="stand", speech=False, adjust=dict(CALM, **SIDE), actions=[["pose",1.0,0.6,{"nod":-4},"soft"]])],
     cam=cam_full(540, CO, z=2.5), fx={"glints":orb({"world":[420, FL[CO]-320]}, 22, GOLD, base=0.6) + orb({"world":[660, FL[CO]-320]}, 22, RED, base=0.6)}, size="full")
SO = rel("l12",0,"l12",8)
shot("notice the cab", at("l12",0), DW,
     [A(x=480, pose="stand", speech=False, adjust=dict(CALM, **SIDE), actions=[["pose",0.4,0.5,{"nod":14},"soft"],["pose",SO,0.6,{"nod":-2,"smile":0.6},"soft"]])],
     cam=cam_med(480, DW, z=4.1), fx={"glints":red(34, on=[0.2, SO+0.3], at_=[0.25]) + orb(dict(CH, dy=110), 20, RED, base=0.4, on=[SO+0.3, SO+1.0], core=False)}, size="medium")
shot("slide off", at("l12",7), DW,
     [A(x=480, pose="stand", speech=False, adjust=dict(CALM, **SIDE))],
     cam=cam_ins(490, FL[DW]-HEAD+110, z=9.0, dz=0.3), fx={"glints":orb(dict(CH, dy=40), 22, RED, base=0.5, core=False) + orb(dict(CH, dy=150), 16, RED, base=0.25, core=False)}, size="insert")
BR = rel("l13",0,"l13",4)
shot("one breath", at("l13",0), SA,
     [A(x=480, pose="stand", speech=False, adjust=dict(CALM, **SIDE), actions=[["pose",BR,0.9,{"nod":-8,"lean":-2},"soft"],["pose",BR+1.0,0.8,{"nod":2},"soft"]])],
     cam=cam_wide(520, SA, z=2.25), fx={"glints":red(30, base=0.5, on=[-1, BR+0.8]) + orb(CH, 18, GOLD, base=0.4, on=[BR+0.8, 99])}, size="wide")
shot("breath face", at("l13",6), SA,
     [A(x=480, face=-1, pose="stand", speech=False, adjust=dict(CALM), actions=[["pose",0.3,0.8,{"nod":-6,"smile":0.5},"soft"]])],
     cam=cam_cu(480, SA, z=5.6), fx={"glints":gold(18, base=0.5)}, size="closeup")
shot("your evening", at("l14",0), FC,
     [A(x=500, pose="stand", speech=False, adjust=dict(HAPPY, **PALM), actions=BLINK(0.9))],
     cam=cam_full(500, FC, z=2.4), fx={"glints":gold(30, base=0.7)}, size="full")
card_and_loop("l15", "l14", 6, CO, [[0,474,FL[DW]-237,4.5,960,"lin"],[0.9,470,FL[DW]-235,4.2,960,"inout"],[1,470,FL[DW]-235,4.2,960,"lin"]],
              {"glints":red(46)})
save()
