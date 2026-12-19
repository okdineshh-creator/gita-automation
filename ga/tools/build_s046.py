#!/usr/bin/env python3
"""Short s046 (ENGLISH): Episode six, and you still want seven? -> Gita 3.39 (wisdom is covered by this constant enemy of
the wise, in the form of desire, which like fire is never satisfied).
Idea-object: A FIRE THAT GROWS WHEN FED: a flame on the ground (spark shape "flame"), never in the hand. Knee-high in
frame 1, waist-high, then taller than him, one step bigger for each small light he drops in. At the end he closes his
hand, feeds it nothing, and it sinks back to a small steady flame. Binge-watching is modern illustration, not a
Mahabharata event. Sets: forest_clearing (opening + loop), palace_night, bedchamber, cosmic.
Structure copied from build_s045.py / build_s044.py."""
import json, sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s046"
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
def cam_ins(x, y, z=6.2, dz=0.4):                     # insert on a world point
    return [[0,x,y,z,960,"lin"],[1,x,y,z+dz,960,"inout"]]
def halo(src, size, col, base=0.5, gain=1.4, **k):
    g = dict(src); g.update(size=size, base=base, peak=0.15, period=2.2, color=col, gain=gain, **k); return g
def orb(src, r, col, base=0.95, gain=2.6, on=None, at_=(), core=True):
    """ONE big solid light: a hot core + two soft halos (radius r world px)."""
    out = []
    if core: out.append(dict(src, size=round(r*1.6), base=base, peak=0.35, period=1.6, color=(1.0,1.0,0.97), gain=gain))
    out.append(dict(src, size=round(r*2.6), base=0.75, peak=0.2, period=1.9, color=col, gain=gain*0.8))
    out.append(dict(src, size=round(r*6.0), base=0.30, peak=0.1, period=2.6, color=col, gain=1.2))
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

WARM = (1.0, 0.80, 0.42); EMBER = (1.0, 0.70, 0.35); COOLW = (0.82, 0.90, 1.0); COOL = (0.80, 0.93, 1.0)
def flame(x, set_, Hw, z, gk=None, t_in=0.0, dy=0.0):
    """the fire on the ground at world x; Hw = flame height in world px (knee 80, waist 150, taller than him 340)"""
    zs = z ** 0.55; size = round(Hw * z / (3.0 * zs), 1); f = FL[set_]
    sp = {"shape":"flame","size":size,"color":WARM,"trail":0.04,"flutter":0.6,"gain":0.85,
          "path":[[0, x, round(f - Hw * 0.32 + dy, 1)], [30, x, round(f - Hw * 0.32 + dy, 1)]]}
    if gk: sp["gkeys"] = [[t, min(g, 1.25)] for t, g in gk]
    if t_in: sp["t_in"] = t_in
    return sp
HAND = {"who":"arjuna","joint":"hand","dx":4,"dy":-10}
def light_in_hand(until=99, frm=-1, r=16):
    """the small light he is about to drop in (one 'episode')"""
    return [dict(HAND, size=r*6, base=0.9, peak=0.4, period=0.9, color=(1.0,0.95,0.80), gain=2.2, on=[frm, until]),
            dict(HAND, size=r*16, base=0.35, peak=0.1, period=1.6, color=WARM, on=[frm, until])]
def drop_flash(x, set_, t, Hw=80):
    return [{"world":[x, FL[set_] - Hw*0.4], "size":Hw*2.2, "base":0.0, "peak":0.0, "color":(1.0,0.92,0.7), "gain":2.4, "at":[t], "flash":0.7}]
def crown_light(who, base=0.5, on=None):     # his 'wisdom' light, cool, at the crown
    g = [{"who":who,"joint":"crown","dy":-18,"size":70,"base":base,"peak":0.25,"period":2.2,"color":COOLW,"gain":1.6},
         {"who":who,"joint":"crown","dy":-18,"size":200,"base":base*0.4,"peak":0.1,"period":2.2,"color":COOL}]
    if on: [x.update(on=list(on)) for x in g]
    return g
FC, PN, BC, CO = "forest_clearing", "palace_night", "bedchamber", "cosmic"

# ============ HOOK (forest_clearing): he drops a light into a knee-high fire; it jumps; his hand is already reaching ============
D1 = rel("l01",0,"l01",1)                                   # drop on "six"
OPEN_CAM = [[0,460,FL[FC]-150,3.6,960,"lin"],[1,456,FL[FC]-152,3.85,960,"inout"]]
shot("feed", 0, FC,
     [A(x=540, face=-1, pose="stand", speech=False, adjust=dict(WORRY, **REACH), actions=[["pose",D1,0.25,SIDE,"soft"],["pose",D1+0.5,0.5,REACH,"soft"]] + BLINK(D1+0.9))],
     cam=OPEN_CAM, fx={"spark":flame(370, FC, 210, 3.6, gk=[[0,1.0],[D1+0.05,1.0],[D1+0.3,1.8],[D1+1.0,1.15]]),
                       "glints":light_in_hand(until=D1) + drop_flash(370, FC, D1+0.05, 210)}, size="medium")
shot("want seven", at("l01",4), FC,
     [A(x=540, face=-1, pose="stand", speech=False, adjust=dict(TENSE, **REACH), actions=[["pose",0.3,0.5,{"arm_near":[80,70]},"soft"]])],
     cam=cam_ins(440, FL[FC]-150, z=5.0, dz=0.4), fx={"spark":flame(380, FC, 220, 5.0), "glints":light_in_hand(frm=0.2)}, size="insert")
# ============ palace_night: it started with one, at lunch (a tiny flame) ============
shot("started with one", at("l02",0), PN,
     [A(x=420, pose="stand", speech=False, adjust=dict(CALM, **PALM), actions=BLINK(0.8))],
     cam=cam_wide(500, PN, z=2.3), fx={"spark":flame(560, PN, 110, 2.3, gk=[[0,0.8],[1.0,1.0]]),
                                         "glints":light_in_hand(until=rel("l02",0,"l02",3)) + drop_flash(560, PN, rel("l02",0,"l02",3), 110)}, size="wide")
shot("three oclock", at("l03",0), PN,
     [A(x=460, pose="stand", speech=False, adjust=dict(WORRY, **REACH), actions=[["pose",0.9,0.3,SIDE,"soft"]])],
     cam=cam_full(560, PN, z=2.5), fx={"spark":flame(620, PN, 190, 2.5, gk=[[0,1.0],[0.95,1.0],[1.2,1.7],[1.9,1.1]]),
                                         "glints":light_in_hand(until=0.9) + drop_flash(620, PN, 0.95, 190)}, size="full")
shot("work waiting", at("l03",5), PN,
     [A(x=460, pose="stand", speech=False, adjust=dict(TENSE, **SIDE), actions=[["pose",0.3,0.5,{"nod":4,"brow":2.0},"soft"]] + BLINK(0.9))],
     cam=cam_cu(460, PN), fx={"glints":[{"who":"arjuna","joint":"crown","dx":60,"dy":40,"size":220,"base":0.45,"peak":0.1,"period":1.2,"color":WARM}]}, size="closeup")
# ============ bedchamber: each episode should fill you up; instead, hungrier (taller than him) ============
D4 = rel("l04",0,"l04",3)
shot("fill you up", at("l04",0), BC,
     [A(x=420, pose="stand", speech=False, adjust=dict(WORRY, **REACH), actions=[["pose",D4,0.25,SIDE,"soft"],["pose",D4+0.5,0.4,REACH,"soft"]])],
     cam=cam_med(500, BC, z=3.0, fy=200), fx={"spark":flame(600, BC, 230, 3.0, gk=[[0,1.0],[D4,1.0],[D4+0.3,1.8],[D4+1.0,1.2]]),
                                       "glints":light_in_hand(until=D4) + drop_flash(590, BC, D4, 170)}, size="medium")
shot("hungrier", at("l05",0), BC,
     [A(x=380, pose="stand", speech=False, adjust=dict(SAD, **SIDE), actions=[["walk",0.0,1.0,{"from":410,"to":380}]] + BLINK(1.3))],
     cam=cam_wide(500, BC, z=2.2), fx={"spark":flame(580, BC, 300, 2.2, gk=[[0,1.2],[1.0,1.5]])}, size="wide")
shot("hungrier face", at("l05",4), BC,
     [A(x=440, face=-1, pose="stand", speech=False, adjust=dict(SAD), actions=[["pose",0.3,0.6,{"nod":16},"soft"]])],
     cam=cam_cu(440, BC, z=6.0), fx={"glints":[{"who":"arjuna","joint":"crown","dx":-70,"dy":60,"size":260,"base":0.5,"peak":0.12,"period":1.1,"color":WARM}]}, size="closeup")
# ============ forest_clearing / cosmic: Krishna's verse ============
shot("krishna described", at("l06",0), FC,
     [K(x=600, face=-1, pose="stand", speech=False, adjust=dict(CALM, **KPALM), actions=BLINK(1.0) + [["pose",0.5,0.5,{"nod":4},"soft"]])],
     cam=cam_med(590, FC, z=3.3), fx={"glints":[crown("krishna")], "spark":flame(430, FC, 120, 3.3)}, size="medium")
shot("kaunteya", at("l07",0), CO,
     [K(x=540, face=-1, pose="stand", adjust=CALM, actions=[["open_palms",0.2,0.8,{},"soft"]] + BLINK(1.4))],
     cam=cam_full(540, CO, z=2.6), fx={"glints":[crown("krishna", at=[0.3])], "spark":flame(400, CO, 120, 2.6)}, size="full")
CV = rel("l08",0,"l08",2)                                    # "constant": the crown light is covered as the fire leaps
shot("enemy of the wise", at("l08",0), FC,
     [A(x=560, face=-1, pose="stand", speech=False, adjust=dict(TENSE, **REACH), actions=[["pose",CV,0.6,{"nod":10,"brow":2.4},"soft"]])],
     cam=cam_wide(470, FC, z=2.3), fx={"spark":flame(370, FC, 310, 2.3, gk=[[0,1.0],[CV,1.0],[CV+0.4,1.8]]),
                                         "glints":crown_light("arjuna", on=[-1, CV + 0.3])}, size="wide")
shot("form of desire", at("l09",0), FC,
     [A(x=540, face=-1, pose="stand", speech=False, adjust=dict(WORRY, **REACH))],
     cam=cam_ins(420, FL[FC]-150, z=3.6, dz=0.4), fx={"spark":flame(370, FC, 300, 3.6, gk=[[0,1.2],[1.2,1.6]])}, size="insert")
# BIG MOMENT "never satisfied": he drops in one more and it flares higher than ever
NS = rel("l10",0,"l10",5)
shot("never satisfied", at("l10",0), PN,
     [A(x=400, pose="stand", speech=False, adjust=dict(WORRY, **REACH), actions=[["pose",NS-0.1,0.25,SIDE,"soft"],["pose",NS+0.4,0.6,{"nod":-14,"brow":2.6},"soft"]])],
     cam=cam_full(500, PN, z=2.4, dz=0.15), fx={"spark":flame(600, PN, 330, 2.4, gk=[[0,1.0],[NS,1.0],[NS+0.25,2.4],[NS+1.4,1.6]]),
                                                 "glints":light_in_hand(until=NS-0.1) + drop_flash(600, PN, NS, 380)},
     size="full", after=[["bloom",NS,1.4,600,900,560,0.24]])
# ============ a fire does not get full, it gets bigger ============
shot("does not get full", at("l11",0), BC,
     [A(x=360, pose="stand", speech=False, adjust=dict(SAD, **SIDE), actions=BLINK(0.7))],
     cam=cam_wide(470, BC, z=2.2), fx={"spark":flame(560, BC, 340, 2.2, gk=[[0,1.4],[1.5,1.5]])}, size="wide")
shot("gets bigger", at("l11",6), BC,
     [A(x=440, pose="stand", speech=False, adjust=dict(WORRY), actions=[["pose",0.4,0.6,{"nod":-10,"brow":2.0},"soft"]] + BLINK(1.0))],
     cam=cam_cu(440, BC, z=5.6), fx={"glints":[{"who":"arjuna","joint":"crown","dx":70,"dy":-30,"size":300,"base":0.55,"peak":0.12,"period":1.0,"color":WARM}]}, size="closeup")
# ============ honesty: the verse doesn't say never watch anything ============
shot("doesnt say", at("l12",0), FC,
     [A(x=400, pose="stand", speech=False, adjust=dict(CALM, **SIDE), actions=BLINK(1.1)),
      K(x=640, face=-1, pose="stand", speech=False, adjust=dict(CALM, **KPALM))],
     cam=cam_full(520, FC, z=2.35), fx={"spark":flame(300, FC, 140, 2.35), "glints":[crown("krishna", size=80, base=0.12)]}, size="full")
CW = rel("l13",0,"l13",3)
shot("covers wisdom", at("l13",0), CO,
     [A(x=540, pose="stand", speech=False, adjust=dict(CALM), actions=[["pose",CW,0.6,{"nod":-6,"smile":0.5},"soft"]])],
     cam=cam_med(540, CO, z=3.4), fx={"glints":crown_light("arjuna", base=0.2, on=[CW, 99]) + crown_light("arjuna", base=0.1, on=[-1, CW+0.2]),
                                       "spark":flame(680, CO, 150, 4.4, gk=[[0,1.2],[CW,1.2],[CW+0.6,0.7]])}, size="medium")
# ============ practical step: choose the last one; close the hand; the fire sinks ============
KC = rel("l14",0,"l14",4)
shot("choose last", at("l14",0), PN,
     [A(x=460, pose="stand", speech=False, adjust=dict(CALM, **PALM), actions=[["pose",KC,0.4,{"nod":10},"soft"]] + BLINK(0.5))],
     cam=cam_med(480, PN, z=3.5), fx={"glints":light_in_hand(r=12), "spark":flame(640, PN, 150, 4.4)}, size="medium")
CL = rel("l14",6,"l14",8)
shot("close hand", at("l14",6), PN,
     [A(x=460, pose="stand", speech=False, adjust=dict(CALM, **PALM), actions=[["pose",CL,0.3,{"hn":0},"soft"]])],
     cam=cam_ins(500, FL[PN]-240, z=6.4), fx={"glints":light_in_hand(until=CL+0.15, r=12)}, size="insert")
SK = rel("l15",0,"l15",5)
shot("fire sinks", at("l15",0), FC,
     [A(x=560, face=-1, pose="stand", speech=False, adjust=dict(CALM, **SIDE), actions=[["pose",SK,0.8,{"nod":-4,"smile":0.8},"soft"]])],
     cam=cam_wide(470, FC, z=2.25), fx={"spark":flame(370, FC, 240, 2.25, gk=[[0,1.0],[SK,0.9],[SK+1.6,0.35]])}, size="wide")
shot("small steady", at("l15",6), FC,
     [A(x=540, face=-1, pose="stand", speech=False, adjust=dict(HAPPY), actions=BLINK(0.4))],
     cam=cam_cu(540, FC, z=5.6), fx={"spark":flame(440, FC, 70, 5.6, dy=0, gk=[[0,0.6],[1,0.6]])}, size="closeup")
# ============ verse card + loop ============
card_and_loop("l16", "l15", 8, CO, [[0,456,FL[FC]-152,3.85,960,"lin"],[0.9,460,FL[FC]-150,3.6,960,"inout"],[1,460,FL[FC]-150,3.6,960,"lin"]],
              {"spark":flame(370, FC, 210, 3.6), "glints":light_in_hand()})
save()
