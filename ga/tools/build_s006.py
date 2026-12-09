#!/usr/bin/env python3
"""Short s006 shot plan: did the work, someone else got promoted -> Gita 2.47 (right to the action, not the fruit).
Idea-object: the ARROW OF LIGHT (a white-gold spark that flies from his hand) and the glowing TARGET (gold glint,
the fruit) that hops away before the arrow lands and settles on someone else. Engine draws no bow: all archery is fx.
Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s006"
FEET = 1425; HEAD = 262
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
D_ = lambda **k: {"character":"drona","scale":2.0, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
READ = {"nod":14,"arm_near":[40,62],"hn":4,"smile":0.2}
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
GOLD = (1.0, 0.90, 0.62); COOL = (0.80, 0.93, 1.0); WHITE = (1.0, 0.97, 0.90); SCREEN = (0.50, 0.72, 1.0); WARM = (1.0, 0.72, 0.34)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6}, **k)
def phone(who="arjuna", **k):
    d = {"shape":"phone","who":who,"joint":"hand","dx":10,"dy":-14,"size":64,"base":0.75,"peak":0.7,"period":99,"flash":0.45,"color":SCREEN}
    if who is None: [d.pop(x) for x in ("who","joint","dx","dy")]
    d.update(k); return d
def lamp(x, y, g=None, **k):
    d = {"shape":"flame","size":26,"flutter":1.2,"orbit":0,"trail":0.06,"color":WARM,"path":[[0,x,y],[30,x,y]]}
    if g: d["gkeys"] = g
    d.update(k); return d

DU = lambda **k: {"character":"duryodhana","scale":2.0, **k}
FC, BF, DW, CO = 1450, 1458, 1470, 1460      # floors: forest_clearing battlefield dwaraka cosmic
def BL(t): return [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
KH = lambda dx=30, dy=-44: {"who":"krishna","joint":"hand","dx":dx,"dy":dy}
AH = lambda dx=0, dy=-18: {"who":"arjuna","joint":"hand","dx":dx,"dy":dy}
DC = lambda dx=0, dy=-30: {"who":"duryodhana","joint":"crown","dx":dx,"dy":dy}
def flyer(path, **k):
    d = {"shape":"flame","size":28,"flutter":4,"trail":0.4,"color":WHITE,"path":path}; d.update(k); return d
def arrow(path, **k): return flyer(path, **dict({"size":26,"flutter":1.5,"trail":0.55}, **k))
def held(who_fn, g=None, **k):
    d = {"shape":"flame","size":24,"flutter":1.2,"orbit":0,"trail":0.06,"color":WHITE,"path":[[0,who_fn()],[30,who_fn()]]}
    if g: d["gkeys"] = g
    d.update(k); return d
def target(x, y, **k): return dict({"world":[x,y],"size":110,"base":0.35,"peak":0.5,"period":1.4,"color":GOLD}, **k)
ST = lambda x: ["stool", x, FC-58, 74]

# ============ HOOK: the perfect shot, the target slips away ============
shot("release", 0, "forest_clearing",
     [A(x=340, pose="stand", speech=False, adjust=dict(TENSE, eye=1.0), actions=[["right_hand",0.15,0.45,{},"big"],["pose",0.9,0.5,{"brow":2.0,"nod":4},"soft"]])],
     cam=[[0,590,1300,1.7,1060,"lin"],[1,600,1290,1.85,1060,"inout"]],
     fx={"spark":arrow([[0,AH()],[0.45,AH(20,-18)],[1.15,735,1190,{"ease":"in","arc":-30,"flutter":2}],[1.5,810,1070,{"ease":"out","flutter":4}]],gkeys=[[0,1.2],[0.45,1.6],[1.1,1.0],[1.5,0.3]]),
         "glints":[target(740,1185,on=[0,0.95]), target(830,1050,size=80,base=0.25,on=[0.95,9])]}, size="medium")
shot("promotion", at("l01",4), "dwaraka",
     [DU(x=620, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.4,0.6,{"smile":1.0,"nod":-4},"soft"],["open_palms",0.5,0.6,{},"soft"]])],
     cam=[[0,610,DW-220,2.5,900,"lin"],[1,615,DW-230,2.85,900,"inout"]], size="medium",
     fx={"spark":flyer([[0,150,1120],[0.55,DC(),{"ease":"out","arc":50,"flutter":3}],[1.0,DC(),{"flutter":1.0}]],color=GOLD,gkeys=[[0,0.8],[0.55,1.4]]),
         "glints":[crown("duryodhana", color=GOLD, at=[0.6], size=110)]}, after=[["bloom",0.5,0.9,620,1100,380,0.2]])
shot("his face", at("l01",8), "forest_clearing",
     [A(x=360, pose="stand", speech=False, adjust=dict(TENSE, eye=1.0), actions=[["pose",0.1,0.5,SAD,"soft"]] + BL(0.6))],
     cam=[[0,368,FC-HEAD+4,5.4,820,"lin"],[1,368,FC-HEAD+4,6.1,820,"inout"]], size="medium",
     fx={"glints":[crown("arjuna", color=WARM, size=100, base=0.15, peak=0.4)]})
shot("sinks", at("l01",10), "forest_clearing",
     [A(x=400, pose="kneel", speech=False, adjust=dict(SAD, nod=16), actions=[["pose",0.5,1.2,{"nod":20,"lean":5},"soft"]])],
     cam=[[0,520,FC,1.35,FEET,"lin"],[1,500,FC,1.2,FEET,"out"]],
     fx={"glints":[target(820,1020,size=70,base=0.2,peak=0.3)]}, after=[["grass",1.5,3,1545,-300,1400,6,2.0]])
shot("famous line", at("l01",16), "cosmic",
     [K(x=540, pose="stand", speech=False, actions=[["open_palms",0.15,0.7,{},"soft"],["pose",0.8,0.5,{"smile":0.9,"nod":4}]])],
     cam=[[0,540,CO,1.2,FEET+120,"lin"],[1,540,CO,1.42,FEET+120,"inout"]],
     fx={"spark":flyer([[0,KH(0,-60)],[1.2,KH(0,-64)]],flutter=1.5,gkeys=[[0,0.6],[0.7,1.4]]), "glints":[crown("krishna", color=COOL)]},
     after=[["bloom",0.0,1.4,540,1000,520,0.18]])
# ============ nights awake, gave everything, credit to someone else ============
shot("nights", at("l02",0,0.5), "forest_clearing",
     [A(x=430, pose="lie", speech=False, adjust={"eye":1.0,"brow":1.5}, actions=BL(0.9) + BL(2.0))],
     cam=[[0,440,1430,2.4,1150,"lin"],[1,452,1420,2.75,1130,"inout"]], size="medium",
     fx={"spark":{"shape":"flame","size":26,"flutter":1.2,"orbit":0,"trail":0.06,"color":WARM,"path":[[0,560,1440],[30,560,1440]],"gkeys":[[0,1.0],[2.0,0.7]]}})
shot("gave everything", at("l02",2), "battlefield",
     [A(x=380, pose="stand", speech=False, adjust=dict(TENSE, eye=1.0), actions=[["walk",0.0,0.8,{"from":300,"to":380}],["right_hand",0.8,0.45,{},"big"]])],
     cam=[[0,420,BF,1.6,FEET,"lin"],[0.3,440,BF,1.5,FEET,"whip_in"],[1,470,BF,1.55,FEET,"inout"]],
     fx={"blur_q":1,"spark":arrow([[0,AH()],[0.85,AH(20,-18)],[1.5,900,1150,{"ease":"in","arc":-30}]],gkeys=[[0,1.0],[0.85,1.6],[1.5,0.6]])},
     after=[["dust",0.9,9,40]], size="medium")
shot("credit", at("l02",5), "dwaraka",
     [A(x=300, pose="stand", speech=False, adjust=dict(SAD, eye=1.0)),
      DU(x=640, face=-1, pose="stand", speech=False, adjust=HAPPY, actions=[["open_palms",0.3,0.6,{},"soft"]])],
     cam=[[0,470,DW,1.3,FEET,"lin"],[1,490,DW,1.4,FEET,"inout"]],
     fx={"glints":[crown("duryodhana", color=GOLD, size=130, base=0.3, at=[0.4,1.4])]}, after=[["bloom",0.3,1.2,640,1100,420,0.16]])
shot("mind says", at("l02",11), "forest_clearing",
     [A(x=360, pose="stand", speech=False, adjust=dict(SAD, eye=1.0), actions=[["pose",0.3,0.6,{"brow":2.5,"nod":8},"soft"]] + BL(1.0))],
     cam=[[0,372,FC-HEAD+4,6.2,840,"lin"],[1,370,FC-HEAD+4,5.6,840,"inout"]], size="medium",
     fx={"spark":held(lambda: AH(10,-20), [[0,0.5],[1.2,0.3]]), "glints":[crown("arjuna", color=WARM, size=90, base=0.12, peak=0.3)]})
shot("why work", at("l02",14), "battlefield",
     [A(x=420, pose="stand", speech=False, adjust=dict(SAD, arm_near=[60,80], hn=1), actions=[["pose",0.2,0.9,{"arm_near":[24,30],"hn":0,"nod":14},"soft"]])],
     cam=[[0,470,BF-150,3.0,1000,"lin"],[1,460,BF-110,2.7,1000,"inout"]], size="medium",
     fx={"spark":flyer([[0,AH(10,-20)],[0.5,AH(10,-20)],[1.2,470,1452,{"ease":"in","arc":10,"flutter":1}]],flutter=1,trail=0.2,gkeys=[[0,0.7],[1.2,0.25]])})
# ============ Arjuna too put down his bow ============
CH = [660, 1.0]
shot("arjuna sat", at("l03",0), "battlefield",
     [A(x=420, pose="kneel", speech=False, adjust=dict(SAD, nod=18)),
      K(x=690, support="chariot", face=-1, pose="listen", speech=False, actions=[["pose",1.0,0.6,{"nod":6,"smile":0.5},"soft"]])],
     cam=[[0,640,BF,1.45,FEET,"lin"],[1,460,BF,1.28,FEET,"inout"]], chariot=CH,
     fx={"glints":[crown("krishna", color=COOL, size=100, phase=0.3), target(300,1430,size=60,base=0.2,peak=0.15)]},
     after=[["dust",1.3,7,30],["grass",1.5,3,1545,-300,1400,7,2.0]])
shot("krishna said", at("l03",8), "battlefield",
     [K(x=690, support="chariot", face=-1, pose="listen", speech=False, actions=[["pose",0.1,0.8,{"smile":0.9,"nod":-3},"soft"]] + BL(0.9))],
     cam=[[0,682,1408-HEAD+4,5.0,800,"lin"],[1,680,1408-HEAD+4,5.8,800,"out"]], chariot=CH, size="medium",
     fx={"glints":[crown("krishna", color=COOL, size=120, base=0.2, at=[0.5])]})
# ============ Krishna: the action is yours, the fruit is not ============
shot("your right", at("l04",0), "dwaraka",
     [K(x=560, pose="stand", actions=[["right_hand",0.2,0.6,{},"big"],["pose",1.0,0.5,{"smile":0.7,"nod":4}]])],
     cam=[[0,560,DW,1.4,FEET,"lin"],[1,560,DW-30,1.65,FEET,"inout"]],
     fx={"spark":flyer([[0,KH(0,-60)],[0.7,KH(),{"ease":"out"}],[1.5,KH(30,-46),{"flutter":1.0}]],color=WHITE,gkeys=[[0,0.7],[0.7,1.4]]),
         "glints":[crown("krishna", color=COOL, phase=0.2)]}, size="medium")
shot("action alone", at("l04",3), "forest_clearing",
     [A(x=420, pose="stand", speech=False, adjust={"arm_near":[70,30],"hn":1,"brow":0.6}, actions=[["pose",0.3,0.9,{"arm_near":[82,40],"smile":0.6,"nod":6},"soft"]] + BL(1.2))],
     cam=[[0,470,FC-200,2.8,900,"lin"],[1,460,FC-210,3.2,900,"inout"]], size="medium",
     fx={"spark":held(lambda: AH(10,-22), [[0,0.9],[0.8,1.5]], size=28)})
shot("never fruit", at("l04",7), "cosmic",
     [A(x=400, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.2,0.8,{"arm_near":[150,40],"hn":1,"lean":-2},"soft"]])],
     cam=[[0,500,CO,1.25,FEET+60,"lin"],[1,520,CO,1.12,FEET+60,"out"]],
     fx={"spark":flyer([[0,560,1080],[1.8,720,860,{"ease":"inout","flutter":2}]],color=GOLD,size=34,trail=0.3,gkeys=[[0,1.2],[1.8,0.7]])},
     after=[["bloom",0.0,1.6,600,1000,480,0.14]])
shot("dont make", at("l05",0), "dwaraka",
     [K(x=560, pose="stand", adjust=CALM, actions=[["pose",0.3,0.6,{"nod":5},"soft"]] + BL(0.6))],
     cam=[[0,568,DW-HEAD+4,5.4,820,"lin"],[1,566,DW-HEAD+4,6.0,820,"inout"]], size="medium",
     fx={"glints":[crown("krishna", color=COOL, size=120, base=0.2, at=[0.4])]})
shot("reason", at("l05",4), "battlefield",
     [A(x=380, pose="stand", speech=False, adjust={"arm_near":[70,30],"hn":1}, actions=[["pose",0.4,1.0,{"nod":8,"brow":1.2},"soft"],["pose",1.8,0.6,{"nod":-2,"smile":0.4},"soft"]])],
     cam=[[0,330,BF-190,2.6,920,"lin"],[1,420,BF-200,2.6,920,"inout"]], size="medium",
     fx={"spark":held(lambda: AH(10,-22), [[0,1.0],[1.8,1.4]]), "glints":[target(700,1100,size=90,base=0.3)]})
shot("dont quit", at("l05",8), "dwaraka",
     [K(x=560, pose="stand", actions=[["open_palms",0.1,0.6,{},"soft"],["pose",0.2,0.6,{"smile":1.0,"nod":-4},"soft"]] + BL(1.0))],
     cam=[[0,560,DW-200,2.4,900,"lin"],[0.25,560,DW-210,2.7,900,"whip_in"],[1,565,DW-215,2.9,900,"inout"]], size="medium",
     fx={"spark":flyer([[0,KH(0,-50)],[1.4,KH(0,-56)]],flutter=1.5,gkeys=[[0,0.8],[0.6,1.3]]), "glints":[crown("krishna", color=COOL, at=[0.3])]})
shot("sit either", at("l05",12), "forest_clearing",
     [A(x=400, pose="kneel", speech=False, adjust=dict(SAD, nod=14), actions=[["pose",0.2,0.8,{"nod":-4,"brow":1.2,"lean":0,"smile":0.3},"soft"]] + BL(0.9))],
     cam=[[0,430,FC-120,2.2,1100,"lin"],[1,425,FC-130,2.5,1100,"inout"]], size="medium",
     fx={"spark":{"shape":"flame","size":26,"flutter":1.2,"orbit":0,"trail":0.06,"color":WHITE,"path":[[0,500,1400],[30,500,1400]],"gkeys":[[0,0.3],[0.7,1.3]]}})
# ============ meaning: the promotion was never yours to hold; the skill is ============
shot("not in hands", at("l06",1), "dwaraka",
     [DU(x=660, face=-1, pose="stand", speech=False, adjust=HAPPY),
      A(x=360, pose="stand", speech=False, adjust=CALM, actions=[["walk",0.0,1.6,{"from":260,"to":420}],["pose",0.4,0.8,{"nod":-2},"soft"]])],
     cam=[[0,420,DW,1.35,FEET,"lin"],[1,520,DW,1.45,FEET,"inout"]],
     fx={"glints":[crown("duryodhana", color=GOLD, size=110, base=0.25)]})
shot("your effort", at("l06",7), "forest_clearing",
     [A(x=420, pose="stand", speech=False, adjust={"arm_near":[60,30],"hn":1}, actions=[["pose",0.2,0.8,{"arm_near":[110,40],"hn":1,"smile":0.8,"nod":-4},"soft"]])],
     cam=[[0,450,FC-150,2.3,1000,"lin"],[1,440,FC-170,2.7,980,"inout"]], size="medium",
     fx={"spark":held(lambda: AH(10,-22), [[0,0.9],[0.8,1.6],[1.6,1.4]], size=30)}, after=[["bloom",0.6,1.4,520,1080,380,0.18]])
shot("no one takes", at("l06",12), "forest_clearing",
     [A(x=360, pose="stand", speech=False, adjust=dict(CALM, eye=1.0), actions=[["pose",0.3,0.7,{"smile":1.0,"nod":-3},"soft"]] + BL(1.2))],
     cam=[[0,366,FC-HEAD+4,5.2,820,"lin"],[1,368,FC-HEAD+4,5.9,820,"inout"]], size="medium",
     fx={"glints":[crown("arjuna", color=WHITE, size=110, base=0.2, at=[0.5])]})
# ============ tomorrow: give it everything, for the work ============
shot("tomorrow", at("l07",0), "battlefield",
     [A(x=300, pose="stand", speech=False, adjust=dict(CALM, brow=0.5), actions=[["walk",0.0,1.8,{"from":260,"to":560}]])],
     cam=[[0,300,BF,1.4,FEET,"lin"],[1,540,BF,1.3,FEET,"inout"]],
     fx={"spark":held(lambda: AH(10,-22), [[0,1.2]])}, after=[["dust",1.3,11,46],["grass",1.5,3,1545,-300,1400,9,2.0]])
shot("not reward", at("l07",5), "battlefield",
     [A(x=380, pose="stand", speech=False, adjust=dict(TENSE, eye=1.0, brow=0.6), actions=[["right_hand",0.1,0.45,{},"big"],["pose",0.7,0.5,{"smile":0.6,"nod":-3},"soft"]])],
     cam=[[0,400,BF-130,2.1,1000,"lin"],[1,430,BF-140,2.35,1000,"inout"]], size="medium",
     fx={"spark":arrow([[0,AH()],[0.4,AH(20,-18)],[1.1,900,1120,{"ease":"in","arc":-20}]],gkeys=[[0,1.2],[0.4,1.7],[1.1,0.8]])})
shot("own work", at("l07",9), "forest_clearing",
     [A(x=420, pose="stand", speech=False, adjust=CALM, actions=[["open_palms",0.1,0.7,{},"soft"],["pose",0.6,0.6,{"smile":1.0,"nod":-4},"soft"]])],
     cam=[[0,430,FC,1.6,FEET,"lin"],[1,430,FC-40,1.85,FEET,"inout"]],
     fx={"spark":held(lambda: AH(0,-30), [[0,1.0],[0.8,1.4]], size=30)})
# ============ verse card + loop ============
shot("card a", at("l08",0), "cosmic",
     [K(x=540, pose="stand", speech=False, actions=[["namaste",0.4,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,FEET+170,"lin"],[1,540,CO,1.62,FEET+170,"inout"]], verse_card="l08",
     fx={"spark":{"shape":"flame","size":30,"flutter":3,"orbit":0,"trail":0.06,"color":WHITE,"path":[[0,540,1180],[30,540,1180]]}},
     after=[["bloom",0.0,3.2,540,1100,520,0.2]])
shot("card b", at("l08",5), "forest_clearing",
     [A(x=340, pose="stand", speech=False, adjust=dict(CALM, eye=1.0), actions=[["pose",0.3,0.8,{"brow":0.4,"nod":-2},"soft"],["right_hand",1.5,0.45,{},"big"]])],
     cam=[[0,560,1300,1.55,1060,"lin"],[1,585,1295,1.7,1060,"inout"]], verse_card="l08",
     fx={"spark":arrow([[0,AH()],[1.9,AH(20,-18)],[2.6,735,1190,{"ease":"in","arc":-30}]],gkeys=[[0,1.0],[1.9,1.6],[2.6,1.0]]),
         "glints":[target(740,1185)]}, size="medium")
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,580,1300,1.62,1060,"lin"],[0.9,590,1300,1.7,1060,"inout"],[1,590,1300,1.7,1060,"lin"]],
              "spark":{"shape":"flame","size":26,"flutter":1.5,"orbit":0,"trail":0.06,"color":WHITE,"path":[[0,AH()],[30,AH()]]},"glints":[target(740,1185)]}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
