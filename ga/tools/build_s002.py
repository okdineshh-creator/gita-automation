#!/usr/bin/env python3
"""Short s002 shot plan: phone distraction while studying -> Gita 6.37-6.43 (no try is ever wasted).
Idea-object: the LAMP FLAME of focus (warm). It dims when the phone (cool glowing screen) pulls him away,
flies to Krishna's palm and flares when Krishna says nothing is lost, relights when he rises again, and burns
steady when he comes back to study. Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s002"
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
PH = [508, 1262]; YH = (548, 1276)     # phone held in front of his face (seated, arm [50,82])
def GPH(**k): return dict({"shape":"phone","world":[640,1436],"size":60,"base":0.4,"peak":0.6,"period":99,"color":SCREEN}, **k)
STOOLX = 430; ST = ["stool", STOOLX, 1392, 74]; LX, LY = 560, 1418     # the lamp on the ashram floor in front of him

# ============ HOOK: studying, the phone pulls him away ============
shot("study", 0, "forest_ashram",
     [A(x=STOOLX, support="stool", pose="sit", speech=False, adjust=READ,
        actions=[["pose",0.95,0.35,{"nod":2,"brow":0.6},"soft"],["pose",1.3,0.4,{"arm_near":[50,82],"hn":2},"ease"]])],
     cam=[[0,470,1330,2.05,1050,"lin"],[1,480,1330,2.45,1050,"inout"]],
     fx={"spark":lamp(LX, LY, [[0,1.0],[1.0,1.0],[1.6,0.7]]),
         "glints":[{"shape":"phone","world":[640,1436],"size":60,"base":0.35,"peak":0.9,"period":99,"at":[0.9],"flash":0.5,"color":SCREEN,"on":[0,1.45]},
                   phone(who=None, world=PH, on=[1.55,9])]},
     before=[ST], size="medium")
shot("phone in hand", at("l01",3), "forest_ashram",
     [A(x=STOOLX, support="stool", pose="sit", speech=False, adjust={"arm_near":[50,82],"hn":2,"nod":4,"brow":0.6},
        actions=[["pose",0.2,0.6,{"nod":8,"smile":0.5},"soft"],["pose",1.4,0.2,{"eye":0.0}],["pose",1.6,0.2,{"eye":1.0}]])],
     cam=[[0,520,1300,3.0,980,"lin"],[1,505,1290,3.4,980,"inout"]],
     fx={"spark":lamp(LX, LY, [[0,0.7],[2.0,0.3]]), "glints":[phone(who=None, world=PH, at=[0.5,1.5])]}, before=[ST], size="medium")
def flyer(path, **k):
    d = {"shape":"flame","size":28,"flutter":4,"trail":0.4,"color":WARM,"path":path}; d.update(k); return d
KH = lambda dx=30, dy=-44: {"who":"krishna","joint":"hand","dx":dx,"dy":dy}
AH = lambda dx=0, dy=-18: {"who":"arjuna","joint":"hand","dx":dx,"dy":dy}
shot("krishna says", at("l01",10), "seaside_army",
     [K(x=560, pose="stand", actions=[["right_hand",0.2,0.6,{},"big"],["pose",0.95,0.4,{"smile":0.8,"nod":4}]])],
     cam=[[0,560,1300,1.8,980,"lin"],[0.25,560,1290,2.1,930,"whip_in"],[1,580,1260,2.55,900,"inout"]],
     fx={"shutter":1.6,"blur_q":1,"spark":flyer([[0,250,1480],[0.8,KH(),{"ease":"out","arc":60,"flutter":3}],[2.0,KH(30,-46),{"flutter":1.2}]]),
         "glints":[crown("krishna", color=COOL, at=[0.7])]}, size="medium")
shot("not wasted", at("l01",13), "seaside_army",
     [K(x=560, pose="stand", adjust={"arm_near":[72,24],"hn":1,"smile":0.7}, actions=[["pose",0.6,1.2,{"arm_near":[80,30],"nod":3},"soft"]])],
     cam=[[0,668,1225,5.0,900,"lin"],[1,672,1210,5.8,900,"inout"]],
     fx={"spark":flyer([[0,KH(6,-18)],[3.0,KH(8,-40),{"ease":"soft"}]],flutter=1.2,trail=0.1,gkeys=[[0,0.8],[1.6,1.35],[3.2,1.2]])},
     size="medium", after=[["bloom",1.2,2.0,540,900,420,0.22]])
# ============ the feeling: I can't do this ============
shot("sigh", at("l02",0,0.9), "forest_ashram",
     [A(x=STOOLX, support="stool", pose="sit", speech=False, adjust={"arm_near":[50,82],"hn":2,"nod":6},
        actions=[["pose",0.3,1.2,dict(SAD, arm_near=[40,40], hn=1),"soft"]])],
     cam=[[0,470,1320,2.7,1000,"lin"],[1,480,1360,1.6,FEET-60,"inout"]],
     fx={"spark":lamp(LX, LY, [[0,0.35],[2.0,0.22]]), "glints":[GPH(base=0.4)]}, before=[ST])
shot("i cant", at("l02",4), "forest_ashram",
     [A(x=STOOLX, support="stool", pose="sit", speech=False, adjust=dict(SAD, arm_near=[40,40], hn=1),
        actions=[["pose",0.2,0.5,{"brow":2.0}],["pose",0.9,0.14,{"eye":0.0}],["pose",1.06,0.16,{"eye":1.0}]])],
     cam=[[0,455,1245,5.6,840,"lin"],[1,455,1245,6.2,840,"inout"]],
     fx={"glints":[GPH(base=0.35)]}, before=[ST], size="medium")
shot("losing", at("l02",7), "forest_ashram",
     [A(x=STOOLX, support="stool", pose="sit", speech=False, adjust=dict(SAD, arm_near=[40,40], hn=1, brow=2.0),
        actions=[["pose",0.3,0.9,{"arm_near":[120,150],"hn":4,"nod":18,"lean":5},"soft"]])],
     cam=[[0,480,1330,3.3,1000,"lin"],[1,470,1345,3.0,1040,"inout"]],
     fx={"spark":lamp(LX, LY, [[0,0.22],[1.5,0.12]]), "glints":[GPH(base=0.3)]}, before=[ST], size="medium")
# ============ Arjuna asks ============
CH = [660,1.0]
shot("chariot wide", at("l03",0), "battlefield",
     [A(x=400, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.8,0.7,{"nod":10,"brow":2.0},"soft"]]),
      K(x=690, support="chariot", pose="reins", speech=False, actions=[["pose",1.0,0.6,{"nod":6},"soft"]])],
     cam=[[0,620,1458,1.45,FEET,"lin"],[1,440,1458,1.25,FEET,"inout"]], chariot=CH,
     fx={"spark":lamp(0,0,None, path=[[0,{"who":"arjuna","joint":"crown","dy":-34}],[3.0,{"who":"arjuna","joint":"crown","dy":-34}]], flutter=7, gkeys=[[0,0.35]]),
         "glints":[crown("krishna", color=COOL, size=100, phase=0.3)]},
     after=[["dust",1.3,7,30],["grass",1.5,3,1545,-300,1400,7,2.0]])
shot("arjuna asks", at("l04",0), "battlefield",
     [A(x=420, pose="stand", adjust=WORRY,
        actions=[["pose",0.4,0.6,{"arm_near":[62,112],"hn":1,"brow":2.0}],["pose",1.5,0.5,{"arm_near":[50,70],"nod":4}]]),
      K(x=660, support="chariot", face=-1, pose="listen", speech=False)],
     cam=[[0,450,1458-200,3.2,900,"lin"],[1,445,1458-215,3.7,900,"inout"]], chariot=CH, size="medium",
     fx={"spark":lamp(0,0,None, path=[[0,AH(20,-20)],[3.0,AH(20,-24)]], flutter=5, gkeys=[[0,0.4]])})
shot("halfway", at("l04",5), "gold_army",
     [A(x=360, pose="stand", speech=False, adjust=WORRY, actions=[["walk",0.0,1.4,{"from":260,"to":420}],["pose",1.5,0.6,{"nod":12,"brow":2.0,"arm_near":[24,30]},"soft"]])],
     cam=[[0,360,1460,1.5,FEET,"lin"],[1,470,1460,1.3,FEET,"inout"]],
     fx={"wind":{"t_in":0.8,"n":10,"gain":0.16},"spark":flyer([[0,{"who":"arjuna","joint":"crown","dx":40,"dy":-30}],[1.2,{"who":"arjuna","joint":"crown","dx":40,"dy":-30}],[2.6,860,1050,{"ease":"in","arc":40,"flutter":10}]],gkeys=[[0,0.6],[2.6,0.25]])},
     after=[["dust",1.3,11,46],["grass",1.5,3,1545,-300,1400,9,2.0]])
shot("destroyed", at("l04",12), "gold_army",
     [A(x=420, pose="stand", adjust=dict(TENSE, arm_near=[30,40], hn=1), actions=[["pose",0.4,0.5,{"brow":3.0,"nod":4}],["pose",1.3,0.4,{"nod":12}]])],
     cam=[[0,428,1460-HEAD+4,6.0,820,"lin"],[1,426,1460-HEAD+4,6.6,820,"inout"]], size="medium",
     fx={"glints":[{"world":[300,1100],"size":200,"base":0.06,"peak":0.3,"period":3.1,"color":GOLD}]})
# ============ Krishna: no, never ============
shot("krishna laughs", at("l05",0,0.9), "battlefield",
     [K(x=660, support="chariot", face=-1, pose="listen", actions=[["pose",0.1,0.8,{"smile":1.0,"nod":-4},"soft"],["pose",1.0,0.14,{"eye":0.0}],["pose",1.16,0.16,{"eye":1.0}],["pose",1.4,0.5,{"nod":6}]])],
     cam=[[0,652,1408-HEAD+4,5.0,800,"lin"],[1,650,1408-HEAD+4,5.9,800,"out"]], chariot=CH, size="medium",
     fx={"glints":[crown("krishna", color=COOL, size=120, base=0.2, at=[0.4, 1.6])]})
shot("this world", at("l05",2), "dwaraka",
     [K(x=540, pose="stand", actions=[["open_palms",0.15,0.8,{},"soft"],["pose",1.0,0.5,{"nod":-4}]])],
     cam=[[0,540,1470,1.25,FEET,"lin"],[1,540,1470-40,1.5,FEET,"inout"]],
     fx={"spark":flyer([[0,KH(0,-60)],[1.15,700,1180,{"ease":"inout","arc":50,"flutter":3}]],flutter=3),
         "glints":[crown("krishna", color=COOL, phase=0.1)]}, after=[["bloom",0.2,1.0,540,1100,500,0.16]])
shot("next world", at("l05",6), "cosmic",
     [K(x=540, pose="stand", adjust={"arm_near":[60,40],"hn":1}, actions=[["pose",0.2,0.9,{"nod":-6,"smile":0.6},"soft"]])],
     cam=[[0,540,1460,1.15,FEET+120,"lin"],[1,540,1460,1.35,FEET+120,"inout"]],
     fx={"spark":flyer([[0,820,1000],[1.3,620,880,{"arc":40,"flutter":4}]],flutter=4)},
     after=[["bloom",0.0,1.4,540,1000,520,0.18]])
shot("never destroyed", at("l05",9), "dwaraka",
     [K(x=560, pose="stand", actions=[["right_hand",0.1,0.6,{},"big"],["pose",0.8,0.5,{"smile":1.0,"nod":4}]])],
     cam=[[0,575,1470-200,2.4,900,"lin"],[1,580,1470-215,2.85,900,"inout"]], size="medium",
     fx={"spark":flyer([[0,860,1050],[0.6,KH(),{"ease":"out","arc":30,"flutter":2}],[1.8,KH(30,-46),{"flutter":1.0}]],gkeys=[[0,0.7],[0.6,1.0],[1.0,1.5],[1.8,1.3]]),
         "glints":[crown("krishna", color=COOL, at=[0.7])]}, after=[["bloom",0.6,1.2,580,1050,420,0.24]])
# ============ the good never come to ruin ============
shot("does good", at("l06",0), "palace_night",
     [A(x=520, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.4,1.0,{"nod":-4,"smile":1.0,"lean":0},"soft"],["namaste",1.5,0.8,{},"soft"]])],
     cam=[[0,520,1470-120,2.6,1060,"lin"],[1,520,1470-150,3.0,1060,"inout"]],
     fx={"spark":lamp(0,0,None, path=[[0,{"who":"arjuna","joint":"heart","dy":-6}],[3.0,{"who":"arjuna","joint":"heart","dy":-6}]], size=24, gkeys=[[0,0.8],[1.2,1.2]])},
     after=[["chamber_fg",-60]])
shot("never bad end", at("l06",3), "split",
     [K(x=700, face=-1, pose="stand", actions=[["pose",0.1,0.4,{"nod":6,"smile":0.9}],["pose",1.0,0.14,{"eye":0.0}],["pose",1.16,0.16,{"eye":1.0}]])],
     cam=[[0,692,1462-HEAD+4,5.2,800,"lin"],[1,690,1462-HEAD+4,6.0,800,"inout"]], size="medium",
     fx={"glints":[crown("krishna", color=COOL, size=120, base=0.2, at=[0.3])]})
# ============ he rises again, carries on ============
shot("rises", at("l07",0), "forest_clearing",
     [A(x=430, pose="lie", speech=False, adjust={"eye":1.0,"brow":1.0},
        actions=[["sit_up",0.15,0.9,{},"big"],["pose",1.1,0.5,{"nod":-4,"smile":0.6,"brow":0.0}]])],
     cam=[[0,440,1430,2.4,1150,"lin"],[1,450,1400,2.7,1100,"inout"]], size="medium",
     fx={"spark":lamp(560, 1440, [[0,0.12],[0.9,0.15],[1.5,1.25],[2.0,1.0]])})
shot("carries on", at("l07",5), "gold_army",
     [A(x=420, pose="stand", speech=False, adjust=dict(CALM, nod=-2), actions=[["walk",0.0,1.6,{"from":420,"to":560}],["pose",0.2,0.8,{"smile":1.0},"soft"]])],
     cam=[[0,440,1460,1.5,FEET,"lin"],[1,560,1460,1.6,FEET,"inout"]],
     fx={"spark":flyer([[0,860,1050],[1.2,{"who":"arjuna","joint":"crown","dx":30,"dy":-30},{"ease":"inout","arc":-40,"flutter":4}],[2.0,{"who":"arjuna","joint":"crown","dx":30,"dy":-30},{"flutter":2}]],gkeys=[[0,0.4],[1.2,1.2]]),
         "glints":[{"world":[420,1458],"size":110,"base":0.3,"peak":0.5,"period":1.9,"color":WARM}]},
     after=[["dust",1.3,11,40],["grass",1.5,3,1545,-300,1400,9,2.0]])
shot("left off", at("l07",11), "gold_army",
     [A(x=560, pose="stand", speech=False, adjust=dict(CALM, smile=1.0), actions=[["walk",0.0,1.3,{"from":560,"to":680}],["pose",1.35,0.5,{"nod":-6},"soft"]])],
     cam=[[0,600,1340,2.6,1060,"lin"],[1,670,1330,2.8,1060,"inout"]], size="medium",
     fx={"spark":lamp(0,0,None, path=[[0,{"who":"arjuna","joint":"crown","dx":30,"dy":-30}],[2.0,{"who":"arjuna","joint":"crown","dx":30,"dy":-30}]], flutter=2, gkeys=[[0,1.1]])},
     after=[["dust",1.3,11,40]])
# ============ what it means for you ============
shot("ten minutes", at("l08",0), "forest_ashram",
     [A(x=STOOLX, support="stool", pose="sit", speech=False, adjust=READ, actions=[["pose",1.2,0.6,{"smile":0.8},"soft"]])],
     cam=[[0,380,1380,1.55,FEET,"lin"],[1,520,1380,1.75,FEET,"inout"]],
     fx={"spark":lamp(LX, LY, [[0,1.0],[1.5,1.3]])}, before=[ST])
shot("yours", at("l08",6), "forest_ashram",
     [A(x=STOOLX, support="stool", pose="sit", speech=False, adjust=dict(READ, arm_near=[40,62]), actions=[["pose",0.3,0.8,{"arm_near":[46,70],"hn":1,"smile":0.8},"soft"]])],
     cam=[[0,505,1300,4.6,960,"lin"],[1,510,1295,5.3,960,"inout"]], size="medium",
     fx={"spark":flyer([[0,LX,LY-40],[0.8,YH[0],YH[1],{"ease":"inout","arc":20,"flutter":1}],[1.3,YH[0],YH[1],{"flutter":0.8}]],flutter=1,trail=0.15,gkeys=[[0,1.0],[1.0,1.35]])},
     before=[ST])
shot("phone again", at("l08",11), "forest_ashram",
     [A(x=STOOLX, support="stool", pose="sit", speech=False, adjust=READ,
        actions=[["pose",0.15,0.4,{"nod":2,"brow":0.8},"soft"],["pose",0.5,0.6,{"arm_near":[110,40],"hn":1,"lean":3},"soft"],["pose",1.65,0.6,{"arm_near":[96,30],"hn":4,"smile":0.9,"nod":-2},"soft"]])],
     cam=[[0,520,1330,2.8,1020,"lin"],[1,530,1340,3.1,1020,"inout"]], size="medium",
     fx={"spark":lamp(LX, LY, [[0,1.0],[0.5,0.7],[2.0,1.2]]),
         "glints":[{"shape":"phone","world":[640,1436],"size":60,"base":0.45,"peak":0.9,"period":99,"at":[0.2],"flash":0.5,"color":SCREEN,"on":[0,1.9]}]},
     before=[ST])
shot("start there", at("l08",15), "forest_ashram",
     [A(x=STOOLX, support="stool", pose="sit", speech=False, adjust=dict(READ, nod=2, smile=1.0), actions=[["pose",0.2,0.7,{"nod":14},"soft"]])],
     cam=[[0,452,1220,5.0,880,"lin"],[1,452,1225,5.6,880,"inout"]], size="medium",
     fx={"glints":[{"world":[520,1300],"size":240,"base":0.25,"peak":0.2,"period":1.7,"color":WARM}]}, before=[ST])
shot("every return", at("l09",0), "seaside_army",
     [A(x=520, pose="stand", speech=False, adjust=CALM, actions=[["open_palms",0.2,0.7,{},"soft"],["pose",1.6,0.6,{"smile":1.0,"nod":-4},"soft"]])],
     cam=[[0,530,1450,1.9,FEET,"lin"],[0.2,530,1440,1.7,FEET,"whip_in"],[1,530,1440,1.55,FEET,"inout"]],
     fx={"blur_q":1,"spark":flyer([[0,{"who":"arjuna","joint":"heart"}],[0.6,820,1050,{"ease":"out","arc":40,"flutter":8}],[1.2,{"who":"arjuna","joint":"heart"},{"ease":"inout","arc":30}],[1.7,260,1080,{"ease":"out","arc":40,"flutter":8}],[2.3,{"who":"arjuna","joint":"heart"},{"ease":"inout","arc":30}],[3.0,{"who":"arjuna","joint":"heart"}]],trail=0.45)}) 
# ============ verse card + loop ============
shot("card a", at("l10",0), "cosmic",
     [K(x=540, pose="stand", speech=False, actions=[["namaste",0.4,1.0,{},"soft"]])],
     cam=[[0,540,1460,1.5,FEET+170,"lin"],[1,540,1460,1.62,FEET+170,"inout"]], verse_card="l10",
     fx={"spark":lamp(540, 1180, None, flutter=3, size=30)}, after=[["bloom",0.0,3.2,540,1100,520,0.2]])
shot("card b", at("l10",5), "forest_ashram",
     [A(x=STOOLX, support="stool", pose="sit", speech=False, adjust=READ, actions=[["pose",1.0,0.6,{"smile":0.9},"soft"]])],
     cam=[[0,480,1330,1.8,1050,"lin"],[1,470,1330,2.05,1050,"inout"]], verse_card="l10",
     fx={"spark":lamp(LX, LY, [[0,1.0]])}, before=[ST], size="medium")
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,470,1330,1.9,1050,"lin"],[0.9,470,1330,2.05,1050,"inout"],[1,470,1330,2.05,1050,"lin"]], "spark":lamp(LX, LY, [[0,1.0]])}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
