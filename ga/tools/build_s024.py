#!/usr/bin/env python3
"""Short s024 shot plan: tonight's fun, tomorrow's regret -> Gita 18.38 / 18.37 (nectar first, venom later; and the reverse).
Idea-object: a TWO-FACED DROP OF LIGHT: gold (nectar) on the side he sees tonight, sour green (venom) when it flips.
A second, dull green drop flips the other way, to gold. Frame 1: two Arjunas, tonight reaching for the gold drop,
tomorrow bent over holding his head under the same drop gone green. Voice recorded first; every cut hangs on a real word.
Shot setups copied from build_s012.py (two Arjunas) and build_s007.py (bedchamber couch / head in hand)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s024"
FEET = 1425; HEAD = 262
FL = {"gold_army":1460, "bedchamber":1470, "forest_clearing":1450, "cosmic":1460}
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
HEADIN = {"arm_near":[120,150],"hn":4,"nod":18,"lean":5,"brow":1.0}      # head sunk into his hand
REACH = {"arm_near":[140,15],"hn":1}                                     # hand up and out to the drop
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
GOLD = (1.0, 0.84, 0.40); GREEN = (0.30, 1.0, 0.22); DULL = (0.30, 0.95, 0.22); COOL = (0.80, 0.93, 1.0)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6}, **k)
def drop(x, y, col=GOLD, size=110, **k):
    """the drop of light (world coords)"""
    return dict({"world":[x,y],"size":size*DS,"base":0.85,"peak":0.35,"period":1.7,"color":col,"gain":2.4 if col == GOLD else 1.9}, **k)
DS = 1.9
def flip(x, y, t, a=GOLD, b=GREEN, size=110, end=99, **k):
    """the same drop turns over at shot-relative time t"""
    return [drop(x, y, a, size, on=[0, t + 0.15], **k), drop(x, y, b, size, on=[t - 0.1, end], at=[t], **k)]
GA = FL["gold_army"]; BC = FL["bedchamber"]; FC = FL["forest_clearing"]; CO = FL["cosmic"]
TX = 430; MX = 660          # tonight-Arjuna / tomorrow-Arjuna in the opening two-shot
def opening(name, when, cam, **k):
    shot(name, when, "gold_army",
         [A(x=TX, pose="stand", speech=False, adjust=dict(HAPPY, **REACH), actions=[["pose",0.4,0.6,{"arm_near":[150,10]},"soft"],["pose",1.2,0.6,{"arm_near":[140,15]},"soft"]]),
          A(x=MX, pose="stand", speech=False, adjust=dict(HEADIN, lean=9), actions=[["pose",0.6,0.8,{"nod":22,"lean":10},"soft"]])],
         cam=cam, fx={"glints":[drop(TX+70, GA-350, GOLD, 130), drop(MX+40, GA-70, GREEN, 170, base=0.9)]}, size="medium", **k)

# ============ HOOK: nectar tonight, poison by morning ============
opening("two nights", 0, [[0,545,GA-170,2.7,1000,"lin"],[1,545,GA-175,2.95,1000,"inout"]])
shot("nectar", at("l01",7), "gold_army",
     [A(x=480, pose="stand", speech=False, adjust=dict(HAPPY, **REACH), actions=[["pose",0.2,0.6,{"smile":1.0,"nod":-6},"soft"],["pose",1.0,0.14,{"eye":0.0}],["pose",1.14,0.16,{"eye":1.0}]])],
     cam=[[0,520,GA-HEAD+4,5.4,820,"lin"],[1,522,GA-HEAD+4,6.0,820,"inout"]], size="medium",
     fx={"glints":[drop(560, GA-300, GOLD, 90)]})
shot("by morning", at("l01",9), "bedchamber",
     [A(x=520, face=-1, pose="stand", speech=False, adjust=dict(HEADIN), actions=[["pose",0.3,0.8,{"nod":24,"lean":7},"soft"],["pose",1.3,0.14,{"eye":0.0}]])],
     cam=[[0,512,BC-HEAD+4,5.8,840,"lin"],[1,510,BC-HEAD+4,6.4,840,"inout"]], size="medium",
     fx={"glints":[drop(440, BC-300, GREEN, 80, base=0.65)]})
shot("krishna laid", at("l01",12), "forest_clearing",
     [K(x=520, pose="stand", adjust={"arm_near":[70,30],"hn":1}, speech=False, actions=[["open_palms",0.2,0.7,{},"soft"],["pose",0.8,0.5,{"smile":0.8,"nod":4}]])],
     cam=[[0,530,FC-170,2.6,960,"lin"],[0.3,530,FC-180,2.9,960,"whip_in"],[1,532,FC-185,3.1,960,"inout"]], size="medium",
     fx={"blur_q":1,"glints":flip(600, FC-215, 0.9, size=90) + [crown("krishna", color=COOL, at=[0.4])]})
shot("backwards trick", at("l01",15), "forest_clearing",
     [K(x=640, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["open_palms",0.2,0.7,{},"soft"]]),
      A(x=380, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.6,0.6,{"nod":-6,"brow":2.0},"soft"]])],
     cam=[[0,520,FC,1.25,FEET+60,"lin"],[1,510,FC,1.4,FEET+60,"inout"]],
     fx={"glints":flip(510, FC-400, 1.0, a=GREEN, b=GOLD, size=170)}, after=[["bloom",0.8,1.2,510,1000,420,0.18]])
# ============ the viewer's Friday night (modern illustration) ============
shot("friday night", at("l02",0), "gold_army",
     [A(x=380, pose="stand", speech=False, adjust=HAPPY, actions=[["walk",0.0,1.3,{"from":300,"to":520}],["pose",1.2,0.5,dict(REACH),"soft"]])],
     cam=[[0,420,GA,1.5,FEET,"lin"],[1,520,GA,1.62,FEET,"inout"]],
     fx={"glints":[drop(640, GA-330, GOLD, 150)]})
shot("one more", at("l02",2), "gold_army",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=dict(HAPPY, **REACH), actions=[["pose",0.3,0.4,{"arm_near":[155,10]},"soft"],["pose",0.8,0.4,{"arm_near":[140,15]},"soft"]])],
     cam=[[0,560,GA-200,2.6,960,"lin"],[1,555,GA-210,2.9,960,"inout"]], size="medium",
     fx={"glints":[drop(500, GA-320, GOLD, 110)]})
shot("more drops", at("l02",5), "gold_army",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=dict(HAPPY, **REACH), actions=[["pose",0.4,0.6,{"smile":1.0,"nod":-8}]])],
     cam=[[0,520,GA-310,4.2,900,"lin"],[1,515,GA-312,4.6,900,"inout"]], size="medium",
     fx={"glints":[drop(500, GA-320, GOLD, 90), drop(445, GA-360, GOLD, 70, on=[0.5,99], phase=0.3), drop(560, GA-370, GOLD, 70, on=[1.1,99], phase=0.6)]})
shot("saturday", at("l02",8), "bedchamber",
     [A(x=560, support="couch", pose="lie", speech=False, adjust={"eye":0.0,"brow":1.0}, actions=[["pose",0.9,0.2,{"eye":1.0,"brow":2.0}]])],
     cam=[[0,620,BC,1.5,FEET,"lin"],[1,590,BC-20,1.65,FEET-20,"out"]],
     fx={"glints":[drop(620, BC-260, GREEN, 150, base=0.6)]})
shot("heavy head", at("l02",12), "bedchamber",
     [A(x=560, support="couch", y=1383, pose="lie", speech=False, adjust={"eye":1.0,"brow":2.0},
        actions=[["sit_up",0.1,0.7,{},"big"],["pose",0.7,0.6,dict(HEADIN),"soft"]])],
     cam=[[0,620,1360,2.4,1100,"lin"],[1,630,1340,2.6,1100,"inout"]], size="medium",
     fx={"glints":[drop(720, BC-230, GREEN, 110, base=0.6)]})
# ============ Krishna: 18.38 ============
shot("krishna says", at("l03",0), "forest_clearing",
     [K(x=520, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.2,0.5,{"smile":0.9,"nod":4}],["pose",0.7,0.14,{"eye":0.0}],["pose",0.84,0.16,{"eye":1.0}]])],
     cam=[[0,528,FC-HEAD+4,5.4,820,"lin"],[1,527,FC-HEAD+4,6.0,820,"inout"]], size="medium",
     fx={"glints":[crown("krishna", color=COOL, size=110), drop(620, FC-215, GOLD, 70)]})
shot("senses", at("l04",0), "cosmic",
     [K(x=540, pose="stand", adjust={"arm_near":[60,40],"hn":1}, actions=[["open_palms",0.2,0.8,{},"soft"],["pose",1.2,0.5,{"nod":4,"smile":0.6}]])],
     cam=[[0,540,CO,1.6,FEET+60,"lin"],[1,540,CO,1.8,FEET+60,"inout"]],
     fx={"glints":[crown("krishna", color=COOL), drop(540, CO-200, GOLD, 160)]}, after=[["bloom",0.2,1.4,540,1000,520,0.18]])
shot("objects", at("l04",5), "gold_army",
     [A(x=640, face=-1, pose="stand", speech=False, adjust=HAPPY, actions=[["walk",0.0,0.9,{"from":700,"to":620}],["pose",0.9,0.5,dict(REACH),"soft"]])],
     cam=[[0,560,GA,1.7,FEET,"lin"],[1,540,GA,1.85,FEET,"inout"]],
     fx={"glints":[drop(470, GA-340, GOLD, 150)]})
shot("like nectar", at("l04",10), "gold_army",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=dict(HAPPY, **REACH), actions=[["pose",0.3,0.7,{"smile":1.0,"nod":-8,"brow":0.6},"soft"],["pose",1.4,0.14,{"eye":0.0}],["pose",1.54,0.16,{"eye":1.0}]])],
     cam=[[0,588,GA-HEAD+4,6.0,820,"lin"],[1,586,GA-HEAD+4,6.5,820,"inout"]], size="medium",
     fx={"glints":[drop(530, GA-290, GOLD, 80)]})
shot("the flip", at("l04",15), "gold_army",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=dict(HAPPY, arm_near=[100,20], hn=1), actions=[["pose",0.95,0.5,dict(SAD, arm_near=[60,30], hn=4),"soft"],["pose",1.8,0.8,dict(HEADIN),"soft"]])],
     cam=[[0,545,GA-230,3.2,940,"lin"],[0.4,545,GA-240,3.3,940,"lin"],[1,550,GA-220,2.9,940,"inout"]], size="medium",
     fx={"glints":flip(490, GA-150, 1.0, size=170)})
shot("passion", at("l04",21), "cosmic",
     [K(x=560, face=-1, pose="stand", actions=[["pose",0.1,0.5,{"nod":8,"smile":0.2},"soft"],["pose",0.8,0.14,{"eye":0.0}],["pose",0.94,0.16,{"eye":1.0}]])],
     cam=[[0,552,CO-HEAD+4,5.2,800,"lin"],[1,550,CO-HEAD+4,5.8,800,"inout"]], size="medium",
     fx={"glints":[crown("krishna", color=COOL, size=110, base=0.2), drop(450, CO-250, GREEN, 70, base=0.6)]})
# ============ Krishna: 18.37 (the reverse drop) ============
shot("bitter first", at("l05",0), "forest_clearing",
     [A(x=420, pose="stand", speech=False, adjust=dict(TENSE, arm_near=[90,20], hn=1), actions=[["walk",0.0,0.6,{"from":360,"to":420}],["pose",0.7,0.6,{"lean":6,"brow":3.0},"soft"]])],
     cam=[[0,500,FC,1.7,FEET,"lin"],[1,490,FC,1.85,FEET,"inout"]],
     fx={"glints":[drop(560, FC-80, DULL, 180, base=0.9)]}, after=[["grass",1.5,3,1545,-300,1400,7,2.0]])
shot("then nectar", at("l05",9), "forest_clearing",
     [A(x=440, pose="stand", speech=False, adjust=dict(TENSE, arm_near=[110,20], hn=1, eye=1.0), actions=[["pose",0.8,0.6,dict(HAPPY, arm_near=[130,15], hn=1),"soft"]])],
     cam=[[0,490,FC-210,2.7,960,"lin"],[1,495,FC-215,3.0,960,"inout"]], size="medium",
     fx={"glints":flip(560, FC-300, 0.8, a=DULL, b=GOLD, size=120)}, after=[["bloom",0.8,1.2,560,1000,360,0.2]])
shot("self", at("l05",15), "gold_army",
     [K(x=520, pose="stand", adjust=CALM, actions=[["pose",0.2,0.6,{"smile":0.9,"nod":-3},"soft"],["pose",1.6,0.14,{"eye":0.0}],["pose",1.74,0.16,{"eye":1.0}]])],
     cam=[[0,528,GA-HEAD+4,5.6,820,"lin"],[1,527,GA-HEAD+4,6.2,820,"inout"]], size="medium",
     fx={"glints":[crown("krishna", color=COOL, size=120, base=0.2), drop(610, GA-215, GOLD, 70)]})
shot("pure", at("l05",23), "cosmic",
     [K(x=640, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["open_palms",0.1,0.7,{},"soft"]]),
      A(x=420, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.2,0.9,{},"soft"]])],
     cam=[[0,530,CO,1.7,FEET+40,"lin"],[1,530,CO,1.85,FEET+40,"inout"]],
     fx={"glints":[drop(530, CO-420, GOLD, 180), crown("krishna", color=COOL)]})
# ============ the viewer: bitter first, sweet later ============
shot("morning run", at("l06",0), "forest_clearing",
     [A(x=300, pose="stand", speech=False, adjust=dict(TENSE, eye=1.0), actions=[["walk",0.0,1.2,{"from":260,"to":720}]])],
     cam=[[0,380,FC,1.7,FEET,"lin"],[1,660,FC,1.8,FEET,"inout"]],
     fx={"spark":{"path":[[0,330,FC-360],[1.2,780,FC-360,{"ease":"inout"}]],"size":110,"color":GREEN,"trail":0.5},
         "glints":[drop(800, FC-330, GOLD, 110, on=[0.9,99])]}, after=[["dust",1.3,7,30]])
shot("sleep on time", at("l06",3), "bedchamber",
     [A(x=560, support="couch", pose="lie", speech=False, adjust={"eye":1.0,"smile":0.4}, actions=[["pose",0.6,0.6,{"eye":0.0},"soft"]])],
     cam=[[0,600,BC-60,2.3,1150,"lin"],[1,590,BC-60,2.5,1150,"inout"]], size="medium",
     fx={"glints":[drop(660, BC-230, GOLD, 100, base=0.55)]})
shot("sweet later", at("l06",6), "forest_clearing",
     [A(x=500, pose="stand", speech=False, adjust=dict(WORRY), actions=[["pose",0.9,0.6,dict(HAPPY, nod=-6),"soft"],["pose",1.6,0.14,{"eye":0.0}],["pose",1.74,0.16,{"eye":1.0}]])],
     cam=[[0,508,FC-HEAD+4,5.6,820,"lin"],[1,507,FC-HEAD+4,6.2,820,"inout"]], size="medium",
     fx={"glints":flip(580, FC-280, 1.0, a=DULL, b=GOLD, size=80)})
# ============ ask: sweet first, or later? ============
shot("next time", at("l07",0), "gold_army",
     [A(x=430, pose="stand", speech=False, adjust=HAPPY, actions=[["pose",0.2,0.6,dict(REACH),"soft"],["pose",1.0,0.6,{"arm_near":[90,40],"hn":1,"brow":2.0,"smile":0.2},"soft"]])],
     cam=[[0,480,GA-180,2.4,980,"lin"],[1,490,GA-185,2.65,980,"inout"]], size="medium",
     fx={"glints":[drop(560, GA-330, GOLD, 120)]})
shot("first or later", at("l07",5), "forest_clearing",
     [A(x=520, pose="stand", speech=False, adjust={"brow":1.5,"nod":-2}, actions=[["pose",0.2,0.5,{"nod":-4},"soft"],["pose",1.2,0.14,{"eye":0.0}],["pose",1.34,0.16,{"eye":1.0}]])],
     cam=[[0,520,FC-HEAD+20,4.4,860,"lin"],[1,520,FC-HEAD+20,4.8,860,"inout"]], size="medium",
     fx={"glints":[drop(430, FC-300, GOLD, 80), drop(615, FC-300, DULL, 80, base=0.55, at=[1.3])]})
# ============ verse card + loop ============
shot("card a", at("l08",0), "bedchamber",
     [A(x=560, support="couch", pose="lie", speech=False, adjust={"eye":0.0,"smile":0.3})],
     cam=[[0,620,BC,1.5,FEET,"lin"],[1,600,BC,1.62,FEET,"inout"]], verse_card="l08",
     fx={"glints":[drop(640, BC-260, GOLD, 130, base=0.5)]})
shot("card b", at("l08",5), "gold_army",
     [A(x=480, pose="stand", speech=False, adjust=dict(HAPPY, **REACH))],
     cam=[[0,520,GA,1.3,FEET+60,"lin"],[1,520,GA,1.42,FEET+60,"inout"]], verse_card="l08",
     fx={"glints":[drop(590, GA-340, GOLD, 150)]})
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
loop_t = round((tl["duration"]-1.4)*60)/60
opening("loop", loop_t, [[0,545,GA-175,2.95,1000,"lin"],[0.9,545,GA-170,2.75,1000,"inout"],[1,545,GA-170,2.7,1000,"lin"]], loop=True)
S[-1].pop("at"); S[-1] = {"name":"loop", "at":loop_t, "loop":True}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
