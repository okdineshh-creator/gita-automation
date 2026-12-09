#!/usr/bin/env python3
"""Short s008 shot plan: hands shaking before the big interview -> Gita 1.29-1.30 + 2.3.
Idea-object: the GLINT ON GANDIVA (gold metal shine at Arjuna's bow hand; the engine draws no bow, so the glint IS the bow).
It trembles with his hand, falls out of it and lies dim on the ground, and flares when he lifts it again on 'stand up'.
Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s008"
HEAD = 262; BF, SP, GA, CO = 1458, 1462, 1470, 1450
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
GOLD = (1.0, 0.88, 0.55); COOL = (0.80, 0.93, 1.0); SWEAT = (0.85, 0.95, 1.0)
GRIP = [60, 30]
def tremble(t0, t1, base=GRIP, amp=4, step=0.08, hn=2):
    a = []; t = t0; s = 1
    while t < t1:
        a.append(["pose", round(t,3), step, {"arm_near":[base[0]+amp*s, base[1]-amp*s], "hn":hn}, "quick"]); t += step; s = -s
    return a
def blink(t): return [["pose",t,0.12,{"eye":0.0}],["pose",t+0.14,0.14,{"eye":1.0}]]
def bowg(**k):     # the glint on Gandiva, at his bow hand
    return dict({"who":"arjuna","joint":"hand","dx":6,"dy":-8,"size":110,"base":0.4,"peak":0.8,"period":1.1,"color":GOLD}, **k)
def ground(x, y, **k): return dict({"world":[x,y],"size":130,"base":0.26,"peak":0.35,"period":3.3,"color":GOLD}, **k)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6,"color":COOL}, **k)
def sweat(**k): return dict({"who":"arjuna","joint":"crown","dx":10,"dy":40,"size":34,"base":0.35,"peak":0.7,"period":1.7,"color":SWEAT}, **k)
AH = lambda dx=6, dy=-8: {"who":"arjuna","joint":"hand","dx":dx,"dy":dy}
def fall(t, x, y, D=3.0, **k):     # the bow glint slipping out of the hand and dropping to the floor
    d = {"size":24,"flutter":0.6,"trail":0.22,"color":GOLD,
         "path":[[0,AH()],[t,AH()],[t+0.55,x,y,{"ease":"in","arc":-14,"flutter":0.2}],[D,x,y,{"flutter":0.1}]],
         "gkeys":[[0,1.0],[t,1.1],[t+0.55,0.8],[t+1.1,0.3]]}
    d.update(k); return d
CH = [660, 1.0]
# ============ HOOK: the hand shakes, the bow slips ============
shot("hand shakes", 0, "battlefield",
     [A(x=440, pose="stand", speech=False, adjust=dict(WORRY, arm_near=GRIP, hn=2), actions=tremble(0.0, 1.4))],
     cam=[[0,515,BF-155,6.4,960,"lin"],[1,513,BF-155,7.0,960,"inout"]], size="medium",
     fx={"glints":[bowg(at=[0.35,0.9])]})
shot("nervous face", at("l01",5), "battlefield",
     [A(x=440, pose="stand", speech=False, adjust=dict(WORRY, arm_near=GRIP, hn=2, brow=2.0), actions=tremble(0.0,1.7,amp=3)+blink(0.9))],
     cam=[[0,452,BF-HEAD+4,5.6,760,"lin"],[1,450,BF-HEAD+4,6.2,760,"inout"]], size="medium",
     fx={"glints":[bowg(size=90)]})
shot("great archer", at("l01",10), "gold_army",
     [A(x=380, pose="stand", speech=False, adjust=dict(CALM, arm_near=GRIP, hn=2, nod=-3), actions=[["walk",0.0,1.6,{"from":300,"to":440}]])],
     cam=[[0,350,GA,2.3,1500,"lin"],[1,470,GA,2.15,1500,"inout"]],
     fx={"glints":[bowg(size=150, base=0.6, at=[1.4])]}, after=[["dust",1.3,11,40],["grass",1.5,3,1545,-300,1400,9,2.0]])
shot("bow slips", at("l01",13), "battlefield",
     [A(x=440, pose="stand", speech=False, adjust=dict(WORRY, arm_near=GRIP, hn=2), actions=[["bow_slip",0.15,0.6,{},"soft"],["pose",0.8,0.5,{"brow":2.5,"nod":6}]])],
     cam=[[0,470,BF-110,2.4,1150,"lin"],[1,475,BF-100,2.7,1150,"out"]], size="medium",
     fx={"spark":fall(0.2, 520, BF-6, 2.0)})
# ============ his own people; he turns to Krishna ============
shot("own family", at("l02",0), "gold_army",
     [A(x=300, pose="stand", speech=False, adjust=dict(WORRY, arm_near=[20,20], hn=1))],
     cam=[[0,470,GA,1.45,1500,"lin"],[1,430,GA,1.55,1500,"inout"]],
     fx={"glints":[bowg(size=120, base=0.3)]}, after=[["dust",1.3,7,30],["grass",1.5,3,1545,-300,1400,7,2.0]])
shot("elders", at("l02",5), "split",
     [{"character":"bhishma","scale":2.0,"x":470,"pose":"stand","face":-1,"speech":False,"actions":[["pose",0.4,0.8,{"nod":6},"soft"]]},
      {"character":"drona","scale":2.0,"x":650,"pose":"stand","face":-1,"speech":False,"actions":[["pose",0.7,0.8,{"nod":4},"soft"]]}],
     cam=[[0,520,SP-150,2.2,1050,"lin"],[1,600,SP-150,2.2,1050,"inout"]], size="medium",
     fx={"glints":[crown("bhishma", color=GOLD, size=100, phase=0.2), crown("drona", color=GOLD, size=90, phase=0.6)]})
shot("to krishna", at("l02",8), "battlefield",
     [A(x=420, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.3,0.6,{"arm_near":[62,112],"hn":1,"brow":2.0},"soft"]]),
      K(x=690, support="chariot", pose="reins", face=-1, speech=False, actions=[["pose",0.8,0.6,{"nod":6},"soft"]])],
     cam=[[0,640,BF,1.45,1425,"lin"],[1,560,BF,1.3,1425,"inout"]], chariot=CH,
     fx={"glints":[bowg(size=110), crown("krishna", size=100, phase=0.3)]})
# ============ Arjuna: limbs, mouth, body ============
shot("arjuna speaks", at("l03",0), "split",
     [A(x=440, pose="stand", adjust=dict(TENSE, eye=1.0, arm_near=GRIP, hn=2), actions=tremble(0.0,1.1,amp=3)+blink(0.6))],
     cam=[[0,452,SP-HEAD+4,6.0,780,"lin"],[1,452,SP-HEAD+4,5.4,780,"inout"]], size="medium",
     fx={"glints":[bowg(size=90)]})
shot("limbs", at("l03",1), "gold_army",
     [A(x=460, pose="stand", adjust=dict(WORRY, arm_near=GRIP, hn=2), actions=[["pose",0.3,1.2,{"arm_near":[12,8],"hn":1,"lean":6,"nod":12},"soft"]])],
     cam=[[0,470,GA-150,2.5,1060,"lin"],[1,470,GA-130,2.5,1120,"inout"]], size="medium",
     fx={"glints":[bowg(size=110, base=0.3)]})
shot("dry mouth", at("l03",6), "gold_army",
     [A(x=460, pose="stand", adjust=dict(TENSE, eye=1.0, arm_near=[12,8], hn=1), actions=[["pose",0.2,0.3,{"nod":16}],["pose",0.55,0.3,{"nod":10}]]+blink(1.0))],
     cam=[[0,474,GA-HEAD+4,6.4,860,"lin"],[1,474,GA-HEAD+4,6.6,860,"inout"]], size="medium",
     fx={"glints":[sweat(at=[0.4])]})
shot("trembling", at("l03",10), "battlefield",
     [A(x=440, pose="stand", adjust=dict(WORRY, arm_near=GRIP, hn=2), actions=tremble(0.0,1.8,amp=6,step=0.07))],
     cam=[[0,505,BF-155,4.0,960,"lin"],[0.22,512,BF-155,6.6,960,"whip_in"],[1,512,BF-155,6.9,960,"inout"]], size="medium",
     fx={"blur_q":1,"glints":[bowg(size=100, period=0.5)]})
# ============ Gandiva slips (verse 1.30) ============
shot("gandiva", at("l04",0), "battlefield",
     [A(x=430, pose="stand", adjust=dict(TENSE, eye=1.0, arm_near=GRIP, hn=2), actions=tremble(0.0,0.6,amp=5)+[["bow_slip",0.7,0.5,{},"soft"]])],
     cam=[[0,440,BF-150,2.2,1060,"lin"],[1,440,BF-160,2.45,1060,"inout"]], size="medium",
     fx={"spark":fall(0.75, 510, BF-6, 1.5)})
shot("fallen bow", at("l04",2), "battlefield",
     [A(x=430, pose="bow_slip", speech=False, adjust={"lean":4})],
     cam=[[0,495,BF-40,7.2,1100,"lin"],[1,500,BF-40,6.6,1100,"inout"]], size="medium",
     fx={"glints":[ground(510, BF-6, at=[0.2], size=160, base=0.4)]})
shot("cannot stand", at("l04",6), "gold_army",
     [A(x=460, pose="stand", adjust=dict(SAD, arm_near=[12,8], hn=1), actions=[["kneel",0.15,0.9,{},"soft"],["pose",1.1,0.4,{"nod":14}]])],
     cam=[[0,490,GA,2.3,1480,"lin"],[1,480,GA,2.5,1480,"inout"]],
     fx={"glints":[ground(560, GA-6)]}, after=[["grass",1.5,3,1545,-300,1400,9,2.0]])
shot("mind spins", at("l04",10), "split",
     [A(x=440, pose="stand", adjust=dict(TENSE, eye=1.0, brow=3.0), actions=[["pose",0.3,0.6,{"eye":0.0,"nod":14},"soft"]])],
     cam=[[0,452,SP-HEAD+4,5.2,820,"lin"],[1,452,SP-HEAD+4,6.0,860,"inout"]], size="medium",
     fx={"glints":[sweat(size=30)]})
# ============ narrator: you felt it too ============
shot("shaking hands", at("l05",0), "split",
     [A(x=440, pose="stand", speech=False, adjust=dict(WORRY, arm_near=GRIP, hn=2), actions=tremble(0.0,2.9,amp=4,step=0.09))],
     cam=[[0,520,SP-155,7.0,960,"lin"],[1,505,SP-160,6.0,960,"out"]], size="medium",
     fx={"glints":[bowg(size=100)]})
shot("greatest archer", at("l05",5), "battlefield",
     [A(x=600, support="chariot", pose="sit", speech=False, adjust=SAD),
      K(x=720, support="chariot", pose="reins", face=-1, speech=False, actions=[["pose",1.4,0.8,{"nod":8},"soft"]])],
     cam=[[0,630,BF,2.0,1480,"lin"],[1,650,BF,2.2,1480,"inout"]], chariot=CH,
     fx={"glints":[ground(560, 1410, size=90, base=0.18), crown("krishna", size=90, phase=0.5)]},
     after=[["dust",1.3,7,30]])
# ============ Krishna: do not yield ============
shot("partha", at("l06",0), "battlefield",
     [K(x=690, support="chariot", face=-1, pose="listen", actions=[["pose",0.1,0.8,{"smile":0.8,"nod":4},"soft"]]+blink(1.1))],
     cam=[[0,682,1408-HEAD+4,5.0,800,"lin"],[1,680,1408-HEAD+4,5.8,800,"out"]], chariot=CH, size="medium",
     fx={"glints":[crown("krishna", size=120, base=0.22, at=[0.4])]})
shot("do not yield", at("l06",3), "split",
     [K(x=600, face=-1, pose="stand", actions=[["right_hand",0.1,0.6,{},"big"],["pose",0.9,0.5,{"smile":0.6,"nod":4}]])],
     cam=[[0,610,SP-150,2.3,1000,"lin"],[1,600,SP-170,2.7,1000,"inout"]], size="medium",
     fx={"glints":[{"who":"krishna","joint":"hand","dx":-10,"dy":-20,"size":100,"base":0.3,"peak":0.8,"period":1.6,"color":COOL,"at":[0.6]}]})
shot("not you", at("l06",8), "gold_army",
     [A(x=460, pose="kneel", speech=False, adjust=dict(SAD, arm_near=[12,8], hn=1), actions=[["pose",0.4,0.9,{"nod":2,"brow":1.0,"smile":0.0},"soft"]]+blink(1.5))],
     cam=[[0,480,GA-90,3.0,1100,"lin"],[1,490,GA-90,3.3,1100,"inout"]], size="medium",
     fx={"glints":[ground(560, GA-6, base=0.2, at=[1.2])]})
shot("shake off", at("l07",0), "cosmic",
     [K(x=540, pose="stand", actions=[["open_palms",0.15,0.8,{},"soft"],["pose",1.2,0.6,{"smile":0.8,"nod":-3}]])],
     cam=[[0,540,CO,1.15,1545,"lin"],[1,540,CO,1.35,1545,"inout"]],
     fx={"glints":[crown("krishna", size=140, base=0.25, at=[0.5])]}, after=[["bloom",0.2,1.6,540,1000,520,0.18]])
shot("stand up", at("l07",8), "gold_army",
     [A(x=460, pose="stand", speech=False, adjust=dict(SAD, lean=10, nod=18, arm_near=[12,8], hn=1),
        actions=[["pose",0.1,0.7,{"lean":0,"nod":-4,"brow":0.3,"smile":0.6},"big"],["pose",0.45,0.5,{"arm_near":GRIP,"hn":2},"soft"]])],
     cam=[[0,470,GA,1.9,1460,"lin"],[1,470,GA,1.7,1440,"inout"]],
     fx={"spark":{"size":14,"flutter":0.4,"trail":0.15,"color":GOLD,"path":[[0,540,GA-6],[0.2,540,GA-6],[0.85,AH(),{"ease":"out","arc":20}],[1.3,AH()]],
                  "gkeys":[[0,0.3],[0.3,0.5],[0.85,1.6],[1.2,1.3]]}},
     after=[["bloom",0.8,0.8,500,1300,380,0.22],["grass",1.5,3,1545,-300,1400,9,2.0]])
shot("parantapa", at("l07",11), "battlefield",
     [A(x=440, pose="stand", speech=False, adjust=dict(HAPPY, arm_near=GRIP, hn=2, nod=-5), actions=[["pose",0.2,0.6,{"arm_near":[96,40],"hn":2},"soft"]])],
     cam=[[0,450,BF-200,3.2,1020,"lin"],[0.25,450,BF-200,2.6,1020,"whip_out"],[1,450,BF-200,2.5,1020,"inout"]], size="medium",
     fx={"blur_q":1,"glints":[bowg(size=170, base=0.7, peak=0.6, at=[0.3])]}, after=[["bloom",0.2,0.9,450,1250,320,0.2]])
# ============ narrator: shaking is fine, walk in ============
shot("breathe", at("l08",0), "split",
     [A(x=440, pose="stand", speech=False, adjust=dict(CALM, arm_near=GRIP, hn=2), actions=tremble(0.0,0.9,amp=2)+[["pose",2.9,0.5,{"eye":0.0,"nod":-4,"smile":0.4},"soft"],["pose",4.1,0.4,{"eye":1.0,"smile":0.9},"soft"]])],
     cam=[[0,456,SP-HEAD+30,4.4,900,"lin"],[1,456,SP-HEAD+30,5.0,900,"inout"]], size="medium",
     fx={"glints":[bowg(size=110, base=0.6)]})
shot("walk in", at("l08",9), "gold_army",
     [A(x=360, pose="stand", speech=False, adjust=dict(HAPPY, arm_near=GRIP, hn=2), actions=[["walk",0.3,1.9,{"from":360,"to":560}]])],
     cam=[[0,390,GA,2.2,1480,"lin"],[1,540,GA,2.0,1480,"inout"]],
     fx={"glints":[bowg(size=140, base=0.6, at=[1.8])]}, after=[["dust",1.3,11,40],["grass",1.5,3,1545,-300,1400,9,2.0]])
# ============ verse card + loop ============
shot("card a", at("l09",0), "cosmic",
     [K(x=540, pose="stand", speech=False, actions=[["namaste",0.4,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,1595,"lin"],[1,540,CO,1.62,1595,"inout"]], verse_card="l09",
     fx={"glints":[crown("krishna", size=130, base=0.22)]}, after=[["bloom",0.0,3.0,540,1100,520,0.2]])
shot("card b", at("l09",5), "gold_army",
     [A(x=460, pose="stand", speech=False, adjust=dict(CALM, arm_near=GRIP, hn=2), actions=tremble(0.0,1.0,amp=3)+[["pose",2.6,0.7,{"smile":1.0,"nod":-3},"soft"]])],
     cam=[[0,490,GA-150,2.6,1100,"lin"],[1,480,GA-150,2.9,1100,"inout"]], verse_card="l09", size="medium",
     fx={"glints":[bowg(size=120, base=0.55)]})
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,515,BF-155,6.0,960,"lin"],[0.9,515,BF-155,6.4,960,"inout"],[1,515,BF-155,6.4,960,"lin"]], "glints":[bowg()]}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
