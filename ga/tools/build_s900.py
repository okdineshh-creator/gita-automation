#!/usr/bin/env python3
"""Short s900 (ENGLISH, open-loop preview for Dinesh, 11 Dec 2026): two years preparing, and you still want to quit?
-> Gita 1.47 (Arjuna casts away his bow and sinks down in the chariot) + 2.3 (yield not, shake off this faint-heartedness, stand up).
Script is an OPEN-LOOP CHAIN: every line answers the last one and opens a new question.
Idea-object: the SHINE OF GANDIVA (the engine draws no bow, so the big white-gold glint IS the bow): bright in his hand,
it slips, falls and lies dim on the ground while he sits, flies back to his hand and flares on "Stand up!".
Shot setups copied from build_s008.py (same verse, proven positions)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s900"
HEAD = 262; FEET = 1425
BF, SP, GA, CO, PN = 1458, 1462, 1470, 1450, 1470          # battlefield split gold_army cosmic palace_night
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
def rel(cl, cw, line, word, lead=0.06): return round(W[line][word] - (W[cl][cw] - lead), 2)
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
G = lambda who, **k: {"character":who,"scale":2.0,"speech":False, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
FIRM = {"brow":1.6,"smile":0.0,"nod":2}
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
BOW = (1.0, 0.95, 0.78); COOL = (0.80, 0.93, 1.0); GOLD = (1.0, 0.86, 0.5)
GRIP = [60, 30]
def tremble(t0, t1, base=GRIP, amp=4, step=0.08, hn=2):
    a = []; t = t0; s = 1
    while t < t1:
        a.append(["pose", round(t,3), step, {"arm_near":[base[0]+amp*s, base[1]-amp*s], "hn":hn}, "quick"]); t += step; s = -s
    return a
def blink(t): return [["pose",t,0.12,{"eye":0.0}],["pose",t+0.14,0.14,{"eye":1.0}]]
AH = lambda dx=6, dy=-8: {"who":"arjuna","joint":"hand","dx":dx,"dy":dy}
def bowg(**k):     # the shine of Gandiva at his bow hand: big hot core + halo
    return dict({"who":"arjuna","joint":"hand","dx":6,"dy":-8,"size":160,"base":0.55,"peak":0.7,"period":1.1,"color":BOW,"gain":2.4}, **k)
def bowh(**k): return dict({"who":"arjuna","joint":"hand","dx":6,"dy":-8,"size":420,"base":0.22,"peak":0.1,"period":2.0,"color":BOW}, **k)
def ground(x, y, **k): return dict({"world":[x,y],"size":150,"base":0.3,"peak":0.3,"period":3.3,"color":BOW}, **k)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6,"color":COOL}, **k)
def chest(who, size=90): return {"who":who,"joint":"heart","size":size,"base":0.4,"peak":0.15,"period":2.4,"color":COOL,"gain":1.1}
def fall(t, x, y, D=3.0, **k):
    d = {"size":30,"flutter":0.6,"trail":0.22,"color":BOW,
         "path":[[0,AH()],[t,AH()],[t+0.55,x,y,{"ease":"in","arc":-14,"flutter":0.2}],[D,x,y,{"flutter":0.1}]],
         "gkeys":[[0,1.4],[t,1.5],[t+0.55,0.9],[t+1.1,0.35]]}
    d.update(k); return d
CH = [660, 1.0]

# ============ l01 HOOK (palace_night, blue): the bow shines in his hand, the hand shakes ============
OPEN_CAM = [[0,470,PN-200,3.3,980,"lin"],[1,474,PN-205,3.6,980,"inout"]]
OPEN_CAST = lambda: [A(x=440, pose="stand", speech=False, adjust=dict(WORRY, arm_near=GRIP, hn=2), actions=tremble(0.0, 2.6, amp=3))]
shot("shaking bow", 0, "palace_night", OPEN_CAST(), cam=OPEN_CAM, size="medium",
     fx={"glints":[bowg(at=[0.4]), bowh()]})
shot("want to quit", at("l01",2), "palace_night",
     [A(x=440, pose="stand", speech=False, adjust=dict(TENSE, eye=1.0, arm_near=GRIP, hn=2), actions=tremble(0.0,1.6,amp=3)+blink(0.7))],
     cam=[[0,452,PN-HEAD+30,5.8,860,"lin"],[1,452,PN-HEAD+30,6.3,860,"inout"]], size="closeup",
     fx={"glints":[bowg(size=110, base=0.4)]})
# ============ l02 the greatest archer alive (gold_army walk) -> felt the same (battlefield chariot) ============
shot("greatest archer", at("l02",0), "gold_army",
     [A(x=360, pose="stand", speech=False, adjust=dict(CALM, arm_near=GRIP, hn=2, nod=-3), actions=[["walk",0.0,1.6,{"from":330,"to":460}]])],
     cam=[[0,380,GA,2.3,1480,"lin"],[1,460,GA,2.25,1480,"inout"]],
     fx={"glints":[bowg(size=190, base=0.7, at=[1.2]), bowh(size=500)]}, after=[["dust",1.3,11,40],["grass",1.5,3,1545,-300,1400,9,2.0]])
shot("felt the same", at("l02",4), "battlefield",
     [A(x=440, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.3,0.6,{"brow":2.0,"nod":12},"soft"]]+blink(1.0)),
      K(x=690, support="chariot", pose="reins", face=-1, speech=False, actions=[["pose",0.8,0.6,{"nod":6},"soft"]])],
     cam=[[0,600,BF,2.2,1425,"lin"],[1,570,BF,2.3,1425,"inout"]], chariot=CH,
     fx={"glints":[bowg(size=140), crown("krishna", size=100, phase=0.3)]})
# ============ l03 minutes before the war (armies) -> he dropped his bow ============
shot("before war", at("l03",0), "gold_army",
     [G("duryodhana", x=250, pose="stand", adjust={"nod":-4}), A(x=520, face=-1, pose="stand", speech=False, adjust=dict(WORRY, arm_near=GRIP, hn=2))],
     cam=[[0,390,GA,2.2,FEET+20,"lin"],[1,405,GA-8,2.3,FEET+20,"inout"]],
     fx={"glints":[chest("duryodhana", 60), bowg(size=150)]}, after=[["dust",1.3,7,30]])
shot("dropped bow", at("l03",4), "battlefield",
     [A(x=430, pose="stand", speech=False, adjust=dict(TENSE, eye=1.0, arm_near=GRIP, hn=2), actions=tremble(0.0,0.5,amp=5)+[["bow_slip",0.6,0.5,{},"soft"]])],
     cam=[[0,440,BF-150,2.4,1060,"lin"],[1,440,BF-160,2.7,1060,"inout"]], size="medium",
     fx={"spark":fall(0.65, 510, BF-6, 2.0)})
# ============ l04 not because he was scared of losing ============
shot("not scared", at("l04",0), "battlefield",
     [A(x=430, pose="bow_slip", speech=False, adjust=dict(SAD, eye=1.0), actions=blink(0.8))],
     cam=[[0,442,BF-HEAD+30,5.6,860,"lin"],[1,442,BF-HEAD+30,6.1,860,"inout"]], size="closeup",
     fx={"glints":[ground(510, BF-6, size=120, base=0.25)]})
shot("of losing", at("l04",5), "palace_night",
     [A(x=460, pose="stand", speech=False, adjust=dict(SAD, arm_near=[12,8], hn=1), actions=[["pose",0.1,0.25,{"nod":4}],["pose",0.35,0.25,{"nod":14}],["pose",0.6,0.25,{"nod":4}],["pose",0.85,0.3,{"nod":13}]])],
     cam=[[0,520,PN-160,2.6,1060,"lin"],[1,510,PN-170,2.9,1060,"inout"]], size="medium",
     fx={"glints":[ground(560, PN-6, size=170, base=0.32)]})
# ============ l05 because the enemy was his own family ============
shot("the enemy", at("l05",0), "split",
     [G("bhishma", x=470, pose="stand", face=-1, actions=[["pose",0.4,0.8,{"nod":6},"soft"]]),
      G("drona", x=650, pose="stand", face=-1, actions=[["pose",0.7,0.8,{"nod":4},"soft"]])],
     cam=[[0,520,SP-150,2.2,1050,"lin"],[1,600,SP-150,2.3,1050,"inout"]], size="medium",
     fx={"glints":[crown("bhishma", color=GOLD, size=110, phase=0.2), crown("drona", color=GOLD, size=100, phase=0.6)]})
shot("own family", at("l05",4), "battlefield",
     [A(x=440, pose="bow_slip", speech=False, adjust=dict(SAD, brow=2.5), actions=[["pose",0.3,0.7,{"nod":18},"soft"]]+blink(1.2))],
     cam=[[0,470,BF-110,2.6,1150,"lin"],[1,475,BF-100,2.4,1150,"inout"]], size="medium",
     fx={"glints":[ground(510, BF-6, size=150, base=0.25)]})
# ============ l06 so he sat down, and refused to fight ============
shot("sat down", at("l06",0), "battlefield",
     [A(x=600, support="chariot", pose="sit", speech=False, adjust=SAD),
      K(x=720, support="chariot", pose="reins", face=-1, speech=False, actions=[["pose",1.4,0.8,{"nod":8},"soft"]])],
     cam=[[0,630,BF,2.2,1480,"lin"],[1,650,BF,2.35,1480,"inout"]], chariot=CH,
     fx={"glints":[ground(520, 1410, size=110, base=0.2), crown("krishna", size=90, phase=0.5)]}, after=[["dust",1.3,7,30]])
shot("refused", at("l06",4), "split",
     [A(x=470, pose="kneel", speech=False, adjust=dict(SAD, arm_near=[12,8], hn=1), actions=[["pose",0.2,0.3,{"nod":6}],["pose",0.5,0.3,{"nod":16}],["pose",0.8,0.3,{"nod":6}],["pose",1.1,0.4,{"nod":15}]])],
     cam=[[0,500,SP-120,2.9,1100,"lin"],[1,505,SP-125,3.2,1100,"inout"]], size="medium",
     fx={"glints":[ground(590, SP-6, at=[0.3], size=170, base=0.32)]})
# ============ l07 Krishna didn't comfort him ============
shot("no comfort", at("l07",0), "battlefield",
     [K(x=690, support="chariot", face=-1, pose="listen", speech=False, adjust=FIRM, actions=[["pose",0.4,0.6,{"brow":2.2,"nod":0},"soft"]]+blink(1.0))],
     cam=[[0,682,1408-HEAD+4,5.0,800,"lin"],[1,680,1408-HEAD+4,5.8,800,"out"]], chariot=CH, size="closeup",
     fx={"glints":[crown("krishna", size=130, base=0.22, at=[0.5])]})
# ============ l08 Krishna: don't give in ... it doesn't suit you ============
shot("dont give in", at("l08",0), "split",
     [K(x=600, face=-1, pose="stand", adjust=FIRM, actions=[["right_hand",0.1,0.6,{},"big"],["pose",1.0,0.5,{"nod":4}]])],
     cam=[[0,610,SP-150,2.3,1000,"lin"],[1,600,SP-170,2.7,1000,"inout"]], size="medium",
     fx={"glints":[{"who":"krishna","joint":"hand","dx":-10,"dy":-20,"size":120,"base":0.3,"peak":0.8,"period":1.6,"color":COOL,"at":[0.6]}, crown("krishna", size=100)]})
shot("doesnt suit", at("l08",7), "gold_army",
     [A(x=460, pose="kneel", speech=False, adjust=dict(SAD, arm_near=[12,8], hn=1), actions=[["pose",0.4,0.9,{"nod":2,"brow":1.0,"smile":0.0},"soft"]]+blink(1.2))],
     cam=[[0,480,GA-90,3.0,1100,"lin"],[1,490,GA-90,3.3,1100,"inout"]], size="medium",
     fx={"glints":[ground(560, GA-6, base=0.3, size=160, at=[1.0])]})
# ============ l09 shake off ... STAND UP (big moment) ============
shot("shake off", at("l09",0), "cosmic",
     [K(x=540, pose="stand", adjust=FIRM, actions=[["open_palms",0.15,0.8,{},"soft"]])],
     cam=[[0,540,CO,2.2,1545,"lin"],[1,540,CO,2.4,1545,"inout"]],
     fx={"glints":[crown("krishna", size=140, base=0.25, at=[0.5])]}, after=[["bloom",0.2,1.6,540,1000,520,0.18]])
shot("stand up", at("l09",5,0.9), "gold_army",
     [A(x=460, pose="stand", speech=False, adjust=dict(SAD, lean=10, nod=18, arm_near=[12,8], hn=1),
        actions=[["pose",0.9,0.7,{"lean":0,"nod":-4,"brow":0.3,"smile":0.6},"big"],["pose",1.25,0.5,{"arm_near":GRIP,"hn":2},"soft"]])],
     cam=[[0,470,GA,2.3,1460,"lin"],[1,470,GA,2.2,1440,"inout"]],
     fx={"spark":{"size":34,"flutter":0.4,"trail":0.15,"color":BOW,"path":[[0,540,GA-6],[1.0,540,GA-6],[1.65,AH(),{"ease":"out","arc":20}],[2.2,AH()]],
                  "gkeys":[[0,0.4],[1.0,0.6],[1.65,2.6],[2.1,1.6]]}},
     after=[["bloom",1.6,0.9,500,1300,420,0.26],["grass",1.5,3,1545,-300,1400,9,2.0]])
# ============ l10 verse card (plain dark, >= 7.5 s) then "Now, pick up your bow" ============
shot("card", at("l10",0,0.3), "cosmic",
     [K(x=540, pose="stand", speech=False, actions=[["namaste",0.4,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,1595,"lin"],[1,540,CO,1.62,1595,"inout"]], verse_card="l10",
     fx={"glints":[crown("krishna", size=130, base=0.22)]}, after=[["bloom",0.0,3.0,540,1100,520,0.2]])
shot("pick it up", at("l10",5), "gold_army",
     [A(x=460, pose="stand", speech=False, adjust=dict(HAPPY, arm_near=GRIP, hn=2), actions=[["pose",0.3,0.6,{"arm_near":[96,40],"hn":2},"soft"]])],
     cam=[[0,490,GA-150,2.6,1100,"lin"],[1,480,GA-150,2.9,1100,"inout"]], verse_card="l10", size="medium",
     fx={"glints":[bowg(size=180, base=0.75), bowh(size=520)]})
S.append({"name":"loop","at": round((TL["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,474,PN-205,3.6,980,"lin"],[0.9,470,PN-200,3.3,980,"inout"],[1,470,PN-200,3.3,980,"lin"]], "glints":[bowg(), bowh()]}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
