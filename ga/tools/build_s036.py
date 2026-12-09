#!/usr/bin/env python3
"""Short s036 (English): three words killed your dream: people will talk -> Gita 12.15 (the world does not shrink from him,
he does not shrink from the world; freed from joy, anger, fear: dear to me). Idea-object: EYES OF LIGHT, pairs of warm glints that
snap open whenever Arjuna steps forward; they crowd closer; at the end they soften, part and let him through.
Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s036"
FEET = 1425; HEAD = 262
PN, FC, CO, GA = 1470, 1460, 1450, 1470            # floors: palace_night forest_clearing cosmic gold_army
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
def rel(cl, cw, line, word, lead=0.06): return round(W[line][word] - (W[cl][cw] - lead), 2)
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
G = lambda who, **k: {"character":who,"scale":2.0,"speech":False, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
SHAME = {"brow":1.6,"smile":-0.6,"nod":16,"lean":4}; HEADUP = {"smile":0.8,"nod":-6,"brow":0.2}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
PALM = {"arm_near":[38,92],"hn":1}                  # open palm at chest height, the leaf lying on it
FISTUP = {"arm_near":[38,92],"hn":0}                # fingers closed over it, still at the chest
FIST = {"arm_near":[28,36],"hn":0}                  # fist dropped to the hip, hiding it
OFFER = {"arm_near":[84,14],"arm_far":[84,14],"hn":1,"hf":1}     # both hands held out, palms up
LAMP = {"arm_near":[60,70],"hn":1}                  # a guest carries his big gold gift
KPALM = {"arm_near":[80,16],"hn":1}                 # Krishna's palm out to receive
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)

EYEC = (1.0, 0.80, 0.42); SOFT = (1.0, 0.82, 0.55); COOL = (0.80, 0.93, 1.0); GOLD = (1.0, 0.80, 0.42)
STEP = {"arm_near":[20,30],"hn":2}; HALT = {"arm_near":[46,70],"hn":1}      # hand out as if stopped
OFFER = {"arm_near":[70,40],"hn":1}; KPALM = {"arm_near":[80,16],"hn":1}
def crown(who, **k): return dict({"who":who,"joint":"crown","size":110,"base":0.18,"peak":0.6,"period":2.6,"color":COOL}, **k)
def pair(x, y, t=None, size=40, gap=50, base=0.95, gain=1.6, halo=3.6, off=None, color=EYEC, ph=0.0):
    """one pair of eye-lights (+ halo): snaps open at t (shot-relative), closes at off"""
    out = []; size = size*2.4; gap = size*0.62; halo = halo*0.8
    for dx in (-gap/2, gap/2):
        out.append({"world":[x+dx, y],"size":size,"base":base,"peak":0.25,"period":2.0,"phase":ph,"color":color,"gain":gain})
    out.append({"world":[x, y],"size":round(size*halo),"base":0.34,"peak":0.06,"period":3.0,"phase":ph,"color":color})
    for g in out:
        a = -1 if t is None else t
        if t is not None: g["at"] = [t]; g["flash"] = 0.5
        if t is not None or off is not None: g["on"] = [a, 99 if off is None else off]
    return out
def ring(pts, t0=None, dt=0.12, **k):
    out = []
    for i, (x, y, s) in enumerate(pts):
        out += pair(x, y, None if t0 is None else t0 + i*dt, size=s, gap=round(s*1.25), ph=i*0.31, **k)
    return out
def soft(pts, **k): return ring(pts, base=0.38, gain=0.8, halo=3.0, color=SOFT, **k)

# ============ HOOK (palace_night): he steps forward, eye-pairs snap open, he pulls back ============
EO = rel("l01",0,"l01",2)                                              # eyes snap open on "killed"
OPEN_EYES = lambda t: ring([(390, PN-430, 46), (640, PN-250, 48), (620, PN-440, 40), (385, PN-110, 40)], t, 0.1)
shot("step", 0, "palace_night",
     [A(x=470, pose="stand", speech=False, adjust=dict(WORRY, **STEP), actions=[["walk",0.0,EO,{"from":440,"to":500}],["pose",EO,0.3,dict(TENSE, **HALT),"soft"]] + BLINK(EO+0.5))],
     cam=[[0,500,PN-230,3.4,960,"lin"],[1,500,PN-230,3.6,960,"inout"]],
     fx={"glints":pair(610, PN-560, None, 44) + pair(380, PN-560, None, 38) + OPEN_EYES(EO)}, size="medium")
shot("people talk", at("l01",5), "palace_night",
     [A(x=520, pose="stand", speech=False, adjust=dict(TENSE, **HALT), actions=[["pose",0.3,0.5,{"nod":14,"brow":2.4},"soft"]] + BLINK(1.0))],
     cam=[[0,520,PN-HEAD+4,6.2,820,"lin"],[1,520,PN-HEAD+4,5.8,820,"out"]],
     fx={"glints":ring([(590, PN-215, 60), (452, PN-130, 44)], 0.15, 0.25)}, size="closeup")
# ============ the job, the words, the clothes ============
shot("job", at("l02",0), "palace_night",
     [A(x=380, pose="stand", speech=False, adjust=dict(SAD, **STEP), actions=[["walk",0.0,0.9,{"from":340,"to":400}],["pose",1.0,0.5,dict(TENSE, **HALT),"soft"]])],
     cam=[[0,480,PN,2.1,FEET,"lin"],[1,470,PN-10,2.25,FEET,"inout"]],
     fx={"glints":ring([(600, PN-280, 70), (700, PN-200, 64), (560, PN-400, 60)], 0.9, 0.12)}, size="wide")
shot("words", at("l02",6), "palace_night",
     [A(x=430, pose="stand", speech=False, adjust=dict(WORRY, arm_near=[70,60], hn=5), actions=[["pose",0.6,0.4,dict(SAD, arm_near=[28,36], hn=0),"soft"]]),
      G("duryodhana", x=680, face=-1, pose="stand")],
     cam=[[0,555,PN-200,2.4,960,"lin"],[1,560,PN-205,2.6,960,"inout"]],
     fx={"glints":ring([(555, PN-380, 46)], 0.3)}, size="medium")
shot("not say", at("l02",8), "palace_night",
     [A(x=500, pose="stand", speech=False, adjust=dict(SHAME), actions=[["pose",0.2,0.5,{"nod":18},"soft"]] + BLINK(0.9))],
     cam=[[0,500,PN-HEAD,5.6,860,"lin"],[1,500,PN-HEAD,6.2,860,"inout"]],
     fx={"glints":pair(588, PN-215, None, 60)}, size="closeup")
shot("clothes", at("l02",12), "palace_night",
     [A(x=560, face=-1, pose="stand", speech=False, adjust=dict(SHAME, **STEP), actions=[["walk",0.1,1.6,{"from":560,"to":420}]])],
     cam=[[0,520,PN,2.2,FEET,"lin"],[1,470,PN-10,2.3,FEET,"inout"]],
     fx={"glints":ring([(680, PN-250, 54), (300, PN-330, 50)], 0.1, 0.3)}, size="full")
# ============ each time you stepped forward, a hundred eyes opened ============
shot("stepped", at("l03",0), "palace_night",
     [A(x=380, pose="stand", speech=False, adjust=dict(WORRY, **STEP), actions=[["walk",0.0,1.4,{"from":340,"to":460}]])],
     cam=[[0,430,PN-120,3.0,1300,"lin"],[1,470,PN-120,3.2,1300,"inout"]],
     fx={"glints":ring([(620, PN-260, 40)], rel("l03",0,"l03",4))}, size="medium")
H0 = rel("l03",5,"l03",5)
HUND = [(360, PN-420, 40), (720, PN-400, 42), (330, PN-200, 38), (760, PN-220, 40), (540, PN-560, 36), (420, PN-680, 32),
        (660, PN-700, 32), (330, PN-560, 30), (760, PN-560, 30), (440, PN-80, 30), (700, PN-90, 30), (560, PN-760, 28)]
shot("hundred eyes", at("l03",5), "palace_night",
     [A(x=540, pose="stand", speech=False, adjust=dict(TENSE, **HALT), actions=[["pose",0.6,0.5,{"nod":12,"lean":-4},"soft"]] + BLINK(1.6))],
     cam=[[0,540,PN-60,2.0,1550,"lin"],[1,540,PN-60,2.2,1550,"inout"]],
     fx={"glints":ring(HUND, H0 + 0.05, 0.14)}, size="wide")
# ============ Krishna answered it from both sides (forest_clearing) ============
shot("krishna", at("l04",0), "forest_clearing",
     [K(x=600, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["walk",0.0,0.8,{"from":660,"to":600}],["open_palms",0.9,0.7,{},"soft"]] + BLINK(1.6))],
     cam=[[0,610,FC-210,2.7,900,"lin"],[1,600,FC-215,2.9,900,"inout"]],
     fx={"glints":[crown("krishna", at=[0.5])] + pair(420, FC-240, None, 30, 38, base=0.5, gain=1.0)}, size="medium")
shot("both sides", at("l04",3), "forest_clearing",
     [A(x=400, pose="stand", speech=False, adjust=dict(WORRY, **HALT)), K(x=680, face=-1, pose="stand", speech=False, adjust=dict(CALM, arm_near=[60,50], hn=1))],
     cam=[[0,540,FC,1.7,FEET,"lin"],[1,540,FC-10,1.85,FEET,"inout"]],
     fx={"glints":pair(230, FC-260, 0.1, 46, 58) + pair(850, FC-260, 0.3, 46, 58) + [crown("krishna", size=90, base=0.14)]}, size="full")
# ============ Krishna: the one the world does not shrink from ... ============
shot("the one", at("l05",0), "forest_clearing",
     [K(x=560, face=-1, pose="stand", adjust=dict(CALM, **KPALM), actions=BLINK(1.2))],
     cam=[[0,545,FC-HEAD+30,4.0,900,"lin"],[1,550,FC-HEAD+30,4.4,900,"inout"]],
     fx={"glints":[crown("krishna", size=90, base=0.14)] + soft([(380, FC-330, 36)])}, size="medium")
shot("world", at("l05",2), "gold_army",
     [A(x=450, pose="stand", speech=False, adjust=dict(CALM), actions=BLINK(0.8)),
      G("dhrishtadyumna", x=640, face=-1, pose="stand", adjust={"smile":0.6}), G("drona", x=790, face=-1, pose="stand", adjust={"smile":0.4})],
     cam=[[0,560,GA,1.6,FEET,"lin"],[1,580,GA-10,1.7,FEET,"inout"]],
     fx={"glints":soft([(640, GA-420, 50), (790, GA-420, 50)])}, size="wide")
shot("and who", at("l05",8), "gold_army",
     [A(x=500, pose="stand", speech=False, adjust=dict(WORRY), actions=[["pose",0.5,0.8,dict(HEADUP),"soft"]] + BLINK(1.4))],
     cam=[[0,500,GA-HEAD+20,5.6,840,"lin"],[1,500,GA-HEAD+20,6.0,840,"inout"]],
     fx={"glints":ring([(590, GA-210, 60), (430, GA-120, 44)], None)}, size="closeup")
shot("from world", at("l05",13), "gold_army",
     [A(x=360, pose="stand", speech=False, adjust=dict(HEADUP, **OFFER), actions=[["walk",0.0,1.4,{"from":360,"to":480}]]),
      G("bhishma", x=700, face=-1, pose="stand", adjust={"smile":0.5})],
     cam=[[0,500,GA,1.9,FEET,"lin"],[1,540,GA-10,2.0,FEET,"inout"]],
     fx={"glints":pair(700, GA-430, None, 46, 56)}, size="full")
# ============ cosmic: free from joy, anger, fear ... dear to me (big moment on "dear") ============
shot("free", at("l06",0), "cosmic",
     [A(x=470, pose="stand", speech=False, adjust=dict(TENSE, **HALT), actions=[["pose",1.0,0.8,dict(CALM, arm_near=[28,36], hn=1),"soft"]])],
     cam=[[0,490,CO,2.1,FEET,"lin"],[1,500,CO-20,2.3,FEET,"inout"]],
     fx={"glints":ring([(330, CO-380, 50), (650, CO-360, 50)], None, off=1.6)}, size="full")
J = [rel("l06",5,"l06",w) for w in (5, 6, 8)]
shot("joy anger fear", at("l06",5), "cosmic",
     [A(x=430, pose="stand", speech=False, adjust=dict(CALM), actions=BLINK(1.0))],
     cam=[[0,520,CO-250,3.4,980,"lin"],[1,525,CO-250,3.5,980,"lin"]],
     fx={"glints":pair(600, CO-370, J[0], 40, 50, off=J[0]+0.55) + pair(650, CO-260, J[1], 40, 50, color=(1.0,0.55,0.45), off=J[1]+0.55)
                 + pair(590, CO-160, J[2], 40, 50, color=(0.7,0.8,1.0), off=J[2]+0.7)}, size="medium")
DR = rel("l06",9,"l06",12)                                             # "dear", shot-relative
shot("dear", at("l06",9), "cosmic",
     [A(x=450, pose="stand", speech=False, adjust=dict(CALM), actions=[["pose",DR,0.6,{"smile":1.0,"nod":-5},"soft"]]),
      K(x=650, face=-1, pose="stand", adjust={"smile":0.3}, actions=[["pose",DR-0.4,0.4,{"arm_near":[88,10],"hn":1},"soft"],["pose",DR,0.35,{"smile":0.9},"soft"]])],
     cam=[[0,550,CO-205,2.6,940,"lin"],[1,550,CO-205,2.6,940,"lin"]],
     fx={"glints":soft([(330, CO-300, 40), (770, CO-310, 40)]) + [crown("krishna", size=90, base=0.12)],
         "spark":{"size":34,"color":EYEC,"trail":0.1,"flutter":0.6,"t_in":DR-0.05,"path":[[0,{"who":"arjuna","joint":"heart"}],[9,{"who":"arjuna","joint":"heart"}]],
                  "gkeys":[[DR-0.05,0.0],[DR+0.25,2.2],[DR+1.2,1.2]]}},
     size="medium", after=[["bloom",DR,1.6,550,1000,520,0.28]])
# ============ gold_army: both halves count ============
shot("both halves", at("l07",0), "gold_army",
     [K(x=600, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["open_palms",0.3,0.8,{},"soft"]] + BLINK(1.8))],
     cam=[[0,590,GA-180,2.4,980,"lin"],[1,585,GA-185,2.6,980,"inout"]],
     fx={"glints":[crown("krishna")] + soft([(400, GA-300, 40)])}, size="medium")
shot("live so", at("l07",3), "gold_army",
     [A(x=430, pose="stand", speech=False, adjust=dict(HAPPY), actions=[["namaste",0.3,1.0,{},"soft"]]),
      G("dhrishtadyumna", x=650, face=-1, pose="stand", adjust={"smile":0.9})],
     cam=[[0,540,GA,1.8,FEET,"lin"],[1,540,GA-10,1.95,FEET,"inout"]],
     fx={"glints":soft([(650, GA-440, 46)])}, size="full")
# ============ my reading: be gentle, still take your step ============
shot("reading", at("l08",0), "forest_clearing",
     [A(x=500, pose="stand", speech=False, adjust=dict(CALM), actions=[["pose",0.6,0.6,{"brow":0.4,"nod":-4,"smile":0.6},"soft"]] + BLINK(1.2))],
     cam=[[0,500,FC-HEAD+20,6.0,840,"lin"],[1,500,FC-HEAD+20,5.4,840,"out"]],
     fx={"glints":soft([(588, FC-215, 56)])}, size="closeup")
shot("gentle", at("l08",3), "forest_clearing",
     [A(x=420, pose="stand", speech=False, adjust=dict(HAPPY), actions=[["namaste",0.2,1.0,{},"soft"]]),
      G("drona", x=650, face=-1, pose="stand", adjust={"smile":0.8})],
     cam=[[0,540,FC-200,2.5,960,"lin"],[1,540,FC-205,2.7,960,"inout"]],
     fx={"glints":soft([(650, FC-420, 40)])}, size="medium")
TS = rel("l08",7,"l08",9)
shot("take step", at("l08",7), "palace_night",
     [A(x=380, pose="stand", speech=False, adjust=dict(HEADUP, **STEP), actions=[["walk",TS-0.2,1.6,{"from":380,"to":560}]])],
     cam=[[0,470,PN,2.1,FEET,"lin"],[1,540,PN-10,2.25,FEET,"inout"]],
     fx={"glints":ring([(560, PN-300, 56), (640, PN-200, 50)], None, off=TS+0.3) + soft([(220, PN-320, 46), (880, PN-300, 46)], t0=TS+0.2)}, size="full")
# ============ verse card (plain dark) + loop ============
shot("card", at("l09",0,0.3), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,FEET+170,"lin"],[1,540,CO,1.62,FEET+170,"inout"]], verse_card="l09",
     fx={"spark":{"size":22,"color":EYEC,"flutter":2,"trail":0.2,"gain":0.8,"path":[[0,560,1150],[7.5,600,900,{"ease":"inout"}]]}}, after=[["bloom",0.0,3.2,540,1100,520,0.14]])
S.append({"name":"loop","at": round((TL["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,500,PN-230,3.6,960,"lin"],[0.9,500,PN-230,3.4,960,"inout"],[1,500,PN-230,3.4,960,"lin"]],
              "glints":OPEN_EYES(0.6)}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
