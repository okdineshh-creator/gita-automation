#!/usr/bin/env python3
"""Short s050 (ENGLISH): Two years, and you still haven't started? -> Gita 4.42 (so, with the sword of knowledge, cut
this doubt born of ignorance that sits in your heart; take your stand in yoga; stand up, Bharata).
Idea-object: A GREY-WHITE FOG-BALL at his chest that swells when he steps forward, and A BLADE OF LIGHT: one long thin
white streak (a fast spark with a long trail; no sword is held). The streak first appears far off beside Krishna; in the
big moment ("doubt") it runs down Arjuna's one raised forearm and passes through the fog-ball, which splits in two and
thins away. The form and the "submit" light (glint shape phone, floating, never held) are modern illustration, not a
Mahabharata event. Clear of s008: no shaking hands, no chariot. Sets: bedchamber (opening + loop), forest_clearing,
palace_night, cosmic (the plan's forest_clearing/gold_army/battlefield opening put the grey fog over the sun disc). Structure copied from build_s045.py / build_s046.py."""
import json, sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s050"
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

FOG = (0.80, 0.82, 0.86); BLADE = (0.86, 0.94, 1.0); FORM = (0.80, 0.92, 1.0)
CH = {"who":"arjuna","joint":"heart","dx":14,"dy":-6}
HANDJ = {"who":"arjuna","joint":"hand","dx":4,"dy":-12}
RAISE = {"arm_near":[150,30],"hn":1}
def fog(r=34, base=0.75, **k): return orb(CH, r, FOG, base=base, gain=1.6, **k)
def form(x, set_, on=None, y=None, size=150):
    g = {"world":[x, y or FL[set_] - 230], "shape":"phone", "size":size, "base":0.8, "peak":0.3, "period":1.6, "color":FORM, "gain":1.6}
    if on: g["on"] = list(on)
    return [g]
def blade(t0, path, dur=0.5, size=30, trail=0.55):
    return {"size":size,"color":BLADE,"trail":trail,"flutter":0.4,"gain":1.2,"t_in":max(0.01, t0),"t_out":t0 + dur + 0.6,
            "path":[[0, path[0][0], path[0][1]], [t0, path[0][0], path[0][1]]] + [[t0 + dur * (i + 1) / (len(path) - 1), x, y, {"ease":"lin"}] for i, (x, y) in enumerate(path[1:])]}
FC, BC, PN, CO = "forest_clearing", "bedchamber", "palace_night", "cosmic"

# ============ HOOK (forest_clearing): one step forward, the fog-ball at his chest swells, hand to it, step back ============
SW = rel("l01",0,"l01",2)
OPEN_CAM = cam_med(470, BC, z=4.0, dz=0.3)
shot("step forward", 0, BC,
     [A(x=440, pose="stand", speech=False, adjust=dict(WORRY, **SIDE),
        actions=[["walk",0.1,0.5,{"from":420,"to":460}],["pose",SW,0.4,dict(TENSE, **CHEST),"soft"],["walk",SW+0.5,0.6,{"from":460,"to":430}]])],
     cam=OPEN_CAM, fx={"glints":fog(38, on=[-1, SW]) + fog(52, on=[SW, 99], at_=[SW])}, size="medium")
shot("havent started", at("l01",4), BC,
     [A(x=430, face=-1, pose="stand", speech=False, adjust=dict(SHAME), actions=BLINK(0.4) + [["pose",0.6,0.5,{"nod":14},"soft"]])],
     cam=cam_cu(430, BC, z=5.8), fx={"glints":[dict(CH, size=380, base=0.5, peak=0.1, period=1.4, color=FOG, gain=1.2)]}, size="closeup")
shot("form filled", at("l02",0), FC,
     [A(x=430, pose="stand", speech=False, adjust=dict(WORRY, **REACH), actions=BLINK(0.9))],
     cam=cam_full(500, FC, z=2.45), fx={"glints":form(570, FC)}, size="full")
shot("on submit", at("l02",4), FC,
     [A(x=430, pose="stand", speech=False, adjust=dict(TENSE, **REACH), actions=[["pose",0.5,0.6,{"arm_near":[66,62]},"soft"]])],
     cam=cam_ins(530, FL[FC]-230, z=6.5, dz=0.4), fx={"glints":form(570, FC, size=120)}, size="insert")
WT = rel("l03",0,"l03",5)
shot("who are you", at("l03",0), PN,
     [A(x=470, pose="stand", speech=False, adjust=dict(TENSE), actions=[["pose",WT,0.5,{"nod":16,"brow":2.8},"soft"]])],
     cam=cam_cu(470, PN, z=5.6), fx={"glints":fog(34, on=[-1, WT]) + fog(50, on=[WT, 99], at_=[WT])}, size="closeup")
CT = rel("l04",0,"l04",3)
shot("close the tab", at("l04",0), FC,
     [A(x=430, pose="stand", speech=False, adjust=dict(SAD, **REACH), actions=[["pose",CT,0.3,SIDE,"soft"],["walk",CT+0.2,0.7,{"from":430,"to":400}]])],
     cam=cam_full(500, FC, z=2.45), fx={"glints":form(570, FC, on=[-1, CT])}, size="full")
shot("without a fight", at("l05",0), BC,
     [A(x=470, pose="stand", speech=False, adjust=dict(SAD, **SIDE), actions=BLINK(1.0))],
     cam=cam_wide(500, BC, z=2.2), fx={"glints":fog(52)}, size="wide")
# ============ Krishna; the blade first appears far off beside him ============
shot("where doubt sits", at("l06",0), FC,
     [A(x=380, pose="stand", speech=False, adjust=dict(WORRY, **SIDE)),
      K(x=660, face=-1, pose="stand", speech=False, adjust=dict(CALM, **KPALM), actions=BLINK(1.0))],
     cam=cam_full(520, FC, z=2.35), fx={"glints":[crown("krishna", size=80, base=0.12)],
                                         "spark":blade(0.6, [(740, FL[FC]-330), (740, FL[FC]-100)], dur=1.2, size=26, trail=0.9)}, size="full")
shot("sword of knowledge", at("l07",0), CO,
     [K(x=520, face=-1, pose="stand", adjust=CALM, actions=[["open_palms",0.2,0.8,{},"soft"]] + BLINK(1.4))],
     cam=cam_full(540, CO, z=2.6), fx={"glints":[crown("krishna", at=[0.3])],
                                         "spark":blade(rel("l07",0,"l07",4), [(650, FL[CO]-360), (650, FL[CO]-60)], dur=0.9, size=30, trail=0.9)}, size="full")
# BIG MOMENT "doubt": the streak runs down his raised forearm and through the fog-ball, which splits and thins
DB = rel("l08",0,"l08",2)
shot("cut this doubt", at("l08",0), BC,
     [A(x=470, pose="stand", speech=False, adjust=dict(TENSE, **SIDE), actions=[["pose",0.15,0.5,RAISE,"soft"],["pose",DB+0.3,0.6,dict(PROUD, **SIDE),"soft"]])],
     cam=cam_med(480, BC, z=3.8, dz=0.2),
     fx={"glints":fog(46, on=[-1, DB + 0.05]) + orb(dict(CH, dx=-40, dy=-20), 20, FOG, base=0.5, gain=1.2, on=[DB + 0.05, DB + 1.4], core=False)
                 + orb(dict(CH, dx=60, dy=30), 20, FOG, base=0.5, gain=1.2, on=[DB + 0.05, DB + 1.4], core=False),
         "spark":{"size":34,"color":BLADE,"trail":0.5,"flutter":0.3,"gain":1.4,"t_in":max(0.01, DB - 0.45),"t_out":DB + 0.9,
                  "path":[[0, HANDJ], [DB - 0.45, HANDJ], [DB, CH, {"ease":"in"}], [DB + 0.4, 620, FL[BC] - 60, {"ease":"out"}]]}},
     size="medium", after=[["bloom",DB,1.4,480,700,560,0.26]])
shot("born of ignorance", at("l08",4), BC,
     [A(x=470, face=-1, pose="stand", speech=False, adjust=dict(CALM), actions=[["pose",0.2,0.6,{"nod":-6,"brow":0.6},"soft"]] + BLINK(0.9))],
     cam=cam_cu(470, BC, z=5.8), fx={"glints":orb(dict(CH, dy=60), 14, FOG, base=0.3, gain=1.0, core=False)}, size="closeup")
shot("in your heart", at("l09",0), BC,
     [A(x=470, pose="stand", speech=False, adjust=dict(CALM, **SIDE))],
     cam=cam_ins(490, FL[BC]-HEAD+120, z=8.5, dz=0.3), fx={"glints":orb(CH, 16, FOG, base=0.35, gain=1.0, on=[-1, 1.0], core=False) + orb(CH, 12, BLADE, base=0.7)}, size="insert")
shot("take your stand", at("l10",0), PN,
     [A(x=480, pose="stand", speech=False, adjust=dict(PROUD, **SIDE), actions=BLINK(1.0))],
     cam=cam_full(520, PN, z=2.45), fx={"glints":orb(HANDJ, 18, BLADE, base=0.8)}, size="full")
shot("stand up", at("l11",0), CO,
     [K(x=540, face=-1, pose="stand", adjust=dict(CALM, **KPALM), actions=BLINK(0.9))],
     cam=cam_med(540, CO, z=4.0), fx={"glints":[crown("krishna", size=120, base=0.25)] + orb({"world":[420, FL[CO]-300]}, 20, BLADE, base=0.7)}, size="medium")
shot("the teaching", at("l12",0), FC,
     [A(x=400, pose="stand", speech=False, adjust=dict(CALM, **SIDE), actions=BLINK(1.2)),
      K(x=640, face=-1, pose="stand", speech=False, adjust=dict(CALM, **KPALM))],
     cam=cam_full(520, FC, z=2.35), fx={"glints":[crown("krishna", size=80, base=0.12)] + orb({"who":"arjuna","joint":"crown","dy":-20}, 14, BLADE, base=0.5)}, size="full")
shot("my reading", at("l13",0), PN,
     [A(x=470, face=-1, pose="stand", speech=False, adjust=dict(CALM), actions=BLINK(0.6))],
     cam=cam_cu(470, PN, z=5.6), fx={"glints":form(400, PN, y=FL[PN]-300, size=120)}, size="closeup")
NM = rel("l14",0,"l14",6)
shot("name the doubt", at("l14",0), PN,
     [A(x=470, pose="stand", speech=False, adjust=dict(CALM, **SIDE), actions=[["pose",NM-0.5,0.4,{"nod":12},"soft"],["pose",NM+0.4,0.5,{"nod":-4},"soft"]])],
     cam=cam_med(480, PN, z=4.0), fx={"glints":fog(26, on=[-1, NM + 0.1]),
                                       "spark":blade(NM - 0.2, [(600, FL[PN]-330), (480, FL[PN]-230), (380, FL[PN]-120)], dur=0.45, size=28)}, size="medium")
shot("cut it", at("l14",8), PN,
     [A(x=470, pose="stand", speech=False, adjust=dict(HAPPY, **SIDE))],
     cam=cam_ins(490, FL[PN]-HEAD+120, z=8.5, dz=0.3), fx={"glints":orb(CH, 14, BLADE, base=0.6, at_=[0.1])}, size="insert")
PS = rel("l15",0,"l15",2)
shot("press submit", at("l15",0), FC,
     [A(x=400, pose="stand", speech=False, adjust=dict(PROUD, **REACH), actions=[["walk",0.0,0.6,{"from":380,"to":420}],["pose",PS,0.4,{"arm_near":[66,62]},"soft"]])],
     cam=cam_full(500, FC, z=2.45), fx={"glints":form(530, FC, size=150) + [{"world":[530, FL[FC]-230], "size":420, "base":0, "peak":0, "color":FORM, "gain":2.0, "at":[PS], "flash":0.8}]}, size="full")
shot("voice finishes", at("l15",4), FC,
     [A(x=430, face=-1, pose="stand", speech=False, adjust=dict(HAPPY), actions=BLINK(0.5))],
     cam=cam_cu(430, FC, z=5.8), fx={"glints":orb(HANDJ, 12, BLADE, base=0.6)}, size="closeup")
card_and_loop("l16", "l15", 6, CO, [[0,474,FL[BC]-237,4.3,960,"lin"],[0.9,470,FL[BC]-235,4.0,960,"inout"],[1,470,FL[BC]-235,4.0,960,"lin"]],
              {"glints":fog(44)})
save()
