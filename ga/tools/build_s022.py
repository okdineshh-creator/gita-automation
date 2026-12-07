#!/usr/bin/env python3
"""Short s022 shot plan: checking the likes -> Gita 2.54-2.55 (the mark of the steady mind).
Idea-object: a SMALL HELD FLAME. Arjuna holds it out to two unnamed onlookers (modern illustration, not a Mahabharata
event): it flares when they look and gutters the moment they turn away; his face follows it. When Krishna answers,
the flame moves into his own chest and burns the same whether anyone looks or not. Voice first; cuts on real words.
Helpers copied from build_s018.py (flyer/hold/crown, onlooker walk-offs) and build_s002.py (cameras, close-ups)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s022"
FEET = 1425; HEAD = 262
DW, SP, FC, CO = 1470, 1462, 1450, 1460          # floors: dwaraka split forest_clearing cosmic
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
M1 = lambda **k: {"character":"dhrishtadyumna","scale":2.0,"speech":False, **k}   # unnamed onlooker
M2 = lambda **k: {"character":"sanjaya","scale":2.0,"speech":False, **k}          # unnamed onlooker
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
HOLD = {"arm_near":[80,26],"hn":1}; DOWN = {"arm_near":[20,24],"hn":1}; CHEST = {"arm_near":[46,70],"hn":1}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
GOLD = (1.0, 0.90, 0.62); COOL = (0.80, 0.93, 1.0); WARM = (1.0, 0.72, 0.34)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6}, **k)
def flyer(path, **k):
    d = {"shape":"flame","size":40,"flutter":3,"trail":0.3,"color":WARM,"path":path}; d.update(k); return d
def hold(p, **k): return flyer([[0, p], [30, p]], **dict({"flutter":1.5,"trail":0.08}, **k))
def halo(p, **k): return dict({"size":150,"base":0.35,"peak":0.2,"period":1.9,"color":WARM}, **p, **k)
AH = lambda dx=18, dy=-16: {"who":"arjuna","joint":"hand","dx":dx,"dy":dy}
KH = lambda dx=30, dy=-44: {"who":"krishna","joint":"hand","dx":dx,"dy":dy}
HEART = lambda who="arjuna", dx=0, dy=-6: {"who":who,"joint":"heart","dx":dx,"dy":dy}
FLARE, GUTTER = 1.45, 0.3

# ============ HOOK: holds the flame out; onlooker looks (flare), turns away (gutter) ============
OPEN = lambda: [A(x=250, pose="stand", speech=False, adjust=dict(HAPPY, **HOLD), actions=[["pose",1.05,0.45,dict(WORRY, brow=2.0, nod=12, **HOLD),"soft"]]),
                M1(x=440, face=-1, pose="stand", adjust=CALM, actions=[["walk",0.85,1.4,{"from":440,"to":640}]])]
shot("flare", 0, "dwaraka", OPEN(),
     cam=[[0,340,DW-150,2.1,1000,"lin"],[1,345,DW-150,2.3,1000,"inout"]], size="medium",
     fx={"spark":hold(AH(), size=46, gkeys=[[0,FLARE],[0.9,FLARE],[1.25,GUTTER]])})
shot("ten minutes", at("l01",2), "dwaraka",
     [A(x=420, pose="stand", speech=False, adjust=dict(WORRY, **CHEST), actions=[["pose",0.2,0.5,{"brow":2.2,"nod":4}]]+BLINK(0.9)+[["pose",1.2,0.3,{"nod":12}]])],
     cam=[[0,432,DW-HEAD+4,5.4,800,"lin"],[1,432,DW-HEAD+4,6.0,800,"inout"]], size="medium",
     fx={"spark":hold(AH(0,-24), size=36, gkeys=[[0,0.8],[0.6,1.0],[0.9,0.5]])})
shot("twenty times", at("l01",6), "dwaraka",
     [A(x=380, pose="stand", speech=False, adjust=dict(WORRY, **HOLD), actions=[["pose",0.8,0.4,dict(HAPPY, **HOLD),"soft"],["pose",1.9,0.4,dict(SAD, **HOLD),"soft"]]),
      M2(x=860, face=-1, pose="stand", adjust=CALM, actions=[["walk",0.0,1.6,{"from":860,"to":560}],["walk",1.8,1.2,{"from":560,"to":860}]])],
     cam=[[0,560,DW,1.42,FEET,"lin"],[1,540,DW,1.32,FEET,"out"]],
     fx={"spark":hold(AH(), size=50, gkeys=[[0,0.4],[0.9,FLARE],[1.8,FLARE],[2.1,GUTTER]]),
         "glints":[halo(AH(), size=170, base=0.4)]}, after=[["bloom",0.9,0.9,420,1150,380,0.16]])
# ============ Arjuna asked ============
shot("arjuna asked", at("l01",11), "split",
     [K(x=700, face=-1, pose="stand", speech=False, actions=[["pose",0.3,0.6,{"smile":0.8,"nod":4},"soft"]]),
      A(x=420, pose="stand", speech=False, adjust=dict(WORRY, **HOLD), actions=[["pose",0.6,0.6,{"nod":-4,"brow":1.4},"soft"]])],
     cam=[[0,560,SP-140,2.0,1000,"lin"],[0.3,560,SP-140,2.3,1000,"whip_in"],[1,560,SP-140,2.45,1000,"inout"]],
     fx={"blur_q":1,"spark":hold(AH(), size=36, gkeys=[[0,0.5]]),"glints":[crown("krishna", color=COOL, at=[0.6])]})
shot("steady mind", at("l01",15), "split",
     [K(x=640, face=-1, pose="stand", speech=False, adjust={"arm_near":[72,24],"hn":1,"smile":0.7}, actions=[["pose",0.6,1.0,{"arm_near":[80,30],"nod":3},"soft"]]+BLINK(1.4))],
     cam=[[0,590,SP-HEAD+40,4.0,880,"lin"],[1,588,SP-HEAD+40,4.5,880,"inout"]], size="medium",
     fx={"spark":hold(KH(0,-20), size=34, flutter=0.6, gkeys=[[0,1.1]])}, after=[["bloom",0.4,1.2,560,1000,380,0.18]])
# ============ someone looks: lights up; looks away: goes out ============
shot("someone looks", at("l02",0), "dwaraka",
     [A(x=800, face=-1, pose="stand", speech=False, adjust=dict(WORRY, **HOLD), actions=[["pose",0.7,0.5,dict(HAPPY, **HOLD),"soft"]]),
      M2(x=440, pose="stand", adjust=CALM, actions=[["walk",0.0,1.0,{"from":400,"to":600}]])],
     cam=[[0,700,DW-150,2.0,1000,"lin"],[1,700,DW-150,2.2,1000,"inout"]], size="medium",
     fx={"spark":hold(AH(), size=44, gkeys=[[0,0.4],[0.8,FLARE]])})
shot("lights up", at("l02",3), "dwaraka",
     [A(x=800, face=-1, pose="stand", speech=False, adjust=dict(HAPPY, **HOLD)),
      M2(x=600, pose="stand", adjust=CALM)],
     cam=[[0,730,DW-190,4.2,960,"lin"],[1,730,DW-190,4.7,960,"inout"]], size="medium",
     fx={"spark":hold(AH(), size=40, gkeys=[[0,1.2],[0.6,1.7]])}, after=[["bloom",0.5,1.2,730,1280,300,0.22]])
shot("look away", at("l02",8), "dwaraka",
     [A(x=800, face=-1, pose="stand", speech=False, adjust=dict(HAPPY, **HOLD), actions=[["pose",0.3,0.5,dict(SAD, **HOLD),"soft"]]),
      M2(x=600, pose="stand", adjust=CALM, actions=[["walk",0.05,1.6,{"from":600,"to":300}]])],
     cam=[[0,600,DW,1.45,FEET,"lin"],[1,630,DW,1.38,FEET,"out"]],
     fx={"spark":hold(AH(), size=50, gkeys=[[0,FLARE],[0.3,0.25]]), "glints":[halo(AH(), base=0.2)]})
shot("goes out", at("l02",10), "dwaraka",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=dict(SAD, **DOWN), actions=[["pose",0.2,0.6,{"brow":2.2,"nod":16},"soft"]]+BLINK(0.9))],
     cam=[[0,592,DW-HEAD+4,5.6,800,"lin"],[1,592,DW-HEAD+4,6.2,800,"inout"]], size="medium",
     fx={"spark":hold(AH(-10,-10), size=26, gkeys=[[0,0.3],[1.0,0.14]])})
# ============ Arjuna asks Krishna (2.54) ============
shot("ask wide", at("l03",0), "forest_clearing",
     [A(x=400, pose="stand", adjust=WORRY, actions=[["pose",0.3,0.6,{"arm_near":[62,112],"hn":1,"brow":2.0}]]),
      K(x=680, face=-1, pose="stand", speech=False, actions=[["pose",0.8,0.6,{"nod":6,"smile":0.6},"soft"]])],
     cam=[[0,540,FC,1.45,FEET,"lin"],[1,540,FC,1.6,FEET,"inout"]],
     fx={"spark":hold(HEART("arjuna",20,10), size=34, gkeys=[[0,0.5]]), "glints":[crown("krishna", color=COOL, phase=0.2)]},
     after=[["grass",1.5,3,1545,-300,1400,7,2.0]])
shot("ask medium", at("l03",5), "forest_clearing",
     [A(x=420, pose="stand", adjust=dict(WORRY, arm_near=[50,70], hn=1), actions=[["pose",0.4,0.6,{"arm_near":[70,110],"hn":4,"brow":1.6},"soft"],["pose",2.2,0.5,{"nod":4},"soft"]]+BLINK(1.6))],
     cam=[[0,450,FC-200,3.0,900,"lin"],[1,446,FC-212,3.4,900,"inout"]], size="medium",
     fx={"spark":hold(AH(20,-20), size=32, gkeys=[[0,0.5]])})
shot("krishna listens", at("l03",14), "forest_clearing",
     [K(x=640, face=-1, pose="stand", speech=False, adjust={"smile":0.6}, actions=[["pose",0.4,0.6,{"nod":6,"smile":0.9},"soft"]]+BLINK(1.5)),
      A(x=380, pose="stand", speech=False, adjust=WORRY)],
     cam=[[0,600,FC-170,2.6,980,"lin"],[1,610,FC-175,2.85,980,"inout"]], size="medium",
     fx={"spark":flyer([[0,AH()],[1.6,KH(-30,-44),{"ease":"inout","arc":40}],[3,KH(-30,-44)]], size=32),
         "glints":[crown("krishna", color=COOL, at=[0.5])]})
shot("sit walk", at("l03",18), "forest_clearing",
     [A(x=420, pose="stand", adjust=dict(WORRY, **DOWN), actions=[["pose",0.3,0.5,{"brow":1.8,"nod":-4}],["pose",1.4,0.5,{"nod":4}]]+BLINK(1.1))],
     cam=[[0,428,FC-HEAD+4,5.2,800,"lin"],[1,428,FC-HEAD+4,5.8,800,"inout"]], size="medium",
     fx={"spark":hold(HEART(), size=28, gkeys=[[0,0.5]])})
# ============ narrator: he did not ask how people see him ============
shot("people see", at("l04",0), "split",
     [A(x=520, pose="stand", speech=False, adjust=dict(WORRY, **HOLD), actions=[["pose",0.6,0.5,dict(HAPPY, **HOLD),"soft"]]),
      M1(x=800, face=-1, pose="stand", adjust=CALM), M2(x=250, pose="stand", adjust=CALM)],
     cam=[[0,520,SP,1.3,FEET,"lin"],[1,520,SP,1.42,FEET,"inout"]],
     fx={"spark":hold(AH(), size=50, gkeys=[[0,0.8],[0.6,FLARE]]), "glints":[halo(AH(), size=180)]})
shot("himself", at("l04",11), "split",
     [A(x=480, pose="stand", speech=False, adjust=dict(CALM, **HOLD), actions=[["pose",0.3,0.8,dict(CALM, **CHEST),"soft"],["pose",1.2,0.5,{"nod":-4,"smile":0.9},"soft"]])],
     cam=[[0,470,SP-140,2.5,1000,"lin"],[1,475,SP-160,2.9,1000,"inout"]], size="medium",
     fx={"spark":flyer([[0,AH()],[0.9,HEART(),{"ease":"inout","arc":20}],[3,HEART()]], size=36, flutter=1.4, trail=0.1, gkeys=[[0,0.8],[0.9,1.2]])})
# ============ Krishna 2.55 ============
shot("partha", at("l05",0), "cosmic",
     [K(x=540, pose="stand", actions=[["open_palms",0.2,0.8,{},"soft"],["pose",1.2,0.5,{"nod":-4,"smile":0.7}]])],
     cam=[[0,540,CO,1.5,FEET+60,"lin"],[1,540,CO,1.7,FEET+60,"inout"]],
     fx={"spark":flyer([[0,540,1300],[1.0,540,1220,{"ease":"out"}],[3.0,540,1120,{"ease":"inout"}]], size=34, flutter=2, trail=0.1, gkeys=[[0,0.6],[1.0,1.3]]),
         "glints":[crown("krishna", color=COOL, at=[0.5])]}, after=[["bloom",0.0,1.4,540,1000,520,0.18]])
shot("gives up", at("l05",3), "forest_clearing",
     [K(x=560, pose="stand", actions=[["right_hand",0.15,0.6,{},"big"],["pose",1.0,0.5,{"smile":0.7,"nod":4}]]+BLINK(2.0))],
     cam=[[0,575,FC-200,2.4,900,"lin"],[1,580,FC-215,2.85,900,"inout"]], size="medium",
     fx={"spark":hold(KH(), size=32, gkeys=[[0,0.9],[0.8,1.3]]), "glints":[crown("krishna", color=COOL, at=[0.7])]})
shot("by the self", at("l05",10), "forest_clearing",
     [A(x=460, pose="stand", speech=False, adjust=dict(CALM, **CHEST), actions=[["pose",0.4,1.0,{"nod":-4,"smile":0.9},"soft"]]),
      M1(x=640, face=-1, pose="stand", adjust=CALM, actions=[["walk",0.9,1.6,{"from":640,"to":900}]])],
     cam=[[0,540,FC,1.5,FEET,"lin"],[1,540,FC,1.62,FEET,"inout"]],
     fx={"spark":hold(HEART(), size=46, gkeys=[[0,1.2]]), "glints":[halo(HEART(), base=0.4)]},
     after=[["grass",1.5,3,1545,-300,1400,7,2.0]])
shot("content", at("l05",18), "forest_clearing",
     [A(x=460, pose="stand", speech=False, adjust=dict(CALM, **DOWN), actions=[["pose",0.3,0.8,{"smile":1.0,"nod":-3},"soft"]]+BLINK(1.6))],
     cam=[[0,466,FC-HEAD+30,4.6,820,"lin"],[1,466,FC-HEAD+30,5.2,820,"inout"]], size="medium",
     fx={"spark":hold(HEART(), size=30, flutter=0.8, gkeys=[[0,1.2]])})
shot("called steady", at("l05",21), "split",
     [K(x=700, face=-1, pose="stand", actions=[["pose",0.1,0.4,{"nod":6,"smile":0.9}]]+BLINK(1.0))],
     cam=[[0,692,SP-HEAD+4,5.2,800,"lin"],[1,690,SP-HEAD+4,6.0,800,"inout"]], size="medium",
     fx={"glints":[crown("krishna", color=COOL, size=120, base=0.22, at=[0.3]), {"world":[560,1300],"size":110,"base":0.6,"peak":0.2,"period":1.9,"color":WARM}]})
# ============ narrator: not lit by applause; burns either way ============
shot("no applause", at("l06",0), "dwaraka",
     [A(x=780, face=-1, pose="stand", speech=False, adjust=dict(CALM, **DOWN), actions=[["pose",0.8,0.6,{"nod":-4,"smile":0.9},"soft"]]),
      M1(x=180, pose="stand", adjust=CALM, actions=[["walk",0.0,2.2,{"from":180,"to":470}]]),
      M2(x=980, face=-1, pose="stand", adjust=CALM, actions=[["walk",0.4,2.0,{"from":980,"to":900}]])],
     cam=[[0,600,DW,1.35,FEET,"lin"],[1,620,DW,1.45,FEET,"inout"]],
     fx={"spark":hold(HEART(), size=50, gkeys=[[0,1.2]]), "glints":[halo(HEART(), size=170, base=0.4)]})
shot("burns inside", at("l06",7), "split",
     [A(x=480, pose="stand", speech=False, adjust=dict(CALM, **CHEST), actions=[["pose",0.4,0.8,{"nod":-6,"smile":1.0},"soft"]])],
     cam=[[0,480,SP-190,3.6,940,"lin"],[1,482,SP-196,3.3,940,"out"]], size="medium",
     fx={"spark":hold(HEART(), size=40, flutter=0.8, gkeys=[[0,1.2],[1.2,1.35]])}, after=[["bloom",0.5,1.4,480,1050,380,0.18]])
shot("looks or not", at("l06",11), "forest_clearing",
     [A(x=400, pose="stand", speech=False, adjust=dict(HAPPY, **DOWN)),
      M2(x=620, face=-1, pose="stand", adjust=CALM, actions=[["walk",0.6,1.4,{"from":620,"to":880}]])],
     cam=[[0,500,FC-150,2.1,1000,"lin"],[1,490,FC-150,2.0,1000,"inout"]], size="medium",
     fx={"spark":hold(HEART(), size=44, gkeys=[[0,1.2]])})
# ============ verse card (one dark shot) + loop ============
shot("card", at("l08",0,0.75), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,FEET+170,"lin"],[1,540,CO,1.62,FEET+170,"inout"]], verse_card="l08",
     fx={"spark":flyer([[0,560,1150],[7.5,600,900,{"ease":"inout"}]], size=26, flutter=2, trail=0.2)}, after=[["bloom",0.0,3.2,540,1100,520,0.16]])
S.append({"name":"loop","at": round((TL["duration"]-1.1)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,355,DW-150,2.35,1000,"lin"],[0.9,340,DW-150,2.1,1000,"inout"],[1,340,DW-150,2.1,1000,"lin"]],
              "spark":hold(AH(), size=46, gkeys=[[0,FLARE]])}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
