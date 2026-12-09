#!/usr/bin/env python3
"""Short s012 shot plan: self-sabotage -> Gita 6.5-6.6 (you are your own friend and your own enemy).
Idea-object: Arjuna's TWIN MADE OF LIGHT (a second Arjuna wrapped in a gold glow) and the glowing hand-mark it
leaves on his shoulder. Frame 1: the twin holds him back by the shoulder. Middle: they stand opposite, the glow
turns red on "enemy". End: the twin lifts him by the hand. Voice recorded first; every cut hangs on a real word."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s012"
FEET = 1425; HEAD = 262
FL = {"split":1462, "palace_night":1470, "battlefield":1458, "cosmic":1450}
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
S = []; FX = {}
class TwinD(dict): pass
def shot(name, when, set_, cast, cam, fx=None, **k):
    cast = sorted(cast, key=lambda c: not isinstance(c, TwinD))   # twin first: joint tracking ("who":"arjuna") follows the twin
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
GOLD = (1.0, 0.86, 0.52); RED = (1.0, 0.36, 0.26); COOL = (0.80, 0.93, 1.0); SCREEN = (0.50, 0.72, 1.0); WARM = (1.0, 0.72, 0.34)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6}, **k)
# --- the twin of light: a soft body glow + head glow around a second Arjuna (world coords; joint tracking finds the 1st Arjuna only)
def twin(x=None, set_=None, color=GOLD, base=0.52, g=1.0, **k):
    """the twin of light: tracked glows down the twin's body (twin is the first Arjuna in the cast)."""
    J = lambda joint, dy, size, b, ph: dict({"who":"arjuna","joint":joint,"dy":dy,"size":size*g,"base":b,"peak":0.35,"period":1.9,"phase":ph,"color":color,"gain":1.6}, **k)
    return [J("crown",10,160,base+0.2,0.0), J("heart",0,230,base+0.15,0.3), J("heart",70,200,base,0.55), J("heart",150,170,base-0.05,0.8),
            J("hand",0,120,base+0.3,0.15)]
def mark(x, y, color=GOLD, **k):   # the glowing hand-mark on his shoulder
    return dict({"world":[x, y], "size":90, "base":0.55, "peak":0.5, "period":1.4, "color":color}, **k)
TW = lambda x, face=1, **k: TwinD(A(x=x, face=face, pose="stand", speech=False, **k))   # the twin (second Arjuna)
HOLD = {"arm_near":[85,10],"hn":1}       # twin's arm out to the shoulder in front of him
GRAB = lambda dx=0, dy=0: None

# ============ HOOK: the twin of light holds him back ============
SPX = 520
shot("held back", 0, "split",
     [A(x=SPX, pose="stand", speech=False, adjust=dict(TENSE, lean=7), actions=[["walk",0.0,0.45,{"from":SPX-30,"to":SPX}],["pose",0.5,0.5,{"lean":2,"nod":4,"brow":2.0},"soft"],["pose",1.4,0.6,{"lean":7},"soft"]]),
      TW(SPX-95, adjust=HOLD, actions=[["walk",0.0,0.45,{"from":SPX-125,"to":SPX-95}]])],
     cam=[[0,SPX-40,FL["split"],1.75,FEET,"lin"],[1,SPX-40,FL["split"],1.95,FEET,"inout"]],
     fx={"glints": twin(SPX-95,"split") + [mark(SPX-12, FL["split"]-232, at=[0.5])]})
shot("not boss", at("l01",10), "palace_night",
     [A(x=540, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.2,0.5,{"brow":2.0,"nod":2}],["pose",0.8,0.14,{"eye":0.0}],["pose",0.94,0.16,{"eye":1.0}]])],
     cam=[[0,548,FL["palace_night"]-HEAD+4,5.4,820,"lin"],[1,546,FL["palace_night"]-HEAD+4,6.0,820,"inout"]], size="medium",
     fx={"glints":[mark(530, FL["palace_night"]-230)]})
shot("not luck", at("l01",12), "battlefield",
     [A(x=480, pose="stand", speech=False, adjust=dict(WORRY, nod=-4), actions=[["pose",0.3,0.8,{"nod":-8,"brow":1.5},"soft"]])],
     cam=[[0,520,FL["battlefield"],1.2,FEET+80,"lin"],[1,500,FL["battlefield"],1.32,FEET+80,"inout"]],
     fx={"glints":[mark(470, FL["battlefield"]-232, size=70)]}, after=[["dust",1.3,7,30],["grass",1.5,3,1545,-300,1400,7,2.0]])
shot("krishna named", at("l01",14), "cosmic",
     [K(x=540, pose="stand", speech=False, actions=[["pose",0.2,0.8,{"smile":0.7,"nod":4},"soft"],["pose",1.2,0.14,{"eye":0.0}],["pose",1.36,0.16,{"eye":1.0}]])],
     cam=[[0,540,FL["cosmic"]-200,2.3,900,"lin"],[1,540,FL["cosmic"]-215,2.7,900,"inout"]], size="medium",
     fx={"glints":[crown("krishna", color=COOL, at=[0.8])]}, after=[["bloom",0.6,1.2,540,1000,460,0.18]])
shot("name is yours", at("l01",17), "split",
     [A(x=SPX, pose="stand", speech=False, adjust=dict(TENSE, lean=6), actions=[["pose",0.3,0.6,{"nod":14,"lean":2,"brow":2.5},"soft"]]),
      TW(SPX-95, adjust=HOLD)],
     cam=[[0,SPX-60,FL["split"]-170,2.2,960,"lin"],[0.3,SPX-50,FL["split"]-180,2.9,960,"whip_in"],[1,SPX-50,FL["split"]-185,3.1,960,"inout"]],
     fx={"blur_q":1,"glints": twin(SPX-95,"split", base=0.5) + [mark(SPX-12, FL["split"]-232, at=[0.4, 1.2])]}, size="medium")
# ============ the viewer's day: alarm off, work put off (modern illustration) ============
PX = 470; PF = FL["palace_night"]
shot("alarm", at("l02",0,0.9), "palace_night",
     [A(x=PX, pose="lie", speech=False, adjust={"eye":0.0}, actions=[["pose",0.8,0.2,{"eye":1.0}],["pose",1.0,0.6,{"arm_near":[110,30],"hn":1},"soft"]])],
     cam=[[0,500,PF-40,2.0,1150,"lin"],[1,505,PF-50,2.2,1150,"inout"]],
     fx={"glints":[{"shape":"phone","world":[520,PF-12],"size":60,"base":0.6,"peak":0.9,"period":0.5,"flash":0.5,"color":SCREEN,"on":[0,1.7]}] + [{"world":[720,PF-160],"size":260,"base":0.3,"peak":0.2,"period":2.2,"color":GOLD}]},
     size="medium")
shot("switched off", at("l02",3), "palace_night",
     [A(x=PX, pose="lie", speech=False, adjust={"arm_near":[110,30],"hn":1}, actions=[["pose",0.4,0.5,{"arm_near":[40,40],"eye":0.0},"soft"]])],
     cam=[[0,440,PF-20,4.0,1100,"lin"],[1,445,PF-20,4.5,1100,"inout"]], size="medium",
     fx={"glints":[{"shape":"phone","world":[520,PF-12],"size":60,"base":0.7,"peak":0.4,"period":99,"color":SCREEN,"on":[0,0.5]},
                   mark(470, PF-40, size=70, base=0.5)]})
shot("work there", at("l02",9), "palace_night",
     [A(x=560, face=-1, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.1,0.4,{"nod":2,"brow":1.5}],["walk",0.5,1.0,{"from":560,"to":440}]])],
     cam=[[0,560,PF,1.6,FEET,"lin"],[1,500,PF,1.7,FEET,"inout"]],
     fx={"glints":[{"world":[740,PF-150],"size":110,"base":0.6,"peak":0.4,"period":1.6,"color":WARM}, mark(570, PF-232, size=70)]})
shot("put off", at("l02",12), "palace_night",
     [A(x=440, face=-1, pose="stand", speech=False, adjust=SAD, actions=[["pose",0.2,0.6,{"nod":16,"brow":-1.5},"soft"],["pose",0.9,0.14,{"eye":0.0}],["pose",1.06,0.16,{"eye":1.0}]])],
     cam=[[0,432,PF-HEAD+4,5.8,820,"lin"],[1,434,PF-HEAD+4,6.4,820,"inout"]], size="medium",
     fx={"glints":[{"world":[560,PF-250],"size":260,"base":0.28,"peak":0.2,"period":2.0,"color":GOLD}]})
# ============ Krishna told Arjuna about the fight inside ============
CH = [660,1.0]; BF = FL["battlefield"]
shot("chariot wide", at("l03",0), "battlefield",
     [A(x=400, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.8,0.7,{"nod":10,"brow":2.0},"soft"]]),
      K(x=690, support="chariot", pose="reins", speech=False, actions=[["pose",1.0,0.6,{"nod":6},"soft"]])],
     cam=[[0,620,BF,1.45,FEET,"lin"],[1,440,BF,1.25,FEET,"inout"]], chariot=CH,
     fx={"glints":[crown("krishna", color=COOL, size=100, phase=0.3), mark(392, BF-232, size=70)]},
     after=[["dust",1.3,7,30],["grass",1.5,3,1545,-300,1400,7,2.0]])
shot("inside", at("l03",7), "battlefield",
     [A(x=420, pose="stand", speech=False, adjust=dict(TENSE, arm_near=[30,40], hn=1), actions=[["pose",0.3,0.5,{"nod":4}],["pose",0.8,0.4,{"eye":1.0,"nod":10}]])],
     cam=[[0,428,BF-HEAD+4,6.0,820,"lin"],[1,426,BF-HEAD+4,6.6,820,"inout"]], size="medium",
     fx={"glints":[{"world":[430,BF-195],"size":110,"base":0.35,"peak":0.9,"period":0.8,"color":RED}]})
# ============ Krishna: lift yourself ============
shot("lift himself", at("l04",0), "battlefield",
     [K(x=560, pose="stand", actions=[["right_hand",0.2,0.6,{},"big"],["pose",1.0,0.5,{"smile":0.6,"nod":4}]])],
     cam=[[0,575,BF-200,2.4,900,"lin"],[1,580,BF-215,2.85,900,"inout"]], size="medium",
     fx={"glints":[crown("krishna", color=COOL, at=[0.6]), {"world":[440,BF-330],"size":120,"base":0.35,"peak":0.5,"period":1.5,"color":GOLD}]})
shot("own self", at("l04",4), "split",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.3,0.8,{"nod":-2,"brow":1.5},"soft"]]),
      TW(440, adjust=CALM, actions=[["pose",0.4,0.8,{"nod":-4},"soft"]])],
     cam=[[0,520,FL["split"],1.3,FEET+40,"lin"],[1,520,FL["split"],1.45,FEET+40,"inout"]],
     fx={"glints": twin(440,"split")})
shot("not fall", at("l04",10), "palace_night",
     [A(x=520, pose="stand", speech=False, adjust=dict(SAD, lean=6), actions=[["pose",0.1,0.5,{"nod":18,"lean":8},"soft"],["pose",0.7,0.6,{"nod":-4,"lean":0,"brow":0.5},"soft"]])],
     cam=[[0,520,PF-120,2.6,1060,"lin"],[1,520,PF-150,3.0,1060,"inout"]],
     fx={"glints":[mark(508, PF-232, gkeys=None, at=[0.7], peak=1.0)]}, size="medium")
# ============ friend ... and enemy ============
shot("friend", at("l05",0), "palace_night",
     [K(x=560, face=-1, pose="stand", actions=[["pose",0.1,0.5,{"smile":0.9,"nod":4}],["pose",0.9,0.14,{"eye":0.0}],["pose",1.04,0.16,{"eye":1.0}]])],
     cam=[[0,552,PF-HEAD+4,5.2,800,"lin"],[1,550,PF-HEAD+4,5.9,800,"inout"]], size="medium",
     fx={"glints":[crown("krishna", color=COOL, size=120, base=0.2, at=[0.3])]})
shot("your friend", at("l05",4), "split",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["open_palms",0.2,0.7,{},"soft"]]),
      TW(470, adjust=CALM, actions=[["open_palms",0.25,0.7,{},"soft"]])],
     cam=[[0,535,FL["split"]-200,2.5,960,"lin"],[1,535,FL["split"]-210,2.9,960,"inout"]], size="medium",
     fx={"glints": twin(470,"split", base=0.55)})
shot("your enemy", at("l05",7), "split",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=TENSE, actions=[["pose",0.2,0.5,{"brow":3.0,"lean":-2}],["pose",0.9,0.5,{"arm_near":[30,40],"hn":5}]]),
      TW(470, adjust=dict(TENSE, lean=5), actions=[["pose",0.3,0.6,{"arm_near":[60,20],"hn":5},"soft"]])],
     cam=[[0,535,FL["split"],2.0,FEET,"lin"],[0.25,535,FL["split"],1.55,FEET,"whip_out"],[1,535,FL["split"],1.45,FEET,"inout"]],
     fx={"blur_q":1,"glints": twin(470,"split", color=RED, base=0.5)})
# ============ who conquered himself is his own friend ============
shot("conquered", at("l06",0), "cosmic",
     [K(x=540, pose="stand", adjust={"arm_near":[60,40],"hn":1}, actions=[["open_palms",0.2,0.8,{},"soft"],["pose",1.2,0.5,{"nod":-4,"smile":0.6}]])],
     cam=[[0,540,FL["cosmic"],1.15,FEET+120,"lin"],[1,540,FL["cosmic"],1.35,FEET+120,"inout"]],
     fx={"glints":[crown("krishna", color=COOL, at=[0.4])]}, after=[["bloom",0.0,1.4,540,1000,520,0.18]])
shot("side by side", at("l06",4), "battlefield",
     [A(x=520, pose="stand", speech=False, adjust=dict(CALM, nod=-3), actions=[["walk",0.0,1.2,{"from":470,"to":560}],["pose",1.2,0.5,{"smile":1.0},"soft"]]),
      TW(420, adjust=CALM, actions=[["walk",0.0,1.2,{"from":370,"to":460}]])],
     cam=[[0,470,BF,1.55,FEET,"lin"],[1,540,BF,1.65,FEET,"inout"]],
     fx={"glints": twin()},
     after=[["dust",1.3,11,40],["grass",1.5,3,1545,-300,1400,9,2.0]])
# ============ who has not: his self acts like an enemy ============
shot("has not", at("l07",0), "palace_night",
     [K(x=500, pose="stand", actions=[["pose",0.2,0.6,{"nod":8,"smile":0.2},"soft"],["pose",1.4,0.5,{"nod":2}]])],
     cam=[[0,505,PF-170,3.3,960,"lin"],[1,505,PF-175,3.7,960,"inout"]], size="medium",
     fx={"glints":[crown("krishna", color=COOL, phase=0.2)]})
shot("like an enemy", at("l07",7), "split",
     [A(x=440, face=-1, pose="stand", speech=False, adjust=dict(TENSE, lean=7), actions=[["walk",0.0,0.4,{"from":470,"to":440}],["pose",0.5,0.5,{"lean":2,"nod":4}],["pose",1.2,0.5,{"lean":8},"soft"]]),
      TW(535, face=-1, adjust=HOLD)],
     cam=[[0,500,FL["split"]-170,2.6,960,"lin"],[1,495,FL["split"]-175,2.9,960,"inout"]], size="medium",
     fx={"glints": twin(535,"split", color=RED) + [mark(452, FL["split"]-232, color=RED)]})
# ============ the same hand can lift you ============
shot("hand holds", at("l08",0), "split",
     [A(x=SPX, pose="stand", speech=False, adjust=dict(WORRY, lean=4), actions=[["pose",0.4,0.6,{"nod":-2,"brow":0.5},"soft"]]),
      TW(SPX-95, adjust=HOLD)],
     cam=[[0,SPX-30,FL["split"]-230,4.4,960,"lin"],[1,SPX-30,FL["split"]-230,4.9,960,"inout"]], size="medium",
     fx={"glints": twin(SPX-95,"split", base=0.5) + [mark(SPX-12, FL["split"]-232, size=110, at=[0.6])]})
shot("lifts him", at("l08",6), "battlefield",
     [A(x=500, pose="lie", speech=False, adjust={"eye":1.0,"brow":1.0}, actions=[["sit_up",0.3,0.9,{},"big"],["pose",1.3,0.5,{"nod":-4,"smile":0.6,"brow":0.0}]]),
      TW(390, adjust={"arm_near":[40,5],"hn":1,"nod":10,"smile":0.6})],
     cam=[[0,450,BF-60,2.1,1150,"lin"],[1,455,BF-80,2.35,1120,"inout"]], size="medium",
     fx={"glints": twin(390,"battlefield", base=0.5) + [mark(460, BF-110, size=100, at=[0.4])]},
     after=[["bloom",0.6,1.2,450,1100,420,0.2]])
# ============ today: one thing ============
shot("one thing", at("l09",0), "palace_night",
     [A(x=380, pose="stand", speech=False, adjust=dict(CALM, nod=-2), actions=[["walk",0.0,1.8,{"from":330,"to":620}],["pose",0.4,0.8,{"smile":1.0},"soft"]])],
     cam=[[0,420,PF,1.3,FEET+30,"lin"],[1,600,PF,1.4,FEET+30,"inout"]],
     fx={"glints":[{"world":[760,PF-150],"size":120,"base":0.5,"peak":0.5,"period":1.6,"color":WARM},
                   {"world":[400,PF-150],"size":300,"base":0.35,"peak":0.2,"period":2.2,"color":GOLD,"vx":150}]})
shot("putting off", at("l09",6), "split",
     [A(x=520, pose="stand", speech=False, adjust=dict(HAPPY, brow=0.8), actions=[["pose",0.2,0.6,{"nod":-6,"smile":1.0},"soft"],["pose",0.9,0.14,{"eye":0.0}],["pose",1.04,0.16,{"eye":1.0}]])],
     cam=[[0,528,FL["split"]-HEAD+4,5.6,820,"lin"],[1,527,FL["split"]-HEAD+4,6.2,820,"inout"]], size="medium",
     fx={"glints":[mark(510, FL["split"]-232, size=120, base=0.7)]})
# ============ verse card + loop ============
shot("card a", at("l10",0), "battlefield",
     [A(x=560, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.4,1.0,{},"soft"]]),
      TW(450, adjust=CALM, actions=[["namaste",0.5,1.0,{},"soft"]])],
     cam=[[0,505,BF,1.35,FEET+60,"lin"],[1,505,BF,1.48,FEET+60,"inout"]], verse_card="l10",
     fx={"glints": twin(450,"battlefield", base=0.45)}, after=[["dust",1.3,7,30]])
shot("card b", at("l10",5), "split",
     [A(x=SPX, pose="stand", speech=False, adjust=dict(WORRY, lean=4), actions=[["pose",1.0,0.6,{"lean":7,"nod":6},"soft"]]),
      TW(SPX-95, adjust=HOLD)],
     cam=[[0,SPX-40,FL["split"],1.95,FEET,"lin"],[1,SPX-40,FL["split"],1.8,FEET,"inout"]], verse_card="l10",
     fx={"glints": twin(SPX-95,"split") + [mark(SPX-12, FL["split"]-232)]})
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,SPX-40,FL["split"],1.8,FEET,"lin"],[0.9,SPX-40,FL["split"],1.75,FEET,"inout"],[1,SPX-40,FL["split"],1.75,FEET,"lin"]],
              "glints": twin(SPX-95,"split") + [mark(SPX-12, FL["split"]-232)]}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
