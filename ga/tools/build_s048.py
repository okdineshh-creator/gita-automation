#!/usr/bin/env python3
"""Short s048 (ENGLISH): Five bad headlines before your morning tea? -> Gita 4.7-4.8 (whenever righteousness declines and
unrighteousness rises, I bring myself forth; to protect the good, destroy the evil-doers and set righteousness firmly in
place, I am born age after age).
Idea-object: FALLING PILLARS: a row of tall upright bars of cool light, each as tall as he is. They fall one by one
(the upright bar goes out and a dim bar lies on the ground pointing at him) through the first half, and he backs a step at
each. On "forth" a new, brighter warm pillar rises behind the last one and stands; in the last shots he stops backing
away and stands beside it. Headlines are modern illustration, not a Mahabharata event; no country, party, leader or
event is named and no modern war is shown. Sets: split (opening + loop), battlefield, gold_army, cosmic.
Structure copied from build_s045.py / build_s046.py."""
import json, sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s048"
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

COOLB = (0.70, 0.86, 1.0); WHITE = (0.95, 0.98, 1.0); NEW = (1.0, 0.88, 0.55)
def pillar(x, set_, H=300, col=COOLB, fall=None, side=-1, gain=1.6, n=12, on=None, rise=None):
    """a bar of light standing on the floor at world x. fall=t: it goes out at t and a dim bar lies on the ground toward
    side (-1 = left). rise=t: it grows from the floor up at t (bottom first)."""
    f = FL[set_]; out = []
    for i in range(n):
        y = f - 8 - (H - 16) * i / (n - 1)
        g = {"world":[x, round(y, 1)], "size":round(H / n * 9.0), "base":0.85, "peak":0.25, "period":1.8 + 0.1 * (i % 4),
             "phase":i * 0.13, "color":WHITE if i % 2 else col, "gain":gain}
        if fall is not None: g["on"] = [-1, fall]
        if rise is not None: g["on"] = [rise + 0.06 * i, 99]
        if on: g["on"] = list(on)
        out.append(g)
        if fall is not None:
            out.append({"world":[round(x + side * (8 + (H - 16) * i / (n - 1)), 1), f - 10], "size":round(H / n * 8.0), "base":0.6,
                        "peak":0.1, "period":2.0, "color":col, "gain":1.3, "on":[fall + 0.03 * i, 99]})
    a, b = (rise if rise is not None else -1), (fall if fall is not None else 99)
    out.append({"world":[x, f - H / 2], "size":round(H * 2.4), "base":0.30, "peak":0.05, "period":2.6, "color":col, "on":[a, b]})
    if fall is not None: out.append({"world":[x + side * H * 0.3, f - 60], "size":round(H * 1.2), "base":0, "peak":0, "color":WHITE, "gain":2.0, "at":[fall], "flash":0.6})
    return out
SP, BF, GA, CO = "split", "battlefield", "gold_army", "cosmic"

# ============ HOOK (split): five pillars stand beside him; one falls toward him on "headlines"; he steps back ============
F1 = rel("l01",0,"l01",2)
OPEN_CAM = cam_full(580, SP, z=2.45, dx=-6)
def row5(set_, t_fall=None, x0=560, nfall=1):
    out = []
    for k in range(5):
        fall = t_fall[k] if t_fall and k < len(t_fall) else None
        out += pillar(x0 + 80 * k, set_, H=300, fall=fall)
    return out
shot("headlines", 0, SP,
     [A(x=440, pose="stand", speech=False, adjust=dict(WORRY, **SIDE), actions=[["walk",F1+0.1,0.6,{"from":440,"to":420}],["pose",F1,0.4,TENSE,"soft"]])],
     cam=OPEN_CAM, fx={"glints":row5(SP, [F1])}, size="full")
shot("morning tea", at("l01",4), SP,
     [A(x=440, pose="stand", speech=False, adjust=dict(TENSE), actions=BLINK(0.4) + [["pose",0.7,0.5,{"nod":12},"soft"]])],
     cam=cam_cu(440, SP, z=5.8), fx={"glints":pillar(530, SP, H=300, on=[-1, 99])}, size="closeup")
FW = [rel("l02",0,"l02",k) for k in (0, 1, 2)]
shot("floods scams fights", at("l02",0), BF,
     [A(x=400, pose="stand", speech=False, adjust=dict(WORRY, **SIDE),
        actions=[["walk",FW[0]+0.1,0.4,{"from":420,"to":400}],["walk",FW[1]+0.1,0.4,{"from":400,"to":380}],["walk",FW[2]+0.1,0.4,{"from":380,"to":360}]])],
     cam=cam_wide(560, BF, z=2.2), fx={"glints":pillar(520, BF, fall=FW[0]) + pillar(600, BF, fall=FW[1]) + pillar(680, BF, fall=FW[2]) + pillar(760, BF)}, size="wide")
shot("just the top", at("l02",3), BF,
     [A(x=360, pose="stand", speech=False, adjust=dict(SAD))],
     cam=cam_ins(480, FL[BF]-150, z=3.3, dz=0.2), fx={"glints":pillar(520, BF, fall=-0.5) + pillar(600, BF, fall=-0.5)}, size="insert")
FG = rel("l03",0,"l03",6)
shot("everything good", at("l03",0), GA,
     [A(x=380, pose="stand", speech=False, adjust=dict(SAD, **SIDE), actions=[["walk",FG,0.5,{"from":380,"to":355}]])],
     cam=cam_full(520, GA, z=2.4), fx={"glints":pillar(500, GA, fall=-0.5) + pillar(580, GA, fall=FG) + pillar(660, GA)}, size="full")
shot("falling", at("l03",5), GA,
     [A(x=355, pose="stand", speech=False, adjust=dict(SAD, **SIDE))],
     cam=cam_ins(600, FL[GA]-120, z=4.2, dz=0.3), fx={"glints":pillar(580, GA, fall=0.5) + pillar(660, GA, fall=1.0)}, size="insert")
shot("right losing", at("l04",0), GA,
     [A(x=380, face=-1, pose="stand", speech=False, adjust=dict(SAD), actions=[["pose",0.4,0.7,{"nod":18},"soft"]] + BLINK(1.2))],
     cam=cam_cu(380, GA, z=6.0), fx={"glints":[{"world":[300, FL[GA]-180], "size":340, "base":0.35, "peak":0.08, "period":2.0, "color":COOLB}]}, size="closeup")
# ============ split / battlefield / cosmic: Krishna's promise ============
shot("one promise", at("l05",0), SP,
     [K(x=600, face=-1, pose="stand", speech=False, adjust=dict(CALM, **KPALM), actions=BLINK(0.9) + [["pose",0.6,0.5,{"nod":4},"soft"]])],
     cam=cam_med(590, SP, z=4.2), fx={"glints":[crown("krishna", size=110, base=0.2)] + pillar(470, SP, H=300, col=NEW, gain=0.8)}, size="medium")
DC = rel("l06",0,"l06",2)
shot("declines", at("l06",0), BF,
     [A(x=380, pose="stand", speech=False, adjust=dict(WORRY, **SIDE))],
     cam=cam_wide(560, BF, z=2.2), fx={"glints":pillar(520, BF, fall=-0.5) + pillar(600, BF, fall=-0.5) + pillar(680, BF, fall=DC)}, size="wide")
shot("rises", at("l07",0), BF,
     [A(x=380, pose="stand", speech=False, adjust=dict(TENSE))],
     cam=cam_ins(520, FL[BF]-150, z=3.3, dz=0.2), fx={"glints":pillar(680, BF, fall=-0.5) + pillar(600, BF, fall=-0.5)}, size="insert")
# BIG MOMENT "forth": a new, brighter warm pillar rises
FO = rel("l08",0,"l08",4)
shot("bring myself forth", at("l08",0), CO,
     [K(x=470, pose="stand", adjust=CALM, actions=[["open_palms",FO-0.2,0.8,{},"soft"]] + BLINK(0.5))],
     cam=cam_full(560, CO, z=2.4), fx={"glints":[crown("krishna", at=[FO])] + pillar(650, CO, H=340, col=NEW, gain=2.2, rise=FO - 0.3)},
     size="full", after=[["bloom",FO,1.4,650,700,600,0.26]])
shot("protect the good", at("l09",0), BF,
     [A(x=420, pose="stand", speech=False, adjust=dict(CALM, **SIDE), actions=[["walk",0.0,0.5,{"from":400,"to":420}]] + BLINK(1.0))],
     cam=cam_full(560, BF, z=2.4), fx={"glints":pillar(520, BF, fall=-0.5) + pillar(600, BF, fall=-0.5) + pillar(680, BF, H=340, col=NEW, gain=2.0)}, size="full")
shot("evil doers", at("l09",5), BF,
     [A(x=420, pose="stand", speech=False, adjust=dict(PROUD), actions=[["pose",0.3,0.5,{"brow":1.8,"nod":-4},"soft"]])],
     cam=cam_cu(420, BF, z=5.8), fx={"glints":pillar(560, BF, H=340, col=NEW, gain=1.6)}, size="closeup")
shot("firmly in place", at("l10",0), GA,
     [A(x=440, pose="stand", speech=False, adjust=dict(CALM, **SIDE), actions=BLINK(1.2))],
     cam=cam_med(500, GA, z=4.0), fx={"glints":pillar(560, GA, H=340, col=NEW, gain=1.8)}, size="medium")
shot("righteousness face", at("l10",4), GA,
     [A(x=440, face=-1, pose="stand", speech=False, adjust=dict(CALM), actions=[["pose",0.2,0.6,{"nod":-6,"smile":0.6},"soft"]])],
     cam=cam_cu(440, GA, z=5.8), fx={"glints":pillar(330, GA, H=340, col=NEW, gain=1.6)}, size="closeup")
shot("age after age", at("l11",0), CO,
     [K(x=540, face=-1, pose="stand", adjust=dict(CALM, **KPALM), actions=BLINK(1.0))],
     cam=cam_med(540, CO, z=4.0), fx={"glints":[crown("krishna", size=120, base=0.25)] + pillar(420, CO, H=340, col=NEW, gain=1.4)}, size="medium")
shot("his promise", at("l12",0), SP,
     [A(x=440, pose="stand", speech=False, adjust=dict(CALM), actions=[["pose",0.3,0.6,{"nod":-10,"smile":0.5},"soft"]])],
     cam=cam_cu(440, SP, z=5.6), fx={"glints":pillar(540, SP, H=340, col=NEW, gain=1.6)}, size="closeup")
shot("do nothing", at("l13",0), BF,
     [A(x=380, pose="stand", speech=False, adjust=dict(PROUD, **SIDE), actions=[["walk",0.2,1.4,{"from":380,"to":520}]])],
     cam=cam_wide(540, BF, z=2.2), fx={"glints":pillar(600, BF, fall=-0.5, side=-1) + pillar(640, BF, H=340, col=NEW, gain=2.0)}, size="wide")
shot("whole story", at("l14",0), GA,
     [A(x=520, pose="stand", speech=False, adjust=dict(HAPPY, **SIDE), actions=BLINK(0.7))],
     cam=cam_full(560, GA, z=2.4), fx={"glints":pillar(480, GA, fall=-0.5) + pillar(620, GA, H=340, col=NEW, gain=2.0)}, size="full")
OG = rel("l15",0,"l15",6)
shot("one good thing", at("l15",0), SP,
     [A(x=480, pose="stand", speech=False, adjust=dict(HAPPY, **CHEST), actions=[["pose",OG,0.4,PALM,"soft"]])],
     cam=cam_med(520, SP, z=4.0), fx={"glints":pillar(600, SP, H=340, col=NEW, gain=1.6) + orb({"who":"arjuna","joint":"hand","dy":-12}, 12, NEW, on=[OG, 99])}, size="medium")
card_and_loop("l16", "l15", 9, CO, [[0,574,FL[SP],2.55,FEET,"lin"],[0.9,580,FL[SP],2.45,FEET,"inout"],[1,580,FL[SP],2.45,FEET,"lin"]],
              {"glints":row5(SP)})
save()
