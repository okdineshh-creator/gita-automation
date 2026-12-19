#!/usr/bin/env python3
"""Short s049 (ENGLISH): Seven days, and you still haven't prayed? -> Gita 9.27 (whatever you do, eat, offer in
sacrifice, give, whatever austerity you practise, do that as an offering to me).
Idea-object: SKY-LANTERNS: single slow warm lights that lift off from his hands, one for each thing the verse names (doing,
eating, offering, giving, austerity), and drift up toward Krishna. He does not notice the first; by the fifth he watches
it rise. The altar-light he walked past in frame 1 is the same warm colour. On "offering" the five arrive round Krishna.
The busy day is modern illustration, not a Mahabharata event. Sets: forest_ashram (opening + loop), dwaraka, bedchamber,
cosmic. Structure copied from build_s045.py / build_s046.py."""
import json, sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s049"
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

WARM = (1.0, 0.78, 0.40); WARMW = (1.0, 0.93, 0.78)
HAND = {"who":"arjuna","joint":"hand","dx":4,"dy":-12}
def lantern(t0, x1, y1, dur=2.6, size=44):
    """one lantern lifting off his hand at t0 and drifting to world (x1, y1)"""
    return {"size":size,"color":WARM,"trail":0.45,"flutter":2.0,"gain":1.0,"t_in":max(0.01, t0),
            "path":[[0, HAND], [t0 + 0.01, HAND], [t0 + dur, x1, y1, {"ease":"inout","arc":40}]]}
def altar(x, set_, r=22, base=0.85, **k): return orb({"world":[x, FL[set_] - 90]}, round(r * 1.8), WARM, base=base, **k)
FA, DW, BC, CO = "forest_ashram", "dwaraka", "bedchamber", "cosmic"

# ============ HOOK (forest_ashram): he hurries past a small steady altar-light, slows, looks back, walks on ============
OPEN_CAM = cam_full(560, FA, z=2.5, dx=10)
shot("hurries past", 0, FA,
     [A(x=380, pose="stand", speech=False, adjust=dict(WORRY, **SIDE), actions=[["walk",0.0,1.3,{"from":380,"to":640}],["pose",1.3,0.4,{"nod":6,"brow":1.4},"soft"]])],
     cam=OPEN_CAM, fx={"glints":altar(690, FA, 26)}, size="full")
shot("looks back", at("l01",3), FA,
     [A(x=600, pose="stand", speech=False, adjust=dict(SHAME), actions=BLINK(0.5) + [["pose",0.8,0.5,{"nod":14},"soft"]])],
     cam=cam_cu(600, FA, z=5.8), fx={"glints":altar(700, FA, 22)}, size="closeup")
shot("up at six", at("l02",0), DW,
     [A(x=300, pose="stand", speech=False, adjust=dict(WORRY, **SIDE), actions=[["walk",0.0,1.6,{"from":300,"to":620}]])],
     cam=cam_wide(480, DW, z=2.2, dx=60), fx={"glints":orb({"world":[700, FL[DW]-420]}, 10, WARM, base=0.4, core=False)}, size="wide")
shot("home at nine", at("l02",3), DW,
     [A(x=640, face=-1, pose="stand", speech=False, adjust=dict(SAD, **SIDE), actions=[["walk",0.0,1.4,{"from":640,"to":420}]])],
     cam=cam_full(520, DW, z=2.4, dx=-40), fx={"glints":orb({"world":[300, FL[DW]-420]}, 10, WARM, base=0.4, core=False)}, size="full")
shot("straight to sleep", at("l03",0), BC,
     [A(x=480, pose="stand", speech=False, adjust=dict(SAD, **SIDE), actions=[["pose",0.6,1.0,{"nod":20,"lean":5},"soft"]] + BLINK(1.6))],
     cam=cam_full(520, BC, z=2.4), fx={"glints":altar(700, BC, 14, base=0.5)}, size="full")
shot("after sleep", at("l03",5), BC,
     [A(x=480, pose="stand", speech=False, adjust=dict(SAD), actions=[["pose",0.2,0.8,{"nod":22,"eye":0.2},"soft"]])],
     cam=cam_med(480, BC, z=4.2), fx={"glints":altar(640, BC, 16, base=0.55)}, size="medium")
shot("guilt quietly", at("l04",0), BC,
     [A(x=480, face=-1, pose="stand", speech=False, adjust=dict(SHAME), actions=[["pose",0.5,0.8,{"nod":18},"soft"]])],
     cam=cam_cu(480, BC, z=6.0), fx={"glints":altar(380, BC, 12, base=0.5)}, size="closeup")
# ============ Krishna's list: one lantern per item ============
shot("a list", at("l05",0), FA,
     [K(x=600, face=-1, pose="stand", speech=False, adjust=dict(CALM, **KPALM), actions=BLINK(0.9) + [["pose",0.6,0.5,{"nod":4},"soft"]])],
     cam=cam_med(590, FA, z=4.2), fx={"glints":[crown("krishna", size=110, base=0.2)] + altar(470, FA, 18)}, size="medium")
shot("whatever you do", at("l06",0), DW,
     [A(x=470, pose="stand", speech=False, adjust=dict(WORRY, **PALM), actions=[["pose",0.3,0.5,{"nod":12},"soft"]])],
     cam=cam_med(480, DW, z=4.0), fx={"spark":lantern(rel("l06",0,"l06",3), 560, FL[DW]-620)}, size="medium")
shot("whatever you eat", at("l07",0), BC,
     [A(x=480, pose="stand", speech=False, adjust=dict(CALM, **PALM))],
     cam=cam_ins(500, FL[BC]-HEAD+70, z=7.0, dz=0.3), fx={"spark":lantern(0.4, 560, FL[BC]-520, dur=2.0)}, size="insert")
shot("offer in sacrifice", at("l08",0), FA,
     [A(x=420, pose="stand", speech=False, adjust=dict(CALM, **PALM), actions=BLINK(1.0))],
     cam=cam_full(520, FA, z=2.4), fx={"spark":lantern(0.5, 620, FL[FA]-560), "glints":altar(640, FA, 16, base=0.6)}, size="full")
shot("whatever you give", at("l09",0), DW,
     [A(x=420, pose="stand", speech=False, adjust=dict(HAPPY, **ASK)),
      G("dhrishtadyumna", x=640, face=-1, pose="stand", adjust=dict(HAPPY, **ASK))],
     cam=cam_full(530, DW, z=2.35), fx={"spark":lantern(0.4, 540, FL[DW]-560)}, size="full")
AU = rel("l10",0,"l10",2)
shot("austerity", at("l10",0), FA,
     [A(x=470, pose="stand", speech=False, adjust=dict(CALM, **PALM), actions=[["pose",AU+0.6,0.9,{"nod":-16,"smile":0.6},"soft"]])],
     cam=cam_med(480, FA, z=4.0, dz=0.1), fx={"spark":lantern(0.3, 560, FL[FA]-560, dur=2.8, size=52)}, size="medium")
# BIG MOMENT "offering": the five lanterns arrive round Krishna
OF = rel("l11",0,"l11",4)
FIVE = [(380, 820), (460, 700), (540, 660), (620, 700), (700, 820)]
shot("as an offering", at("l11",0), CO,
     [K(x=540, face=-1, pose="stand", adjust=CALM, actions=[["open_palms",OF-0.3,0.8,{},"soft"]] + BLINK(0.4))],
     cam=cam_full(540, CO, z=2.4),
     fx={"glints":[crown("krishna", at=[OF])] + sum([orb({"world":[x, FL[CO] - (FL[CO] - y) * 0.8 - 60]}, 30, WARM, base=0.9, on=[OF - 0.9 + 0.15 * i, 99], at_=[OF]) for i, (x, y) in enumerate(FIVE)], [])},
     size="full", after=[["bloom",OF,1.4,540,700,600,0.26]])
shot("whatever you do again", at("l12",0), DW,
     [A(x=480, face=-1, pose="stand", speech=False, adjust=dict(HAPPY), actions=BLINK(0.7) + [["pose",1.0,0.5,{"nod":4},"soft"]])],
     cam=cam_cu(480, DW, z=5.6), fx={"glints":orb({"world":[360, FL[DW]-330]}, 26, WARM, base=0.7)}, size="closeup")
shot("prayer", at("l13",0), FA,
     [A(x=420, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.3,1.0,{},"soft"]])],
     cam=cam_full(500, FA, z=2.45), fx={"glints":altar(560, FA, 26, base=1.0)}, size="full")
shot("busy day", at("l14",0), DW,
     [A(x=300, pose="stand", speech=False, adjust=dict(HAPPY, **PALM), actions=[["walk",0.0,2.0,{"from":300,"to":600}]])],
     cam=cam_wide(450, DW, z=2.2, dx=60), fx={"glints":orb(HAND, 24, WARM, base=0.8)}, size="wide")
shot("the offering too", at("l14",6), DW,
     [A(x=480, pose="stand", speech=False, adjust=dict(CALM, **PALM))],
     cam=cam_ins(500, FL[DW]-HEAD+70, z=7.0, dz=0.3), fx={"glints":orb(HAND, 26, WARM, base=0.9)}, size="insert")
LN = rel("l15",0,"l15",6)
shot("one line", at("l15",0), BC,
     [A(x=480, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.2,1.0,{},"soft"],["pose",LN+0.4,0.8,{"nod":-12,"smile":0.7},"soft"]])],
     cam=cam_med(490, BC, z=4.0), fx={"spark":lantern(LN, 600, FL[BC]-560, dur=2.4)}, size="medium")
shot("do the work", at("l16",0), DW,
     [A(x=470, pose="stand", speech=False, adjust=dict(HAPPY, **PALM), actions=BLINK(0.8))],
     cam=cam_med(480, DW, z=4.2), fx={"glints":orb(HAND, 30, WARM, base=0.9)}, size="medium")
card_and_loop("l17", "l16", 6, CO, [[0,570,FL[FA],2.6,FEET,"lin"],[0.9,560,FL[FA],2.5,FEET,"inout"],[1,560,FL[FA],2.5,FEET,"lin"]],
              {"glints":altar(690, FA, 26)})
save()
