#!/usr/bin/env python3
"""Short s041 (ENGLISH): ten complaints before lunch? -> Gita 9.1 (to you, who do not find fault, I shall declare this most
secret thing, wisdom together with knowledge; knowing it you will be freed from evil).
Idea-object: a CLOSED BUD OF LIGHT (pale-gold flame spark) resting above Krishna's palm. It stays shut while Arjuna's pointing
hand flicks from fault to fault (each fault a dull grey-blue flicker); when the hand comes down ("find fault") the bud
brightens, and on "Wisdom" it opens into a wide soft bloom (petal ring + halo) that lights Arjuna's face. The verse only
calls Arjuna "the uncarping"; the fault-finding mind is the narrator's reading (said in l10/l11).
Structure copied from build_s039.py, split-set two-shot staging from build_s030.py. Every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s041"
HEAD = 262; FL = 1520                                  # FL: floor line on screen for fulls/wides (79% of 1920)
SP, FC, PN, CO = 1462, 1460, 1470, 1450               # floors: split forest_clearing palace_night cosmic
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
def rel(cl, cw, line, word, lead=0.06): return round(W[line][word] - (W[cl][cw] - lead), 2)
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
FROWN = {"brow":2.4,"smile":-0.6,"nod":6,"lean":2}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
POINT = {"arm_near":[86,4],"hn":1}; POINT2 = {"arm_near":[78,24],"hn":1}; POINT3 = {"arm_near":[90,-12],"hn":1}
DOWN = {"arm_near":[20,24],"hn":1}; PALM = {"arm_near":[38,92],"hn":1}
OFFER = {"arm_near":[60,70],"hn":1}                   # Krishna's open palm held out (the bud rests above it)
def flicks(t0, n, step=0.55):
    """the pointing hand flicks from one fault to the next"""
    seq = [POINT2, POINT3, POINT]; return [["pose", round(t0 + i * step, 2), 0.18, seq[i % 3], "quick"] for i in range(n)]
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
BUDC = (1.0, 0.86, 0.52); WARM = (1.0, 0.80, 0.45); DULL = (0.62, 0.70, 0.82); PETAL = (1.0, 0.93, 0.72)
KH = lambda dx=8, dy=-60, who="krishna": {"who":who,"joint":"hand","dx":dx,"dy":dy}
def bud(size=34, gk=None, who="krishna", dx=8, dy=-60, world=None, **k):
    """the closed bud: a tight pale-gold flame above the palm"""
    p = world if world else KH(dx, dy, who)
    d = {"shape":"flame","size":size,"flutter":0.6,"orbit":0,"trail":0.05,"color":BUDC,"gain":1.0,
         "path":[[0, *p] if world else [0, p], [60, *p] if world else [60, p]]}
    if gk: d["gkeys"] = gk
    d.update(k); return d
KHX = lambda kx: kx + 85; KHY = lambda fl: fl - 302      # Krishna's OFFER hand (face=1), world coords, for inserts
def halo(c, size=170, base=0.30, color=BUDC, **k):
    g = dict(c) if isinstance(c, dict) else {"world":list(c)}
    g.update({"size":size,"base":base,"peak":0.12,"period":2.2,"color":color}); g.update(k); return g
def blossom(c, r=46, n=8, t=0.0, size=34, big=420, gain=1.6):
    """the opened bud: a ring of petals around c (dict joint or [x, y]) + a wide soft halo, opening at shot-relative t"""
    import math
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n - math.pi / 2
        g = dict(c) if isinstance(c, dict) else {"world":list(c)}
        if isinstance(c, dict):
            g["dx"] = g.get("dx", 0) + round(r * math.cos(a), 1); g["dy"] = g.get("dy", 0) + round(r * math.sin(a), 1)
        else:
            g["world"] = [round(c[0] + r * math.cos(a), 1), round(c[1] + r * math.sin(a), 1)]
        g.update({"size":size,"base":0.9,"peak":0.3,"period":2.0,"phase":i * 0.25,"color":PETAL,"gain":gain,"on":[t, 99]})
        out.append(g)
    out.append(halo(c, size=big, base=0.34, on=[t, 99], at=[t + 0.05], flash=1.2))
    return out
def faults(pts, t0, step=0.55, dur=0.9):
    """dull grey-blue flickers where the pointing hand lands (the faults); never brighter than the bud"""
    return [{"world":list(p),"size":70,"base":0.55,"peak":0.25,"period":0.9,"color":DULL,"gain":0.9,
             "on":[round(t0 + i * step, 2), round(t0 + i * step + dur, 2)]} for i, p in enumerate(pts)]

# ============ HOOK (split): Arjuna points at fault after fault; behind him Krishna holds out the closed bud ============
AX, KX = 590, 380
def open_cast(t_end=4):
    return [A(x=AX, pose="stand", speech=False, adjust=dict(FROWN, **POINT), actions=flicks(0.35, 5) + BLINK(2.4)),
            K(x=KX, pose="stand", speech=False, adjust=dict(CALM, **OFFER), actions=BLINK(1.5))]
OPEN_CAM = [[0,485,SP-170,2.9,1000,"lin"],[1,488,SP-172,3.1,1000,"inout"]]
OPEN_FAULTS = [(760, SP-250), (770, SP-150), (800, SP-320), (780, SP-200), (790, SP-270)]
shot("complaints", 0, "split", open_cast(), cam=OPEN_CAM, size="medium",
     fx={"spark":bud(40), "glints":[halo(KH(), size=230)] + faults(OPEN_FAULTS, 0.35)})
shot("lunch", at("l01",3), "split",
     [A(x=AX, pose="stand", speech=False, adjust=dict(FROWN, **POINT), actions=flicks(0.2, 3, 0.5) + [["pose",1.6,0.5,{"nod":12,"brow":2.8},"soft"]])],
     cam=[[0,AX+10,SP-HEAD+10,6.4,820,"lin"],[1,AX+10,SP-HEAD+10,5.9,820,"out"]], size="closeup",
     fx={"glints":[halo([AX-95, SP-245], size=220, base=0.45)] + faults([(AX+70, SP-240), (AX+80, SP-290), (AX+60, SP-215)], 0.2, 0.5)})
# ============ palace_night (blue): the traffic, the boss, the food, the weather ============
shot("traffic", at("l02",0), "palace_night",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=dict(FROWN, **POINT), actions=[["walk",0.0,1.0,{"from":640,"to":600}]] + flicks(0.9, 3, 0.6)),
      K(x=820, face=-1, pose="stand", speech=False, adjust=dict(CALM, **OFFER))],
     cam=[[0,600,PN,2.3,FL,"lin"],[1,620,PN-8,2.4,FL,"inout"]], size="wide",
     fx={"spark":bud(40), "glints":[halo(KH(), size=300)] + faults([(420, PN-170), (440, PN-260), (410, PN-120), (430, PN-220)], 0.3, 0.6)})
shot("food", at("l02",4), "palace_night",
     [A(x=560, face=-1, pose="stand", speech=False, adjust=dict(FROWN, **POINT), actions=flicks(0.1, 4, 0.55))],
     cam=[[0,470,PN-195,6.8,980,"lin"],[1,466,PN-195,7.2,980,"inout"]], size="insert",
     fx={"glints":[dict(g, size=110, gain=1.2) for g in faults([(425, PN-270), (412, PN-245), (430, PN-295), (418, PN-260)], 0.0, 0.55, 0.7)]})
shot("family", at("l03",0), "palace_night",
     [A(x=560, face=-1, pose="stand", speech=False, adjust=dict(SAD), actions=BLINK(0.6) + [["pose",1.4,0.6,{"nod":16,"brow":1.6},"soft"]])],
     cam=[[0,560,PN-HEAD+6,6.0,780,"lin"],[1,560,PN-HEAD+6,6.5,780,"inout"]], size="closeup",
     fx={"glints":[{"world":[490, PN-262],"size":90,"base":0.6,"peak":0.3,"period":0.8,"color":DULL,"gain":0.9},
                   halo([650, PN-225], size=200, base=0.32)]})
# ============ split, reversed staging: Krishna left offering, Arjuna turned away ============
NR = rel("l03",5,"l03",7)
shot("nothing right", at("l03",5), "split",
     [A(x=360, face=-1, pose="stand", speech=False, adjust=dict(FROWN, **POINT), actions=flicks(0.2, 2, 0.6) + [["pose",NR,0.4,{"nod":12},"soft"]]),
      K(x=580, face=-1, pose="stand", speech=False, adjust=dict(CALM, **OFFER))],
     cam=[[0,430,SP,2.25,FL,"lin"],[1,420,SP-6,2.35,FL,"inout"]], size="wide",
     fx={"spark":bud(44), "glints":[halo(KH(), size=340)] + faults([(200, SP-180), (190, SP-250)], 0.2, 0.6)})
# ============ forest_clearing: Krishna's deepest secret, ready to tell ============
shot("deepest secret", at("l04",0), "palace_night",
     [K(x=420, pose="stand", speech=False, adjust=dict(CALM, **OFFER), actions=BLINK(1.2))],
     cam=[[0,475,PN-275,6.4,800,"lin"],[1,478,PN-278,6.9,800,"inout"]], size="insert",
     fx={"spark":bud(34, gk=[[0,0.8],[1.2,1.1]]), "glints":[halo(KH(), size=240)]})
shot("ready to tell", at("l04",5), "palace_night",
     [K(x=420, pose="stand", speech=False, adjust=dict(HAPPY, **OFFER), actions=BLINK(0.7))],
     cam=[[0,470,PN-215,3.8,900,"lin"],[1,466,PN-218,4.1,900,"inout"]], size="full",
     fx={"spark":bud(34), "glints":[halo(KH(), size=240)]})
shot("but first", at("l05",0), "forest_clearing",
     [A(x=380, face=-1, pose="stand", speech=False, adjust=dict(FROWN, **POINT3), actions=flicks(0.3, 3, 0.6)),
      K(x=590, face=-1, pose="stand", speech=False, adjust=dict(CALM, **OFFER), actions=[["pose",1.0,0.5,{"nod":5},"soft"]])],
     cam=[[0,465,FC,2.6,FL-40,"lin"],[1,470,FC-8,2.75,FL-40,"inout"]], size="full",
     fx={"spark":bud(42), "glints":[halo(KH(), size=300)] + faults([(200, FC-260), (190, FC-190), (210, FC-300)], 0.3, 0.6)})
shot("one quality", at("l05",4), "forest_clearing",
     [A(x=500, face=-1, pose="stand", speech=False, adjust=dict(FROWN, **POINT3), actions=[["pose",0.6,0.4,{"nod":3,"brow":1.4},"soft"]] + BLINK(1.1))],
     cam=[[0,450,FC-200,3.6,1000,"lin"],[1,454,FC-205,3.9,1000,"inout"]], size="medium",
     fx={"glints":faults([(370, FC-310)], 0.0, 9, 9) + [halo([570, FC-150], size=280, base=0.40)]})
# ============ Krishna: to you, who do not find fault -> the pointing hand comes down ============
shot("to you", at("l06",0), "split",
     [K(x=420, pose="stand", adjust=dict(CALM, **OFFER), actions=BLINK(1.4))],
     cam=[[0,450,SP-205,3.4,980,"lin"],[1,452,SP-208,3.7,980,"inout"]], size="medium",
     fx={"spark":bud(40, gk=[[0,1.0],[1.2,1.25]]), "glints":[halo(KH(), size=300)]})
HD = 0.25
shot("find fault", at("l06",4), "split",
     [A(x=480, face=-1, pose="stand", speech=False, adjust=dict(WORRY, **POINT), actions=[["pose",HD,0.6,DOWN,"soft"],["pose",HD+0.5,0.5,{"brow":0.2,"nod":2},"soft"]])],
     cam=[[0,400,SP-190,5.6,980,"lin"],[1,410,SP-180,5.3,980,"out"]], size="insert",
     fx={"glints":faults([(320, SP-235)], -1, 9, HD + 1.3) + [halo([340, SP-330], size=260, base=0.45), {"world":[340, SP-330],"size":46,"base":0.9,"peak":0.2,"period":2.0,"color":PETAL,"gain":1.4,"on":[HD + 0.4, 99]}]})
# ============ the still breath: two-shot, Arjuna turns to the bud ============
shot("declare", at("l07",0), "split",
     [K(x=400, pose="stand", adjust=dict(CALM, **OFFER)),
      A(x=600, face=-1, pose="stand", speech=False, adjust=dict(CALM, **DOWN), actions=[["pose",0.4,0.5,{"nod":4,"brow":0.4},"soft"]] + BLINK(1.6))],
     cam=[[0,500,SP-215,3.0,960,"lin"],[1,500,SP-218,3.25,960,"inout"]], size="medium",
     fx={"spark":bud(42, gk=[[0,1.0],[2.0,1.4]]), "glints":[halo(KH(), size=320)]})
shot("secret thing", at("l07",5), "palace_night",
     [K(x=420, pose="stand", speech=False, adjust=dict(CALM, **OFFER))],
     cam=[[0,478,PN-278,6.8,800,"lin"],[1,480,PN-280,7.3,800,"inout"]], size="insert",
     fx={"spark":bud(36, gk=[[0,1.0],[0.8,1.5],[1.6,1.2]]), "glints":[halo(KH(), size=260, base=0.36)]})
# ============ cosmic: BIG MOMENT "Wisdom" -- the bud opens into a wide bloom that lights Arjuna's face ============
shot("wisdom", at("l08",0), "cosmic",
     [A(x=470, pose="stand", speech=False, adjust=dict(CALM, **DOWN), actions=[["pose",0.25,0.6,{"smile":1.0,"nod":-4,"brow":0.6},"soft"]] + BLINK(1.8)),
      K(x=650, face=-1, pose="stand", speech=False, adjust=dict(CALM, **OFFER))],
     cam=[[0,560,CO-225,3.3,980,"lin"],[1,560,CO-228,3.55,980,"inout"]], size="medium",
     fx={"spark":bud(40, gk=[[0,1.2],[0.12,2.4],[0.6,0.0]]),
         "glints":blossom(KH(), r=52, t=0.1, size=36, big=520) + [halo({"who":"arjuna","joint":"crown","dy":30}, size=200, base=0.0, color=WARM, at=[0.3], flash=2.4, peak=0.0)]},
     after=[["bloom",0.1,2.0,560,930,560,0.30]])
shot("knowledge", at("l08",2), "cosmic",
     [K(x=560, face=-1, pose="stand", adjust=dict(HAPPY, **OFFER), actions=BLINK(1.0))],
     cam=[[0,560,CO,2.4,FL-60,"lin"],[1,560,CO-8,2.55,FL-60,"inout"]], size="full",
     fx={"glints":blossom(KH(), r=56, t=-1, size=30, big=460, gain=1.4)})
# ============ palace_night: knowing it, freed from evil ============
shot("knowing it", at("l09",0), "palace_night",
     [A(x=520, face=-1, pose="stand", speech=False, adjust=dict(HAPPY), actions=BLINK(0.8) + [["pose",1.2,0.6,{"nod":-6},"soft"]])],
     cam=[[0,530,PN-HEAD+10,6.0,800,"lin"],[1,530,PN-HEAD+10,5.5,800,"out"]], size="closeup",
     fx={"glints":blossom([600, PN-235], r=26, t=-1, size=22, big=300, gain=1.3)})
FR = rel("l09",4,"l09",5)
shot("freed", at("l09",4), "palace_night",
     [A(x=480, pose="stand", speech=False, adjust=dict(HAPPY, **PALM), actions=[["pose",FR+0.2,0.6,{"smile":1.0,"nod":-8,"lean":-2},"soft"]]),
      K(x=680, face=-1, pose="stand", speech=False, adjust=dict(CALM, **OFFER))],
     cam=[[0,580,PN,2.3,FL,"lin"],[1,580,PN-8,2.45,FL,"inout"]], size="wide",
     fx={"glints":blossom(KH(), r=50, t=-1, size=34, big=520, gain=1.5) + [halo({"who":"arjuna","joint":"heart"}, size=220, base=0.0, color=WARM, at=[FR+0.1], flash=1.6, peak=0.0)]})
# ============ split: the narrator's honesty lines ============
shot("notice", at("l10",0), "split",
     [A(x=480, face=-1, pose="stand", speech=False, adjust=dict(CALM, **PALM), actions=[["walk",0.0,1.4,{"from":540,"to":480}]] + BLINK(2.0))],
     cam=[[0,440,SP,2.5,FL-40,"lin"],[1,430,SP-8,2.65,FL-40,"inout"]], size="full",
     fx={"glints":blossom({"who":"arjuna","joint":"hand","dx":-6,"dy":-30}, r=40, t=-1, size=34, big=340, gain=1.6)})
shot("fault-finding", at("l11",0), "palace_night",
     [A(x=560, face=-1, pose="stand", speech=False, adjust=dict(FROWN, **POINT), actions=flicks(0.3, 3, 0.5)),
      K(x=760, face=-1, pose="stand", speech=False, adjust=dict(CALM, **OFFER))],
     cam=[[0,620,PN-200,3.6,1000,"lin"],[1,630,PN-200,3.9,1000,"inout"]], size="medium",
     fx={"spark":bud(36, gk=[[0,0.6],[1,0.6]]), "glints":[halo(KH(), size=200, base=0.22)] + faults([(420, PN-250), (430, PN-180), (410, PN-300)], 0.3, 0.5)})
shot("my reading", at("l11",4), "split",
     [A(x=580, face=-1, pose="stand", speech=False, adjust=dict(CALM, **DOWN), actions=[["pose",0.5,0.5,{"nod":5},"soft"],["pose",1.3,0.5,{"nod":0,"smile":0.9},"soft"]] + BLINK(1.8))],
     cam=[[0,550,SP-HEAD+20,5.2,820,"lin"],[1,548,SP-HEAD+20,5.6,820,"inout"]], size="closeup",
     fx={"glints":blossom([490, SP-235], r=30, t=-1, size=26, big=320, gain=1.5)})
# ============ the practical step: before the next complaint, name one good thing ============
shot("before", at("l12",0), "forest_clearing",
     [A(x=470, face=-1, pose="stand", speech=False, adjust=dict(WORRY, **POINT3), actions=[["pose",0.9,0.5,DOWN,"soft"],["pose",1.5,0.5,dict(CALM, **PALM),"soft"]])],
     cam=[[0,420,FC,2.3,FL,"lin"],[1,410,FC-8,2.4,FL,"inout"]], size="wide",
     fx={"glints":faults([(270, FC-200)], 0.0, 9, 0.9)
         + blossom({"who":"arjuna","joint":"hand","dx":-6,"dy":-30}, r=44, t=1.6, size=40, big=400, gain=1.6)})
shot("good thing", at("l12",5), "forest_clearing",
     [A(x=520, face=-1, pose="stand", speech=False, adjust=dict(HAPPY, **PALM), actions=BLINK(0.9))],
     cam=[[0,460,FC-200,6.6,1000,"lin"],[1,460,FC-200,7.1,1000,"inout"]], size="insert",
     fx={"spark":bud(30, who="arjuna", dx=-6, dy=-30, gk=[[0,0.4],[0.5,1.4],[1.2,1.0]]),
         "glints":blossom({"who":"arjuna","joint":"hand","dx":-6,"dy":-30}, r=34, t=0.5, size=26, big=320, gain=1.4)})
shot("beside you", at("l13",0), "palace_night",
     [A(x=470, pose="stand", speech=False, adjust=dict(HAPPY), actions=[["pose",0.3,0.5,{"nod":-4},"soft"]] + BLINK(1.2)),
      K(x=650, face=-1, pose="stand", speech=False, adjust=dict(HAPPY, **OFFER))],
     cam=[[0,560,PN-170,2.9,1000,"lin"],[1,556,PN-172,3.1,1000,"inout"]], size="medium",
     fx={"glints":blossom(KH(), r=40, t=-1, size=26, big=360, gain=1.1)})
shot("ride home", at("l13",4), "forest_clearing",
     [A(x=480, pose="stand", speech=False, adjust=dict(CALM, **DOWN), actions=[["walk",0.0,1.3,{"from":430,"to":500}]] + BLINK(1.4))],
     cam=[[0,520,FC-HEAD+40,4.4,900,"lin"],[1,540,FC-HEAD+40,4.6,900,"inout"]], size="medium",
     fx={"glints":[halo({"who":"arjuna","joint":"heart","dy":4}, size=260, base=0.5),
                   {"who":"arjuna","joint":"heart","dy":4,"size":60,"base":0.95,"peak":0.2,"period":2.4,"color":PETAL,"gain":1.5}]})
# ============ verse card (plain dark) + loop ============
shot("card", at("l13",7,0.15), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,FL+80,"lin"],[1,540,CO,1.62,FL+80,"inout"]], verse_card="l14",
     fx={"spark":{"size":22,"color":PETAL,"flutter":0,"trail":0.5,"gain":0.8,"path":[[0,470,1150,{"ease":"lin"}],[7.5,610,1150,{"ease":"inout"}]]}},
     after=[["bloom",0.0,3.2,540,1100,520,0.14]])
S.append({"name":"loop","at": round((TL["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,488,SP-172,3.1,1000,"lin"],[0.9,485,SP-170,2.9,1000,"inout"],[1,485,SP-170,2.9,1000,"lin"]],
              "spark":bud(40), "glints":[halo(KH(), size=230)] + faults(OPEN_FAULTS[:2], 0.5)}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
