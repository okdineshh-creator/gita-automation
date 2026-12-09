#!/usr/bin/env python3
"""Short s017 shot plan: an old grudge -> Gita 12.13-12.14 (the first mark of the one dear to Krishna: no ill-will, forgiving).
Idea-object: a RED EMBER shut in Arjuna's fist against his chest; it burns only him, glowing through his fingers.
Frame 1: back to back on the split set, the other man walks off lightly, Arjuna stays with the ember. Near the end
the hand opens and the ember cools to a small white star that drifts up. The other man is an unnamed modern
illustration, not a Mahabharata event. Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s017"
FEET = 1425; HEAD = 262
SP, FC, BF, CO = 1462, 1460, 1458, 1450     # floors: split, forest_clearing, battlefield, cosmic
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
M = lambda **k: {"character":"dhrishtadyumna","scale":2.0,"speech":False, **k}     # the unnamed man who moved on
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
FIST = {"arm_near":[15,130],"hn":5}
def F(base, **k): return dict(base, **FIST, **k)
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
EMB = (1.0, 0.42, 0.14); RED = (1.0, 0.26, 0.10); COOL = (0.80, 0.93, 1.0); WHITE = (1.0, 0.97, 0.92)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6}, **k)
def ember(big=1.0, at_=None, on=None, dx=0, dy=0, **k):
    """the red ember in his fist: a hot core + a red glow bleeding through the fingers (tracked to the hand)."""
    core = dict({"who":"arjuna","joint":"hand","dx":dx,"dy":dy,"size":48*big,"base":1.0,"peak":0.45,"period":0.55,"color":EMB,"gain":1.9}, **k)
    halo = {"who":"arjuna","joint":"hand","dx":dx,"dy":dy,"size":140*big,"base":0.55,"peak":0.25,"period":1.15,"phase":0.3,"color":RED}
    if at_: core["at"] = at_; core["flash"] = 0.5
    if on: core["on"] = on; halo["on"] = on
    return [core, halo]
def star(path, **k):   # the cooled ember: a small white star that drifts up
    return dict({"size":22,"trail":0.5,"color":WHITE,"path":path}, **k)
AH = lambda dx=0, dy=0: {"who":"arjuna","joint":"hand","dx":dx,"dy":dy}
KH = lambda dx=30, dy=-44: {"who":"krishna","joint":"hand","dx":dx,"dy":dy}
X1 = 470   # Arjuna's mark on the split set in the opening

# ============ HOOK: back to back; he walks off lightly, Arjuna stays with the ember ============
OPEN_CAM = [[0,505,SP-150,2.5,1000,"lin"],[1,510,SP-150,2.7,1000,"inout"]]
OPEN_CAST = lambda: [A(x=X1, face=-1, pose="stand", speech=False, adjust=F(TENSE, eye=1.0), actions=[["pose",0.5,0.6,{"nod":12,"brow":2.5},"soft"],["pose",1.0,0.14,{"eye":0.0}],["pose",1.14,0.16,{"eye":1.0}]]),
                     M(x=545, pose="stand", adjust=HAPPY, actions=[["walk",0.1,1.4,{"from":545,"to":690}]])]
shot("back to back", 0, "split", OPEN_CAST(), cam=OPEN_CAM, fx={"glints":ember(1.5)}, size="medium")
shot("he forgot", at("l01",3), "split",
     [M(x=620, pose="stand", adjust=HAPPY, actions=[["walk",0.0,1.3,{"from":620,"to":750}],["pose",0.4,0.5,{"nod":-6,"smile":1.0},"soft"]]),
      A(x=X1, face=-1, pose="stand", speech=False, adjust=F(SAD))],
     cam=[[0,560,SP,1.5,FEET,"lin"],[1,620,SP,1.5,FEET,"inout"]], fx={"glints":ember(2.4)})
shot("still you", at("l01",5), "split",
     [A(x=X1, face=-1, pose="stand", speech=False, adjust=F(TENSE, eye=1.0), actions=[["pose",0.3,0.5,{"brow":3.0,"nod":4}],["pose",0.7,0.14,{"eye":0.0}],["pose",0.84,0.16,{"eye":1.0}]])],
     cam=[[0,X1-8,SP-HEAD+4,5.6,800,"lin"],[1,X1-8,SP-HEAD+4,6.2,800,"inout"]], size="medium", fx={"glints":ember(0.6)})
shot("carrying", at("l01",8), "split",
     [A(x=X1, face=-1, pose="stand", speech=False, adjust=F(SAD), actions=[["pose",0.2,0.6,{"lean":7},"soft"],["pose",0.6,0.7,{"nod":16},"soft"]])],
     cam=[[0,X1+50,SP-150,2.8,1040,"lin"],[1,X1-10,SP-150,3.1,1040,"inout"]], size="medium", fx={"glints":ember(1.1, at_=[0.6])})
# ============ Krishna named the first mark ============
shot("dear to krishna", at("l01",10), "cosmic",
     [K(x=540, pose="stand", speech=False, adjust={"arm_near":[60,40],"hn":1}, actions=[["pose",0.2,0.8,{"smile":0.8,"nod":4},"soft"],["pose",1.2,0.14,{"eye":0.0}],["pose",1.36,0.16,{"eye":1.0}]])],
     cam=[[0,540,CO-200,2.3,900,"lin"],[1,540,CO-215,2.7,900,"inout"]], size="medium",
     fx={"glints":[crown("krishna", color=COOL, at=[0.6])], "spark":star([[0,KH(10,-60)],[2.0,KH(10,-70)]], size=18, trail=0.1)},
     after=[["bloom",0.4,1.2,540,1000,460,0.18]])
CH = [660,1.0]
shot("first mark", at("l01",16), "battlefield",
     [A(x=400, pose="stand", speech=False, adjust=F(WORRY), actions=[["pose",0.6,0.7,{"nod":12,"brow":2.0},"soft"]]),
      K(x=690, support="chariot", pose="reins", speech=False, actions=[["pose",0.8,0.6,{"nod":6},"soft"]])],
     cam=[[0,620,BF,1.45,FEET,"lin"],[1,450,BF,1.3,FEET,"inout"]], chariot=CH,
     fx={"glints":ember(2.4) + [crown("krishna", color=COOL, size=100, phase=0.3)]},
     after=[["dust",1.3,7,30],["grass",1.5,3,1545,-300,1400,7,2.0]])
# ============ it still burns, only in you ============
shot("one thing", at("l02",0), "forest_clearing",
     [A(x=520, pose="stand", speech=False, adjust=F(SAD), actions=[["pose",0.4,0.8,{"nod":16},"soft"]])],
     cam=[[0,520,FC,1.6,FEET,"lin"],[1,520,FC,1.8,FEET,"inout"]], fx={"glints":ember(2.0)})
shot("burns in chest", at("l02",3), "forest_clearing",
     [A(x=520, face=-1, pose="stand", speech=False, adjust=F(WORRY), actions=[["pose",0.8,0.4,{"brow":3.0,"lean":5},"soft"],["pose",1.3,0.14,{"eye":0.0}],["pose",1.5,0.16,{"eye":1.0}]])],
     cam=[[0,505,FC-190,3.0,940,"lin"],[1,500,FC-195,3.4,940,"inout"]], size="medium", fx={"glints":ember(1.1, at_=[0.85,1.5])})
shot("not him", at("l02",8), "split",
     [A(x=650, face=-1, pose="stand", speech=False, adjust=F(SAD), actions=[["pose",0.2,0.6,{"nod":2,"brow":1.5},"soft"]]),
      M(x=470, face=-1, pose="stand", adjust=HAPPY, actions=[["walk",0.0,1.3,{"from":470,"to":360}]])],
     cam=[[0,590,SP-170,2.9,980,"lin"],[0.25,575,SP-170,3.15,980,"whip_in"],[1,570,SP-170,3.25,980,"inout"]],
     fx={"blur_q":1,"glints":ember(1.2)})
shot("only you", at("l02",11), "forest_clearing",
     [A(x=520, pose="stand", speech=False, adjust=F(TENSE, eye=1.0), actions=[["pose",0.3,0.4,{"eye":0.0,"brow":3.0}],["pose",1.2,0.4,{"eye":1.0,"brow":1.5}]])],
     cam=[[0,528,FC-HEAD+4,5.4,800,"lin"],[1,527,FC-HEAD+4,6.0,800,"inout"]], size="medium", fx={"glints":ember(0.6)})
# ============ Krishna: no ill-will, friend to all, kind ============
shot("krishna says", at("l03",0,0.5), "battlefield",
     [K(x=560, pose="stand", actions=[["right_hand",0.2,0.6,{},"big"],["pose",0.9,0.5,{"smile":0.6,"nod":4}]])],
     cam=[[0,575,BF-200,2.4,900,"lin"],[1,580,BF-215,2.85,900,"inout"]], size="medium",
     fx={"glints":[crown("krishna", color=COOL, at=[0.6])], "spark":star([[0,KH(20,-50)],[1.6,KH(20,-56)]], size=16, trail=0.1)})
shot("no ill-will", at("l03",3), "battlefield",
     [A(x=420, pose="stand", speech=False, adjust=F(WORRY), actions=[["pose",0.5,0.7,{"nod":2,"brow":0.6},"soft"]]),
      K(x=660, support="chariot", face=-1, pose="listen")],
     cam=[[0,535,BF-190,2.5,900,"lin"],[1,540,BF-200,2.75,900,"inout"]], chariot=CH, size="medium", fx={"glints":ember(1.0)})
shot("friend to all", at("l03",5), "battlefield",
     [K(x=660, support="chariot", face=-1, pose="listen", actions=[["pose",0.1,0.8,{"smile":1.0,"nod":-4},"soft"],["pose",1.2,0.14,{"eye":0.0}],["pose",1.36,0.16,{"eye":1.0}],["pose",1.6,0.5,{"nod":6}]])],
     cam=[[0,628,1408-HEAD+4,5.0,800,"lin"],[1,630,1408-HEAD+4,5.9,800,"out"]], chariot=CH, size="medium",
     fx={"glints":[crown("krishna", color=COOL, size=120, base=0.2, at=[0.4, 1.8])]})
shot("free of mine", at("l04",0), "cosmic",
     [K(x=540, pose="stand", actions=[["open_palms",0.2,0.8,{},"soft"],["pose",1.2,0.5,{"nod":-4,"smile":0.6}]])],
     cam=[[0,540,CO,1.15,FEET+120,"lin"],[1,540,CO,1.35,FEET+120,"inout"]],
     fx={"glints":[crown("krishna", color=COOL, at=[0.4])], "spark":star([[0,820,1000],[1.6,600,1060,{"arc":40,"flutter":3}],[2.6,600,1050]], size=20)},
     after=[["bloom",0.0,1.4,540,1000,520,0.18]])
shot("joy and sorrow", at("l04",5), "forest_clearing",
     [A(x=500, pose="stand", speech=False, adjust=F(WORRY), actions=[["pose",0.3,0.9,{"nod":-6,"brow":0.3,"lean":0},"soft"],["pose",1.4,0.14,{"eye":0.0}],["pose",1.54,0.16,{"eye":1.0}]])],
     cam=[[0,420,FC,1.5,FEET,"lin"],[1,520,FC,1.6,FEET,"inout"]], fx={"glints":ember(2.0, base=0.8)})
shot("forgiving", at("l04",11), "split",
     [A(x=520, face=-1, pose="stand", speech=False, adjust=F(WORRY, eye=1.0), actions=[["pose",0.3,0.9,{"brow":0.0,"nod":4,"smile":0.2},"soft"],["pose",0.9,0.16,{"eye":0.0}],["pose",1.3,0.2,{"eye":1.0}]])],
     cam=[[0,512,SP-HEAD+4,5.2,820,"lin"],[1,512,SP-HEAD+4,5.8,820,"inout"]], size="medium", fx={"glints":ember(0.6, base=0.8)})
# ============ content, resolute, mind given: dear to Me ============
shot("ever content", at("l05",0), "battlefield",
     [K(x=660, support="chariot", face=-1, pose="listen", actions=[["pose",0.2,0.8,{"smile":0.8,"nod":4},"soft"],["open_palms",1.0,0.8,{},"soft"]])],
     cam=[[0,640,BF-190,3.0,960,"lin"],[1,640,BF-195,3.3,960,"inout"]], chariot=CH, size="medium",
     fx={"glints":[crown("krishna", color=COOL, phase=0.2, at=[1.2])]})
shot("resolute", at("l05",2), "battlefield",
     [A(x=440, pose="stand", speech=False, adjust=F(WORRY, lean=4), actions=[["pose",0.3,1.0,{"lean":0,"nod":-4,"brow":0.2,"smile":0.3},"soft"]])],
     cam=[[0,440,BF,1.9,FEET-60,"lin"],[1,445,BF-40,2.3,FEET-60,"inout"]], fx={"glints":ember(1.4, base=0.8)},
     after=[["dust",1.3,7,30]])
shot("mind given", at("l05",4), "battlefield",
     [A(x=420, pose="stand", speech=False, adjust=F(CALM), actions=[["namaste",0.3,0.9,{},"soft"]]),
      K(x=690, support="chariot", face=-1, pose="listen", speech=False, actions=[["pose",0.6,0.6,{"nod":6,"smile":0.9},"soft"]])],
     cam=[[0,560,BF,1.25,FEET+40,"lin"],[1,540,BF,1.4,FEET+40,"inout"]], chariot=CH,
     fx={"glints":ember(2.2, base=0.75) + [crown("krishna", color=COOL, size=100, at=[1.0])]},
     after=[["dust",1.3,7,30],["grass",1.5,3,1545,-300,1400,7,2.0]])
shot("dear to me", at("l05",11), "forest_clearing",
     [K(x=560, face=-1, pose="stand", actions=[["right_hand",0.1,0.6,{},"big"],["pose",0.8,0.5,{"smile":1.0,"nod":4}]])],
     cam=[[0,560,FC-200,2.6,900,"lin"],[1,565,FC-215,3.0,900,"inout"]], size="medium",
     fx={"glints":[crown("krishna", color=COOL, at=[0.7])], "spark":star([[0,KH(-30,-40)],[0.5,KH(-30,-50)],[2.0,KH(-30,-70)]], size=22, gkeys=[[0,0.7],[0.8,1.3]])},
     after=[["bloom",0.5,1.2,560,1050,420,0.2]])
# ============ notice: the very first mark ============
shot("notice", at("l06",0), "split",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=F(WORRY), actions=[["pose",0.3,0.8,{"nod":18,"brow":1.2},"soft"],["pose",1.8,0.5,{"nod":6},"soft"]])],
     cam=[[0,585,SP-200,2.6,960,"lin"],[1,580,SP-210,3.1,960,"inout"]], size="medium", fx={"glints":ember(1.2, at_=[1.0])})
shot("toward anyone", at("l06",5), "split",
     [A(x=620, face=-1, pose="stand", speech=False, adjust=F(SAD), actions=[["pose",0.3,0.6,{"nod":-2,"brow":1.0},"soft"]])],
     cam=[[0,520,SP,1.9,FEET,"lin"],[0.25,520,SP,1.4,FEET,"whip_out"],[1,520,SP,1.28,FEET,"inout"]],
     fx={"blur_q":1,"glints":ember(2.6) + [{"world":[330,SP-120],"size":120,"base":0.12,"peak":0.2,"period":2.4,"color":WHITE}]})
# ============ forgiving is not 'it was okay' ============
shot("not okay", at("l07",0), "split",
     [A(x=500, pose="stand", speech=False, adjust=F(WORRY, eye=1.0), actions=[["pose",0.3,0.3,{"nod":2}],["pose",0.6,0.3,{"nod":9}],["pose",0.9,0.3,{"nod":2}],["pose",1.9,0.6,{"brow":2.5,"smile":-0.4},"soft"],["pose",2.6,0.14,{"eye":0.0}],["pose",2.74,0.16,{"eye":1.0}]])],
     cam=[[0,508,SP-HEAD+4,5.6,820,"lin"],[1,508,SP-HEAD+4,6.3,820,"inout"]], size="medium", fx={"glints":ember(0.6)})
shot("stop holding", at("l07",6), "forest_clearing",
     [A(x=520, pose="stand", speech=False, adjust=F(TENSE), actions=[["pose",0.4,0.8,{"brow":2.0,"lean":5},"soft"],["pose",1.8,0.8,{"brow":0.5,"nod":4,"lean":0},"soft"]])],
     cam=[[0,530,FC-180,2.9,960,"lin"],[1,535,FC-190,3.3,960,"inout"]], size="medium", fx={"glints":ember(1.0, at_=[0.6, 1.4])})
# ============ he moved on long ago; now your turn ============
shot("moved on", at("l08",0), "split",
     [A(x=380, pose="stand", speech=False, adjust=F(CALM), actions=[["pose",0.6,0.8,{"nod":-4,"smile":0.4},"soft"]]),
      M(x=700, pose="stand", adjust=HAPPY, actions=[["walk",0.0,2.4,{"from":700,"to":900}]])],
     cam=[[0,560,SP,1.15,FEET+40,"lin"],[1,600,SP,1.25,FEET+40,"out"]], fx={"glints":ember(2.6)})
REL = {"arm_near":[40,85],"hn":1}
shot("your turn", at("l08",5), "forest_clearing",
     [A(x=520, pose="stand", speech=False, adjust=F(CALM), actions=[["pose",0.1,0.5,REL,"soft"],["pose",0.6,0.6,{"nod":-10,"smile":1.0},"soft"]])],
     cam=[[0,530,FC-260,3.2,1000,"lin"],[1,530,FC-290,3.4,1000,"inout"]], size="medium",
     fx={"glints":ember(1.0, on=[0,0.45]),
         "spark":star([[0,AH(0,-6)],[0.4,AH(0,-10)],[1.4,AH(-10,-200),{"ease":"out","arc":20,"flutter":2}]], t_in=0.35, size=24, gkeys=[[0.35,1.4],[1.0,1.0]])},
     after=[["bloom",0.35,0.8,560,1180,360,0.22]])
# ============ verse card (one dark shot) + loop ============
shot("card", at("l09",0,0.66), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,FEET+170,"lin"],[1,540,CO,1.62,FEET+170,"inout"]], verse_card="l09",
     fx={"spark":star([[0,560,1150],[7.5,600,900,{"ease":"inout"}]], size=22, flutter=2)}, after=[["bloom",0.0,3.2,540,1100,520,0.16]])
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,505,SP-150,2.7,1000,"lin"],[0.9,505,SP-150,2.5,1000,"inout"],[1,505,SP-150,2.5,1000,"lin"]], "glints":ember(1.5)}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
