#!/usr/bin/env python3
"""Short s031 shot plan: lonely at night (500 contacts, nobody to call) -> Gita 6.30 (whoever sees Me everywhere, I am never
out of his sight). Idea-object: ONE WINDOW-LIGHT that never goes out: a warm rectangle of light (the rectangular "phone" glint
shape, never in a hand). A row of window-lights goes out one by one; this one stays: behind him in frame 1, at his shoulder in
the middle, beside him at the end. Frame 1: bedchamber, Arjuna seated on the bed's edge, lights going out behind him.
Modern illustration, not a Mahabharata event. No props, no building (glints only). Structure from build_s025.py. Voice first."""
import json, sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s031"
FEET = 1425; HEAD = 262; HS = 180
SEA, BED, PAL, COS = 1460, 1470, 1470, 1450          # floors: seaside_army, bedchamber, palace_night, cosmic
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
WARM = (1.0, 0.80, 0.46); WHITE = (1.0, 0.97, 0.92); COOL = (0.80, 0.93, 1.0)
def win(x, y, size=70, off=None, gain=2.0, **k):
    """a window-light (warm lit rectangle). off=t: it switches off at shot-relative t."""
    g = {"shape":"phone","world":[round(x), round(y)],"size":size,"base":1.0,"peak":0.15,"period":3.1,"color":WARM,"gain":gain}
    if off is not None: g["on"] = [0.0, off]
    g.update(k); return g
def crown(who, **k): return dict({"who":who,"joint":"crown","size":110,"base":0.16,"peak":0.85,"period":2.6,"color":COOL}, **k)
def drift(path, **k):
    d = {"size":22,"flutter":1.5,"trail":0.5,"color":WARM,"path":path}; d.update(k); return d
BX = 820; BST = ["stool", BX, 1412, 74]                 # bed end (s025 / s019 / s007 geometry)
ASIT = lambda **k: A(x=BX, support="stool", pose="sit", face=-1, speech=False, **k)
WY = 1010                                               # window row height (bedchamber, world)
ONE = (700, WY)                                         # the one window that stays lit (behind his shoulder in frame 1)
def row(offs, size=62):
    """the row of window-lights; offs = switch-off times (None = stays lit) for x = 560, 630, 700(the one), 770, 840."""
    return [win(x, WY + (6 if i % 2 else 0), size=size, off=o) for i, (x, o) in enumerate(zip([560, 630, 700, 770, 840], offs))]
def shoulder(x, floor, face=1, size=60, **k): return win(x - 62 * face, floor - 236, size=size, **k)   # behind his near shoulder

# ============ HOOK: the lights go out behind him ============
OPEN_CAM = [[0,745,1200,3.0,900,"lin"],[1,745,1200,3.15,900,"inout"]]
OPEN_CAST = lambda: [ASIT(adjust=dict(SAD, nod=14), actions=[["pose",0.4,0.9,{"nod":18,"lean":5},"soft"]] + BLINK(2.2))]
shot("lights out", 0, "bedchamber", OPEN_CAST(), cam=OPEN_CAM, before=[BST], size="medium",
     fx={"glints":row([0.7, 1.4, None, 2.1, 2.8], size=84)})
shot("no one", at("l01",3), "palace_night",
     [A(x=540, pose="stand", speech=False, adjust=dict(SAD, eye=1.0), actions=[["pose",0.5,0.8,{"nod":16,"brow":-1.4},"soft"]] + BLINK(1.4))],
     cam=[[0,548,PAL-HEAD+4,5.5,820,"lin"],[1,548,PAL-HEAD+4,6.1,820,"inout"]], size="medium",
     fx={"glints":[shoulder(540, PAL, size=40)]})
shot("krishna said", at("l01",9), "seaside_army",
     [K(x=560, face=-1, pose="stand", actions=[["pose",0.1,0.6,{"smile":0.8,"nod":4},"soft"]] + BLINK(0.9))],
     cam=[[0,560,SEA-190,2.6,940,"lin"],[1,565,SEA-200,2.9,940,"inout"]], size="medium",
     fx={"glints":[crown("krishna", at=[0.3]), win(470, SEA-250, size=60)]})
shot("way of seeing", at("l01",11), "cosmic",
     [K(x=540, pose="stand", speech=False, actions=[["open_palms",0.2,0.9,{},"soft"],["pose",1.3,0.6,{"smile":0.8},"soft"]])],
     cam=[[0,540,COS,1.2,FEET+120,"lin"],[1,540,COS,1.4,FEET+120,"inout"]],
     fx={"glints":[win(680, COS-230, size=110, gain=2.4), crown("krishna", at=[0.6])]},
     after=[["bloom",0.3,1.2,540,1050,500,0.14]])
shot("never out", at("l01",16), "bedchamber",
     [ASIT(adjust=dict(SAD, nod=10), actions=[["pose",0.3,0.7,{"nod":4,"brow":0.6},"soft"]])],
     cam=[[0,700,BED,1.6,FEET+20,"lin"],[1,710,BED,1.7,FEET+20,"inout"]], before=[BST],
     fx={"glints":row([0.05, 0.05, None, 0.05, 0.05], size=90)})
# ============ the lights go out one by one; the empty place beside him ============
shot("one by one", at("l02",0), "bedchamber", [ASIT(adjust=SAD)],
     cam=[[0,680,WY,3.6,560,"lin"],[1,672,WY,3.9,560,"inout"]], before=[BST], size="insert",
     fx={"glints":row([0.6, 1.3, None, 0.9, 1.9], size=56)})
shot("beside", at("l02",7), "bedchamber",
     [ASIT(adjust=dict(SAD, nod=16), actions=[["pose",0.2,0.9,{"nod":20,"lean":6,"brow":-1.4},"soft"]] + BLINK(1.2))],
     cam=[[0,BX-10,1300,3.6,1000,"lin"],[1,BX+70,1320,3.6,1000,"inout"]], before=[BST], size="medium",
     fx={"glints":[win(BX+95, 1215, size=44)]})
shot("empty", at("l02",13), "palace_night",
     [A(x=380, pose="stand", speech=False, adjust=SAD, actions=[["walk",0.0,1.6,{"from":380,"to":480}]])],
     cam=[[0,450,PAL,1.5,FEET+40,"lin"],[1,490,PAL,1.5,FEET+40,"out"]],
     fx={"glints":[{"shape":"phone","who":"arjuna","joint":"crown","dx":-70,"dy":40,"size":70,"base":1.0,"peak":0.15,"period":3.1,"color":WARM,"gain":2.0}]})
# ============ Krishna told Arjuna ============
shot("told arjuna", at("l03",0), "seaside_army",
     [A(x=380, pose="stand", speech=False, adjust=dict(SAD, nod=8)),
      K(x=640, face=-1, pose="stand", speech=False, actions=[["pose",0.3,0.6,{"smile":0.8,"nod":4},"soft"]])],
     cam=[[0,520,SEA,1.1,FEET+40,"lin"],[1,510,SEA,1.2,FEET+40,"inout"]],
     fx={"glints":[shoulder(380, SEA, size=80), crown("krishna", at=[0.5])]})
# ============ Krishna 6.30 ============
shot("sees me", at("l04",0), "seaside_army",
     [K(x=560, face=-1, pose="stand", actions=[["open_palms",0.2,0.8,{},"soft"],["pose",1.0,0.5,{"smile":0.7,"nod":-3}]])],
     cam=[[0,570,SEA-150,2.2,1000,"lin"],[1,575,SEA-160,2.45,1000,"inout"]], size="medium",
     fx={"glints":[crown("krishna", at=[0.4]), win(440, SEA-240, size=64)]})
shot("everywhere", at("l04",3), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=dict(CALM, eye=1.0), actions=[["pose",0.3,0.8,{"nod":-6,"smile":0.5},"soft"]])],
     cam=[[0,540,COS-HS,2.0,1000,"lin"],[1,540,COS-HS,2.2,1000,"inout"]], size="medium",
     fx={"glints":[shoulder(540, COS, size=60)], "spark":drift([[0,300,COS-420],[1.2,780,COS-330,{"ease":"inout"}],[2.4,560,COS-120,{"ease":"inout"}]], size=18)},
     after=[["bloom",0.0,1.4,540,1100,520,0.12]])
shot("in me", at("l04",4), "cosmic",
     [K(x=540, pose="stand", actions=[["pose",0.1,0.5,{"smile":0.8,"nod":-3},"soft"]] + BLINK(1.0))],
     cam=[[0,546,COS-HEAD+4,5.4,820,"lin"],[1,546,COS-HEAD+4,6.0,820,"inout"]], size="medium",
     fx={"glints":[crown("krishna", size=80, at=[0.3]), win(470, COS-230, size=36)]})
shot("for him", at("l05",0), "seaside_army",
     [A(x=480, pose="stand", speech=False, adjust=dict(WORRY, eye=1.0), actions=[["pose",0.4,0.7,{"nod":2,"brow":0.3,"smile":0.3},"soft"]] + BLINK(1.1))],
     cam=[[0,488,SEA-HEAD+4,5.6,820,"lin"],[1,488,SEA-HEAD+4,6.2,820,"inout"]], size="medium",
     fx={"glints":[shoulder(480, SEA, size=36)]})
shot("never lost", at("l05",4), "seaside_army",
     [K(x=480, pose="stand", actions=[["pose",0.1,0.6,{"smile":0.9,"nod":-2},"soft"],["open_palms",0.8,0.8,{},"soft"]])],
     cam=[[0,470,SEA-HS,3.2,980,"lin"],[1,470,SEA-HS,3.4,980,"inout"]], size="medium",
     fx={"glints":[crown("krishna", at=[0.5]), win(590, SEA-250, size=54)]})
shot("and he", at("l05",8), "palace_night",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.3,0.8,{"nod":-6,"smile":0.6,"brow":0.3},"soft"]])],
     cam=[[0,580,PAL-HS,2.6,1000,"lin"],[1,585,PAL-HS,2.85,1000,"inout"]], size="medium",
     fx={"glints":[shoulder(600, PAL, face=-1, size=60)]})
shot("my sight", at("l05",11), "seaside_army",
     [K(x=360, pose="stand", speech=False, actions=[["pose",0.1,0.8,{"arm_near":[40,70],"hn":1,"smile":0.8},"soft"]]),
      A(x=620, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.4,0.6,{"nod":-4,"smile":0.5},"soft"]])],
     cam=[[0,490,SEA,1.3,FEET+60,"lin"],[1,500,SEA,1.4,FEET+60,"inout"]],
     fx={"glints":[shoulder(620, SEA, face=-1, size=80), crown("krishna", at=[0.4])]})
# ============ honesty: you still need people; the promise is to the one who sees ============
shot("not mean", at("l06",0), "palace_night",
     [A(x=700, face=-1, pose="stand", speech=False, adjust=WORRY, actions=[["walk",0.0,1.8,{"from":700,"to":560}]] + BLINK(2.0))],
     cam=[[0,640,PAL,1.25,FEET+30,"lin"],[1,580,PAL,1.25,FEET+30,"out"]],
     fx={"glints":[{"shape":"phone","who":"arjuna","joint":"crown","dx":70,"dy":40,"size":80,"base":1.0,"peak":0.15,"period":3.1,"color":WARM,"gain":2.0}]})
shot("people", at("l06",3), "seaside_army",
     [A(x=360, pose="stand", speech=False, adjust=HAPPY, actions=[["walk",0.0,2.0,{"from":360,"to":470}]]),
      K(x=520, pose="stand", speech=False, adjust=HAPPY, actions=[["walk",0.0,2.0,{"from":520,"to":630}]])],
     cam=[[0,470,SEA-HS,1.8,1000,"lin"],[1,560,SEA-HS,1.8,1000,"inout"]],
     fx={"glints":[{"shape":"phone","who":"arjuna","joint":"crown","dx":-60,"dy":40,"size":66,"base":1.0,"peak":0.15,"period":3.1,"color":WARM,"gain":2.0}, crown("krishna", at=[0.6])]})
shot("promise", at("l06",7), "seaside_army",
     [K(x=600, face=-1, pose="stand", speech=False, actions=[["pose",0.1,0.6,{"smile":0.9,"nod":4},"soft"]] + BLINK(0.9))],
     cam=[[0,592,SEA-HEAD+4,5.0,840,"lin"],[1,592,SEA-HEAD+4,5.5,840,"inout"]], size="medium",
     fx={"glints":[crown("krishna", size=80, at=[0.4]), win(700, SEA-230, size=40)]})
shot("learns", at("l06",11), "bedchamber",
     [ASIT(adjust=dict(WORRY, nod=10), actions=[["pose",0.4,1.0,{"nod":-8,"brow":0.6,"smile":0.3},"soft"]] + BLINK(1.8))],
     cam=[[0,770,1230,2.4,960,"lin"],[1,760,1220,2.6,960,"inout"]], before=[BST], size="medium",
     fx={"glints":row([0.0, 0.0, None, 0.0, 0.0], size=70)})
# ============ tonight / tomorrow ============
shot("tonight", at("l07",0), "bedchamber",
     [ASIT(adjust=dict(CALM, eye=1.0), actions=[["pose",0.3,0.8,{"nod":-4,"smile":0.6},"soft"]] + BLINK(1.5))],
     cam=[[0,790,1150,4.2,900,"lin"],[1,785,1145,4.5,900,"inout"]], before=[BST], size="medium",
     fx={"glints":[win(*ONE, size=40, gain=2.4)]})
shot("tomorrow", at("l07",10), "palace_night",
     [A(x=520, pose="stand", speech=False, adjust=HAPPY, actions=[["pose",0.2,0.6,{"nod":-6},"soft"]] + BLINK(0.9))],
     cam=[[0,520,PAL,1.9,FEET+20,"lin"],[1,520,PAL,2.05,FEET+20,"inout"]],
     fx={"glints":[shoulder(520, PAL, size=70)]})
shot("one friend", at("l07",12), "seaside_army",
     [A(x=300, pose="stand", speech=False, adjust=HAPPY, actions=[["walk",0.0,1.3,{"from":300,"to":470}],["open_palms",1.4,0.6,{},"soft"]]),
      K(x=680, face=-1, pose="stand", speech=False, adjust=HAPPY, actions=[["pose",0.6,0.6,{"smile":1.0,"nod":-4},"soft"]])],
     cam=[[0,470,SEA,1.05,FEET+80,"lin"],[1,520,SEA,1.1,FEET+80,"out"]],
     fx={"glints":[{"shape":"phone","who":"arjuna","joint":"crown","dx":-70,"dy":40,"size":90,"base":1.0,"peak":0.15,"period":3.1,"color":WARM,"gain":2.0}, crown("krishna", at=[0.5])]})
# ============ verse card (one dark shot) + loop ============
shot("card", at("l08",0,0.86), "cosmic",
     [A(x=500, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,COS,1.5,FEET+170,"lin"],[1,540,COS,1.62,FEET+170,"inout"]], verse_card="l08",
     fx={"glints":[win(610, COS-200, size=70, gain=1.4)]},
     after=[["bloom",0.0,3.2,540,1100,520,0.14]])
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,745,1200,3.2,900,"lin"],[0.9,745,1200,3.0,900,"inout"],[1,745,1200,3.0,900,"lin"]], "glints":row([0.3, 0.6, None, 0.9, 1.2], size=84)}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
