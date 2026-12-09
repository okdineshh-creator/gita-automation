#!/usr/bin/env python3
"""Short s003 shot plan: a friend's salary makes your life feel small -> Gita 3.35 (own dharma, flaws and all,
is better than another's done well; another's is full of danger).
Idea-object: the GOLD SHINE (a metal glint). It sits on the honoured warrior's mace at court, Arjuna reaches for it
and fumbles (it slips away and dies on the floor), Krishna holds it while he speaks, and at "your road" it settles on
Arjuna's own bow and stays there. Modern pictures are illustration; the honoured warrior is never named.
Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s003"
FEET = 1425; HEAD = 262
FL = {"dwaraka":1458, "forest_clearing":1460, "gold_army":1470, "battlefield":1462, "cosmic":1450}
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
DU = lambda **k: {"character":"duryodhana","scale":2.0, **k}
BH = lambda **k: {"character":"bhishma","scale":2.0, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
PROUD = {"smile":1.0,"nod":-6,"brow":0.3}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
GOLD = (1.0, 0.86, 0.45); PALE = (1.0, 0.93, 0.72); COOL = (0.80, 0.93, 1.0)
# the gold shine as a glint on metal (twinkle + explicit flashes)
MACE = {"who":"duryodhana","joint":"hand","dx":0,"dy":-6}           # the gold held up in his raised fist (engine draws no mace)
def bowj(face=1): return {"who":"arjuna","joint":"heart","dx":4*face,"dy":0}      # his own shine, at his heart (engine draws no bow)
def shine(tgt, **k):
    d = dict(tgt); d.update({"size":110,"base":0.35,"peak":0.95,"period":1.7,"color":GOLD}); d.update(k); return d
def wshine(x, y, **k): return shine({"world":[x, y]}, **k)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6,"color":GOLD}, **k)
def flyer(path, **k):
    d = {"size":30,"flutter":3,"trail":0.35,"color":GOLD,"path":path}; d.update(k); return d
def held(tgt, dur=4.0, **k): return flyer([[0, tgt], [dur, tgt]], flutter=1.2, trail=0.08, **k)
KH = lambda dx=30, dy=-44: {"who":"krishna","joint":"hand","dx":dx,"dy":dy}
AH = lambda dx=0, dy=-10: {"who":"arjuna","joint":"hand","dx":dx,"dy":dy}
F = FL["dwaraka"]; G = FL["gold_army"]; B = FL["battlefield"]; C = FL["forest_clearing"]
DUX = 620; ARX = 250        # court: honoured warrior centre, Arjuna small at the side

# ============ HOOK: the other man is honoured, Arjuna stands small at the side ============
shot("court", 0, "dwaraka",
     [DU(x=DUX, pose="mace_ready", speech=False, adjust=PROUD, actions=[["pose",0.5,0.8,{"nod":-8},"soft"]]),
      A(x=ARX, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.35,0.9,dict(SAD),"soft"]])],
     cam=[[0,450,F,2.0,FEET,"lin"],[1,435,F,2.12,FEET,"inout"]],
     fx={"glints":[shine(MACE, at=[0.25], size=130)]},
     after=[["bloom",0.0,2.6,DUX,1150,380,0.28]])
shot("small", at("l01",7), "dwaraka",
     [A(x=ARX, pose="stand", speech=False, adjust=dict(SAD), actions=[["pose",0.4,0.7,{"nod":16,"brow":1.5},"soft"]] + BLINK(1.3))],
     cam=[[0,ARX+6,F-HEAD+4,5.4,820,"lin"],[1,ARX+4,F-HEAD+4,6.2,820,"inout"]], size="medium",
     fx={"glints":[wshine(ARX+120, F-HEAD-30, size=220, base=0.12, peak=0.35, period=2.2)]})
shot("krishna called", at("l01",13), "forest_clearing",
     [K(x=560, pose="stand", actions=[["right_hand",0.15,0.6,{},"big"],["pose",0.8,0.4,{"nod":4,"smile":0.4}]])],
     cam=[[0,560,C-160,1.9,1000,"lin"],[0.25,560,C-170,2.3,960,"whip_in"],[1,575,C-180,2.6,940,"inout"]],
     fx={"shutter":1.6,"blur_q":1,"spark":flyer([[0,260,C-500],[0.8,KH(),{"ease":"out","arc":50,"flutter":3}],[2.0,KH(30,-46),{"flutter":1.2}]])},
     size="medium")
shot("dangerous", at("l01",17), "battlefield",
     [DU(x=700, pose="mace_ready", speech=False, adjust={"brow":2.0,"nod":4}),
      A(x=330, pose="stand", speech=False, adjust=WORRY, actions=[["walk",0.0,1.3,{"from":250,"to":360}]])],
     cam=[[0,520,B,1.35,FEET,"lin"],[1,540,B,1.2,FEET,"out"]],
     fx={"wind":{"t_in":0.2,"n":10,"gain":0.14},"glints":[shine(MACE, at=[0.6], size=120, color=PALE)]},
     after=[["dust",1.3,11,46],["grass",1.5,3,1545,-300,1400,9,2.0]])
# ============ his car, his house, all the praise ============
shot("his car", at("l02",0), "dwaraka",
     [DU(x=DUX, pose="mace_ready", speech=False, adjust=PROUD, actions=[["pose",0.3,0.6,{"smile":1.0,"nod":-10},"soft"]])],
     cam=[[0,DUX,F-200,2.6,960,"lin"],[1,DUX-10,F-215,3.0,960,"inout"]], size="medium",
     fx={"glints":[shine(MACE, at=[0.4,1.3], size=140)]}, after=[["bloom",0.0,2.0,DUX,1100,420,0.3]])
shot("praise", at("l02",4), "dwaraka",
     [BH(x=380, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.1,0.8,{"arm_near":[150,60],"hn":1,"smile":0.8},"soft"]]),
      DU(x=DUX, pose="mace_ready", face=-1, speech=False, adjust=PROUD, actions=[["pose",0.4,0.6,{"nod":6},"soft"]])],
     cam=[[0,505,F,1.9,FEET,"lin"],[1,500,F-20,2.1,FEET,"inout"]],
     fx={"glints":[shine(MACE, at=[0.6])]}, after=[["bloom",0.3,1.8,DUX,1150,420,0.24]])
shot("own path", at("l02",10), "gold_army",
     [A(x=400, pose="stand", speech=False, adjust=SAD, actions=[["walk",0.0,1.6,{"from":340,"to":480}]])],
     cam=[[0,420,G,1.65,FEET,"lin"],[1,470,G,1.5,FEET,"inout"]],
     fx={"glints":[shine(bowj(), size=70, base=0.12, peak=0.25, period=2.6)]},
     after=[["dust",1.3,11,40],["grass",1.5,3,1545,-300,1400,9,2.0]])
shot("dull", at("l02",17), "gold_army",
     [A(x=480, pose="stand", speech=False, adjust=dict(SAD, brow=1.8), actions=[["pose",0.5,0.8,{"nod":18},"soft"]] + BLINK(1.4))],
     cam=[[0,486,G-HEAD+4,5.0,840,"lin"],[1,484,G-HEAD+4,5.6,840,"inout"]], size="medium",
     fx={"glints":[shine(bowj(), size=80, base=0.1, peak=0.2, period=3.0)]})
# ============ he reaches for the other man's shine, and fumbles ============
shot("grab", at("l03",0), "dwaraka",
     [A(x=380, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.2,0.7,{"arm_near":[95,10],"hn":1,"lean":4,"brow":1.5},"soft"]]),
      DU(x=DUX, pose="mace_ready", face=-1, speech=False, adjust=PROUD)],
     cam=[[0,500,F-150,2.0,1000,"lin"],[1,470,F-150,2.2,1000,"inout"]], size="medium",
     fx={"glints":[shine(MACE, at=[0.2])]})
shot("reach", at("l03",4), "dwaraka",
     [A(x=380, pose="stand", speech=False, adjust={"arm_near":[95,10],"hn":1,"lean":4,"brow":1.5},
        actions=[["pose",0.3,0.4,{"arm_near":[100,0],"hn":2},"soft"],["pose",0.9,0.4,{"arm_near":[80,30],"hn":0},"ease"]])],
     cam=[[0,470,F-185,4.0,900,"lin"],[1,475,F-185,4.4,900,"inout"]], size="medium",
     fx={"spark":flyer([[0,AH(40,-10)],[0.7,AH(6,-6),{"ease":"out","flutter":2}],[1.1,AH(40,30),{"ease":"in","flutter":6}],[1.6,520,F-40,{"ease":"in","arc":-20,"flutter":8}]],
                       gkeys=[[0,1.0],[0.9,1.0],[1.6,0.25]])})
shot("empty", at("l03",8), "dwaraka",
     [A(x=400, pose="stand", speech=False, adjust=dict(SAD), actions=[["open_palms",0.1,0.6,{},"soft"],["pose",0.9,0.6,{"nod":16},"soft"]])],
     cam=[[0,420,F-130,2.4,1050,"lin"],[1,420,F-110,2.1,1050,"inout"]], size="medium",
     fx={"glints":[wshine(520, F-14, size=60, base=0.18, peak=0.15, period=3.0)]})
shot("empty face", at("l03",11), "dwaraka",
     [A(x=400, pose="stand", speech=False, adjust=dict(TENSE, eye=1.0), actions=[["pose",0.2,0.5,{"brow":3.0,"smile":-1.0}]] + BLINK(0.9))],
     cam=[[0,404,F-HEAD+4,6.0,820,"lin"],[1,404,F-HEAD+4,6.5,820,"out"]], size="medium",
     fx={"glints":[wshine(300, F-HEAD+60, size=240, base=0.10, peak=0.3, period=2.0)]})
# ============ Krishna tells Arjuna ============
shot("told", at("l04",0), "forest_clearing",
     [A(x=380, pose="kneel", speech=False, adjust=WORRY),
      K(x=640, pose="stand", face=-1, speech=False, actions=[["pose",0.3,0.6,{"smile":0.8,"nod":4},"soft"]])],
     cam=[[0,520,C,1.3,FEET,"lin"],[1,540,C,1.45,FEET,"inout"]],
     fx={"spark":flyer([[0,400,C-160],[1.4,KH(-30,-44),{"ease":"inout","arc":60,"flutter":3}],[2.6,KH(-30,-46),{"flutter":1.2}]])})
# ============ Krishna: 3.35 ============
shot("own dharma", at("l05",0), "forest_clearing",
     [K(x=560, pose="stand", actions=[["right_hand",0.1,0.6,{},"big"],["pose",0.8,0.5,{"smile":0.8,"nod":4},"soft"]])],
     cam=[[0,572,C-200,2.5,900,"lin"],[1,578,C-215,2.9,900,"inout"]], size="medium",
     fx={"spark":held(KH(), 3.0, gkeys=[[0,0.9],[0.8,1.3]]), "glints":[crown("krishna", color=COOL, at=[0.7])]},
     after=[["bloom",0.6,1.2,580,1050,420,0.2]])
shot("flaws", at("l05",3), "gold_army",
     [A(x=480, pose="stand", speech=False, adjust=dict(WORRY, nod=10), actions=[["pose",0.5,0.8,{"nod":2,"brow":0.5},"soft"]])],
     cam=[[0,470,G-140,2.0,1000,"lin"],[1,470,G-150,2.25,1000,"inout"]], size="medium",
     fx={"glints":[shine(bowj(), size=90, base=0.25, peak=0.5, at=[0.9])]})
shot("better", at("l05",9), "cosmic",
     [K(x=540, pose="stand", adjust={"arm_near":[60,40],"hn":1}, actions=[["open_palms",0.2,0.8,{},"soft"],["pose",1.2,0.5,{"smile":0.8,"nod":-4},"soft"]])],
     cam=[[0,540,1460,1.15,FEET+120,"lin"],[1,540,1460,1.35,FEET+120,"inout"]],
     fx={"spark":flyer([[0,820,1000],[1.3,620,900,{"arc":40,"flutter":4}]],flutter=4)},
     after=[["bloom",0.0,1.6,540,1000,520,0.18]])
shot("done well", at("l05",11), "dwaraka",
     [DU(x=DUX, pose="mace_ready", speech=False, adjust=PROUD, actions=[["pose",0.2,0.6,{"nod":-10},"soft"]])],
     cam=[[0,DUX+24,F-HEAD+20,4.4,860,"lin"],[1,DUX+24,F-HEAD+20,5.0,860,"inout"]], size="medium",
     fx={"glints":[shine(MACE, at=[0.3], size=150)]}, after=[["bloom",0.0,1.5,DUX,1150,420,0.3]])
# ============ another's dharma is full of danger ============
shot("anothers", at("l06",0), "battlefield",
     [A(x=360, pose="stand", speech=False, adjust=dict(TENSE, eye=1.0), actions=[["pose",0.3,0.6,{"lean":-3,"brow":3.0},"soft"]]),
      DU(x=720, pose="mace_ready", face=-1, speech=False, adjust={"brow":3.0}, actions=[["walk",0.0,1.2,{"from":800,"to":690}]])],
     cam=[[0,540,B,1.3,FEET,"lin"],[0.2,540,B,1.45,FEET,"whip_in"],[1,520,B,1.55,FEET,"inout"]],
     fx={"blur_q":1,"wind":{"t_in":0.1,"n":10,"gain":0.16},"glints":[shine(MACE, color=PALE, at=[0.5])]},
     after=[["dust",1.3,11,46],["grass",1.5,3,1545,-300,1400,9,2.0]])
shot("danger", at("l06",2), "forest_clearing",
     [K(x=560, pose="stand", adjust={"smile":0.2}, actions=[["pose",0.2,0.6,{"nod":6,"brow":0.8},"soft"]] + BLINK(1.2))],
     cam=[[0,566,C-HEAD+4,5.2,800,"lin"],[1,566,C-HEAD+4,6.0,800,"inout"]], size="medium",
     fx={"glints":[crown("krishna", size=120, base=0.25, at=[0.4])]})
# ============ his salary is his road; yours is yours ============
shot("his road", at("l07",0), "dwaraka",
     [DU(x=DUX, pose="mace_ready", speech=False, adjust=PROUD, actions=[["walk",0.0,1.8,{"from":DUX,"to":820}]]),
      A(x=ARX+40, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.6,0.8,{"nod":-2,"smile":0.6},"soft"]])],
     cam=[[0,470,F,1.25,FEET,"lin"],[1,440,F,1.35,FEET,"inout"]],
     fx={"glints":[shine(MACE, size=110)]})
shot("your road", at("l07",6), "gold_army",
     [A(x=460, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.9,0.6,{"smile":1.0,"nod":-4},"soft"]])],
     cam=[[0,470,G-120,2.2,1000,"lin"],[1,470,G-130,2.5,1000,"inout"]], size="medium",
     fx={"spark":flyer([[0,820,G-620],[1.2,bowj(),{"ease":"inout","arc":40,"flutter":3}],[3.0,bowj(),{"flutter":0.8}]],gkeys=[[0,0.8],[1.2,1.4],[2.0,1.1]])},
     after=[["bloom",1.1,1.4,440,1200,360,0.22]])
shot("yours", at("l07",11), "gold_army",
     [A(x=460, pose="stand", speech=False, adjust=dict(CALM, smile=1.0), actions=[["pose",0.2,0.7,{"nod":-6},"soft"]] + BLINK(1.0))],
     cam=[[0,468,G-HEAD+4,5.0,840,"lin"],[1,466,G-HEAD+4,5.7,840,"inout"]], size="medium",
     fx={"glints":[shine(bowj(), size=90, base=0.5, peak=0.6, at=[0.3])]})
# ============ copying = fear; one step = the win ============
shot("copying", at("l08",0), "battlefield",
     [A(x=480, pose="mace_ready", speech=False, adjust=dict(TENSE, eye=1.0), actions=[["pose",0.4,0.5,{"lean":5,"brow":3.0},"soft"]] + BLINK(1.2))],
     cam=[[0,470,B-170,2.6,960,"lin"],[1,475,B-160,2.3,960,"inout"]], size="medium",
     fx={"glints":[wshine(780, B-420, size=160, base=0.08, peak=0.25, period=2.6, color=PALE)]})
shot("one step", at("l08",6), "gold_army",
     [A(x=340, pose="stand", speech=False, adjust=dict(CALM, nod=-2), actions=[["walk",0.0,1.8,{"from":340,"to":540}],["pose",0.3,0.8,{"smile":1.0},"soft"]])],
     cam=[[0,380,G,1.6,FEET,"lin"],[1,530,G,1.7,FEET,"inout"]],
     fx={"glints":[shine(bowj(), size=100, base=0.5, peak=0.6)]},
     after=[["dust",1.3,11,40],["grass",1.5,3,1545,-300,1400,9,2.0]])
shot("real win", at("l08",12), "gold_army",
     [A(x=560, pose="stand", speech=False, adjust=HAPPY, actions=[["pose",0.2,0.6,{"nod":-8,"smile":1.0},"soft"]])],
     cam=[[0,560,G-260,3.0,1100,"lin"],[1,560,G-250,2.7,1150,"out"]], size="medium",
     fx={"glints":[shine(bowj(), size=120, base=0.55, peak=0.8, at=[0.4])]}, after=[["bloom",0.3,1.4,540,1150,420,0.2]])
# ============ verse card + loop ============
shot("card a", at("l09",0), "cosmic",
     [K(x=540, pose="stand", speech=False, actions=[["namaste",0.4,1.0,{},"soft"]])],
     cam=[[0,540,1460,1.5,FEET+170,"lin"],[1,540,1460,1.62,FEET+170,"inout"]], verse_card="l09",
     fx={"spark":flyer([[0,540,1180],[4.0,540,1180]], flutter=3, trail=0.08, size=34)}, after=[["bloom",0.0,3.2,540,1100,520,0.2]])
shot("card b", at("l09",5), "dwaraka",
     [DU(x=DUX, pose="mace_ready", speech=False, adjust=PROUD),
      A(x=ARX, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.8,0.8,{"smile":0.8,"nod":-2},"soft"]])],
     cam=[[0,450,F,1.7,FEET,"lin"],[1,445,F,1.95,FEET,"inout"]], verse_card="l09",
     fx={"glints":[shine(MACE, size=120), shine(bowj(), size=90, base=0.45, peak=0.5, phase=0.5)]})
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,445,F,1.95,FEET,"lin"],[0.9,450,F,2.0,FEET,"inout"],[1,450,F,2.0,FEET,"lin"]], "glints":[shine(MACE, size=130)]}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
