#!/usr/bin/env python3
"""Short s051 (ENGLISH): Three typos, and you still hit send? -> Gita 2.50 (one joined to pure reason gives up, here
itself, both good and evil deeds; so hold fast to yoga; yoga is skill in action).
Idea-object: A DISC OF COOL WHITE LIGHT on his open palm. Ragged and lopsided in frame 1 and flicked away onto a dim heap
of others; the second one bigger but still ragged; the third he keeps on the palm and it slowly rounds; on "skill" it is
a clean, perfect circle and the brightest thing in the frame. One hand only; no tools, no paper. Emails and reports are
modern illustration, not a Mahabharata event. Sets: dwaraka (opening + loop), forest_ashram, palace_night, cosmic.
Structure copied from build_s045.py / build_s046.py."""
import json, sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s051"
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

COOLW = (0.84, 0.93, 1.0); DIM = (0.70, 0.78, 0.88)
PALMJ = {"who":"arjuna","joint":"hand","dx":6,"dy":-26}
OFFS = [(-0.9, -0.3, 1.0), (0.5, -0.7, 0.7), (0.9, 0.4, 0.55), (-0.2, 0.8, 0.8), (-0.6, 0.2, 0.45), (0.2, -0.1, 1.2)]
def ragged(src, r=30, on=None, base=0.8, col=COOLW, gain=1.8, at_=()):
    """a lopsided, uneven blob of light: six clumps of different size round src (world px radius r)"""
    out = []
    for i, (ox, oy, s) in enumerate(OFFS):
        g = dict(src);
        if "world" in g: g["world"] = [round(g["world"][0] + ox * r, 1), round(g["world"][1] + oy * r * 0.8, 1)]
        else: g["dx"] = round(g.get("dx", 0) + ox * r, 1); g["dy"] = round(g.get("dy", 0) + oy * r * 0.8, 1)
        g.update(size=round(r * 3.2 * s), base=base * (0.6 + 0.4 * s), peak=0.3, period=0.9 + 0.17 * i, phase=i * 0.3, color=col, gain=gain)
        out.append(g)
    h = dict(src); h.update(size=round(r * 9), base=0.22, peak=0.05, period=2.0, color=col); out.append(h)
    for g in out:
        if on: g["on"] = list(on)
        if at_: g["at"] = list(at_); g["flash"] = 0.7
    return out
def disc(src=PALMJ, r=34, **k): return orb(src, r, COOLW, **k)
def heap(x, set_, n=5, on=None):
    out = []
    for i in range(n): out += ragged({"world":[x + 34 * i - 70 + (i % 2) * 10, FL[set_] - 14 - (i % 3) * 12]}, 12, base=0.35, col=DIM, gain=1.0, on=on)
    return out
DW, FA, PN, CO = "dwaraka", "forest_ashram", "palace_night", "cosmic"

# ============ HOOK (dwaraka): a ragged blob on his palm; he shrugs, flicks it onto a dim heap; his hand is out for the next ============
FK = rel("l01",0,"l01",5)
OPEN_CAM = cam_med(470, DW, z=4.0, dz=0.3)
shot("hit send", 0, DW,
     [A(x=460, pose="stand", speech=False, adjust=dict(CALM, **PALM), actions=[["pose",FK-0.2,0.2,{"nod":-4,"lean":-2},"soft"],["pose",FK,0.25,SIDE,"soft"],["pose",FK+0.5,0.4,PALM,"soft"]])],
     cam=OPEN_CAM, fx={"glints":ragged(PALMJ, 34, on=[-1, FK + 0.1]) + heap(330, DW) + [{"world":[330, FL[DW]-30], "size":220, "base":0, "peak":0, "color":COOLW, "gain":2.0, "at":[FK + 0.15], "flash":0.5}]}, size="medium")
shot("the heap", at("l01",5), DW,
     [A(x=460, pose="stand", speech=False, adjust=dict(CALM, **PALM))],
     cam=cam_ins(360, FL[DW]-60, z=6.0, dz=0.3), fx={"glints":heap(330, DW) + ragged({"world":[400, FL[DW]-30]}, 14, base=0.6, at_=[0.1])}, size="insert")
SH = rel("l02",0,"l02",3)
shot("its fine", at("l02",0), FA,
     [A(x=460, pose="stand", speech=False, adjust=dict(HAPPY, **PALM), actions=[["pose",SH,0.3,{"nod":-6,"lean":-3},"soft"],["pose",SH+0.4,0.3,{"nod":2,"lean":0},"soft"]])],
     cam=cam_full(520, FA, z=2.45), fx={"glints":ragged(PALMJ, 44)}, size="full")
shot("nobody reads", at("l02",4), FA,
     [A(x=460, face=-1, pose="stand", speech=False, adjust=dict(HAPPY), actions=BLINK(0.5) + [["pose",0.8,0.4,{"nod":-6},"soft"]])],
     cam=cam_cu(460, FA, z=5.8), fx={"glints":ragged({"world":[380, FL[FA]-200]}, 30)}, size="closeup")
GE = rel("l03",0,"l03",5)
shot("good enough", at("l03",0), PN,
     [A(x=460, pose="stand", speech=False, adjust=dict(CALM, **PALM), actions=[["pose",GE,0.25,SIDE,"soft"]])],
     cam=cam_med(480, PN, z=4.0), fx={"glints":ragged(PALMJ, 40, on=[-1, GE + 0.1]) + heap(340, PN)}, size="medium")
shot("so small", at("l04",0), PN,
     [A(x=500, pose="stand", speech=False, adjust=dict(SAD, **SIDE), actions=BLINK(1.0))],
     cam=cam_wide(480, PN, z=2.2), fx={"glints":heap(380, PN, n=7)}, size="wide")
shot("feels small face", at("l04",6), PN,
     [A(x=480, face=-1, pose="stand", speech=False, adjust=dict(SAD), actions=[["pose",0.3,0.6,{"nod":16},"soft"]])],
     cam=cam_cu(480, PN, z=6.0), fx={"glints":heap(400, PN, n=4)}, size="closeup")
# ============ Krishna's definition ============
shot("fits a desk", at("l05",0), FA,
     [K(x=600, face=-1, pose="stand", speech=False, adjust=dict(CALM, **KPALM), actions=BLINK(0.9) + [["pose",0.6,0.5,{"nod":4},"soft"]])],
     cam=cam_med(590, FA, z=4.2), fx={"glints":[crown("krishna", size=110, base=0.2)] + disc({"world":[470, FL[FA]-300]}, 20, base=0.6)}, size="medium")
shot("pure reason", at("l06",0), CO,
     [K(x=540, face=-1, pose="stand", adjust=CALM, actions=[["open_palms",0.2,0.8,{},"soft"]] + BLINK(1.4))],
     cam=cam_full(540, CO, z=2.6), fx={"glints":[crown("krishna", at=[0.3])]}, size="full")
shot("good and evil", at("l07",0), FA,
     [A(x=400, pose="stand", speech=False, adjust=dict(CALM, **PALM), actions=BLINK(1.1)),
      K(x=640, face=-1, pose="stand", speech=False, adjust=dict(CALM, **KPALM))],
     cam=cam_full(520, FA, z=2.35), fx={"glints":ragged(PALMJ, 34, base=0.85) + [crown("krishna", size=80, base=0.12)]}, size="full")
shot("evil deeds face", at("l07",6), FA,
     [A(x=440, pose="stand", speech=False, adjust=dict(CALM), actions=[["pose",0.3,0.6,{"nod":10},"soft"]])],
     cam=cam_cu(440, FA, z=5.6), fx={"glints":ragged({"world":[560, FL[FA]-240]}, 22, base=0.7)}, size="closeup")
HF = rel("l08",0,"l08",2)
shot("hold fast", at("l08",0), DW,
     [A(x=460, pose="stand", speech=False, adjust=dict(CALM, **PALM), actions=[["pose",0.2,0.5,{"nod":12},"soft"]])],
     cam=cam_med(480, DW, z=4.2), fx={"glints":ragged(PALMJ, 30, base=0.7, on=[-1, HF + 0.4]) + disc(r=30, base=0.7, on=[HF, 99])}, size="medium")
# BIG MOMENT "skill": a clean, perfect circle, the brightest thing in the frame
SK = rel("l09",0,"l09",2)
shot("skill in action", at("l09",0), DW,
     [A(x=460, pose="stand", speech=False, adjust=dict(CALM, **PALM), actions=[["pose",SK+0.2,0.6,{"nod":-6,"smile":0.9},"soft"]])],
     cam=cam_med(470, DW, z=4.4, dz=0.2), fx={"glints":disc(r=32, base=0.7, on=[-1, SK]) + disc(r=46, base=1.0, gain=3.0, on=[SK - 0.05, 99], at_=[SK])},
     size="medium", after=[["bloom",SK,1.4,520,800,560,0.26]])
shot("the circle", at("l10",0), DW,
     [A(x=460, pose="stand", speech=False, adjust=dict(CALM, **PALM))],
     cam=cam_ins(480, FL[DW]-HEAD+60, z=8.0, dz=0.3), fx={"glints":disc(r=26, base=1.0)}, size="insert")
shot("the definition", at("l10",3), CO,
     [K(x=540, face=-1, pose="stand", adjust=dict(CALM, **KPALM), actions=BLINK(0.9))],
     cam=cam_med(540, CO, z=4.0), fx={"glints":[crown("krishna", size=120, base=0.25)] + disc({"world":[420, FL[CO]-300]}, 22, base=0.8)}, size="medium")
shot("clear mind", at("l11",0), FA,
     [A(x=460, pose="stand", speech=False, adjust=dict(CALM, **PALM), actions=BLINK(1.3) + [["walk",0.0,1.4,{"from":420,"to":470}]])],
     cam=cam_full(520, FA, z=2.45), fx={"glints":disc(r=34, base=0.9)}, size="full")
shot("my example", at("l12",0), PN,
     [A(x=480, face=-1, pose="stand", speech=False, adjust=dict(HAPPY), actions=BLINK(0.6))],
     cam=cam_cu(480, PN, z=5.8), fx={"glints":disc({"world":[380, FL[PN]-230]}, 22, base=0.8)}, size="closeup")
CW = rel("l13",0,"l13",2)
shot("careless work", at("l13",0), PN,
     [A(x=480, pose="stand", speech=False, adjust=dict(CALM, **PALM))],
     cam=cam_full(460, PN, z=2.4), fx={"glints":heap(340, PN, on=[-1, CW + 0.6]) + disc(r=34, base=0.9)}, size="full")
OM = rel("l14",0,"l14",4)
shot("once more", at("l14",0), DW,
     [A(x=460, pose="stand", speech=False, adjust=dict(CALM, **PALM), actions=[["pose",OM,0.6,{"nod":12},"soft"],["pose",OM+1.2,0.5,{"nod":-2,"smile":0.7},"soft"]])],
     cam=cam_med(480, DW, z=4.2), fx={"glints":disc(r=34, base=0.9)}, size="medium")
shot("before you send", at("l14",5), DW,
     [A(x=460, pose="stand", speech=False, adjust=dict(HAPPY, **PALM))],
     cam=cam_ins(480, FL[DW]-HEAD+60, z=8.0, dz=0.3), fx={"glints":disc(r=28, base=1.0, at_=[0.4])}, size="insert")
card_and_loop("l15", "l14", 8, CO, [[0,484,FL[DW]-237,4.3,960,"lin"],[0.9,470,FL[DW]-235,4.0,960,"inout"],[1,470,FL[DW]-235,4.0,960,"lin"]],
              {"glints":ragged(PALMJ, 34) + heap(330, DW)})
save()
