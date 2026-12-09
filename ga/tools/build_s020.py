#!/usr/bin/env python3
"""Short s020 shot plan: can't sit still for five minutes -> Gita 6.34-6.35 (the mind is like the wind; practice and dispassion).
Idea-object: a FIREFLY of light = the mind. It darts out of Arjuna's chest while he tries to sit still; it is blown off by
the wind when he speaks of the wind; Krishna catches it calmly; with practice it strays a shorter way each time and is
brought back with an open hand, until it hovers still. Sitting still at dawn by the sea, never worrying in bed (s001).
Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s020"
FEET = 1425; HEAD = 262
SEA, ASH, BAT, COS = 1460, 1450, 1458, 1450          # floors: seaside_army, forest_ashram, battlefield, cosmic
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
STILL = {"eye":0.0,"smile":0.3,"nod":4}                                    # eyes closed, sitting still
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
FF = (1.0, 0.93, 0.62); COOL = (0.80, 0.93, 1.0); THOUGHT = (0.62, 0.74, 1.0); WARM = (1.0, 0.72, 0.34); GOLD = (1.0, 0.86, 0.50)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6}, **k)
def fly(path, **k):
    d = {"size":32,"flutter":5,"trail":0.45,"color":FF,"path":path}; d.update(k); return d
def halo(x, y, size=150, **k): return dict({"world":[x,y],"size":size,"base":0.35,"peak":0.3,"period":1.6,"color":FF}, **k)
def thoughts(y, t0=0.0, n=4, **k):          # dim blue thought-lights drifting past (not chased)
    return [dict({"world":[180 + 230*i, y - 60*(i % 2)],"size":46,"base":0.22,"peak":0.25,"period":1.3 + 0.3*i,"phase":0.2*i,"color":THOUGHT,"on":[t0 + 0.25*i, 99]}, **k) for i in range(n)]
KH = lambda dx=30, dy=-44: {"who":"krishna","joint":"hand","dx":dx,"dy":dy}
AH = lambda dx=0, dy=-18: {"who":"arjuna","joint":"hand","dx":dx,"dy":dy}
AC = lambda dx=0, dy=0: {"who":"arjuna","joint":"heart","dx":dx,"dy":dy}
ACR = lambda dx=0, dy=-30: {"who":"arjuna","joint":"crown","dx":dx,"dy":dy}
# kneeling meditator (floor sit floats; kneel is grounded): world points measured from a --debug still
SX = 470; SEAT = dict(pose="kneel")
SCH = (SX + 22, SEA - 160)          # seated chest (seaside)
SHD = (SX + 118, SEA - 134)          # seated open palm (seaside)
QX = 440; QCH = (QX + 22, ASH - 160); QHD = (QX + 118, ASH - 134)     # same in the ashram
CH = [660, 1.0]
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
END5 = [l for l in tl["lines"] if l["id"] == "l05"][0]["end"]

# ============ HOOK (l01): eyes closed at dawn, the mind darts out ============
shot("sit", 0, "seaside_army",
     [A(x=SX, speech=False, adjust=STILL, **SEAT,
        actions=[["pose",1.7,0.3,{"eye":0.55,"brow":2.2,"nod":-2},"quick"],["pose",2.2,0.5,{"lean":-2},"soft"]])],
     cam=[[0,SX+40,SEA-120,2.5,1050,"lin"],[1,SX+60,SEA-120,2.8,1050,"inout"]], size="medium",
     fx={"spark":fly([[0,*SCH],[1.3,*SCH,{"flutter":2}],[1.75,SCH[0]+170,SCH[1]-130,{"ease":"out","arc":40,"flutter":8}],[2.9,SCH[0]+120,SCH[1]-200,{"ease":"inout","arc":-50,"flutter":12}]],
                      size=38,gkeys=[[0,1.2],[1.3,1.4],[1.8,1.6]]),
         "glints":[halo(*SCH, size=130, on=[0,1.6])]})
shot("fifty places", at("l01",16), "seaside_army",
     [A(x=SX, speech=False, adjust={"eye":0.6,"brow":2.0,"nod":-4}, **SEAT,
        actions=[["pose",0.3,0.4,{"lean":-3,"nod":-8},"soft"],["pose",1.0,0.4,{"nod":2,"brow":3.0},"soft"]])],
     cam=[[0,560,SEA,1.3,FEET,"lin"],[1,600,SEA,1.22,FEET,"inout"]],
     fx={"blur_q":1,"spark":fly([[0,640,1250],[0.35,860,1080,{"arc":40,"flutter":14}],[0.7,300,1000,{"arc":-60}],[1.05,780,880,{"arc":50}],[1.4,220,1180,{"arc":-40}],[1.8,900,1150,{"arc":30}]],
                      size=46,trail=0.7,gkeys=[[0,1.6]]),
         "glints":[halo(*SCH, size=90, base=0.2)]}, after=[["bloom",0.0,1.8,560,1100,420,0.14]])
shot("told krishna", at("l01",18), "seaside_army",
     [A(x=430, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.2,0.6,{"arm_near":[62,112],"hn":1,"brow":2.0},"soft"],["pose",1.4,0.6,{"arm_near":[40,60],"nod":10},"soft"]]),
      K(x=650, pose="stand", face=-1, speech=False, actions=[["pose",0.8,0.6,{"nod":6,"smile":0.5},"soft"]])],
     cam=[[0,560,SEA-60,1.75,1330,"lin"],[1,540,SEA-60,1.9,1330,"inout"]],
     fx={"spark":fly([[0,ACR(40,-40)],[0.8,ACR(-40,-20),{"arc":30,"flutter":8}],[1.6,ACR(50,-60),{"arc":-30}],[2.5,ACR(-30,-30),{"arc":30}]],size=40,gkeys=[[0,1.5]]),
         "glints":[crown("krishna", color=COOL, size=100, phase=0.3)]})
shot("like the wind", at("l01",22), "battlefield",
     [A(x=430, pose="stand", speech=False, adjust=dict(WORRY, arm_near=[60,62], hn=3),
        actions=[["pose",0.1,0.5,{"arm_near":[110,40],"hn":3,"lean":3},"quick"],["pose",1.3,0.6,{"arm_near":[40,60],"hn":1,"brow":2.5,"nod":4},"soft"]])],
     cam=[[0,470,BAT-170,2.4,920,"lin"],[1,480,BAT-180,2.7,920,"inout"]], size="medium",
     fx={"wind":{"t_in":0.7,"n":10,"gain":0.2},
         "spark":fly([[0,560,1200],[0.9,575,1195,{"flutter":4}],[1.3,700,1150,{"ease":"out","arc":22,"flutter":10}],[2.6,1000,980,{"ease":"in","flutter":16}]],size=36)})
# ============ l02: counting breaths... third breath, it's gone ============
shot("counting", at("l02",0), "forest_ashram",
     [A(x=QX, speech=False, adjust=STILL, **SEAT, actions=[["pose",0.4,1.2,{"nod":0,"lean":-1},"soft"],["pose",1.6,1.0,{"nod":4,"lean":0},"soft"]])],
     cam=[[0,QX+60,ASH-40,1.75,1300,"lin"],[1,QX+40,ASH-40,1.95,1300,"inout"]],
     fx={"spark":fly([[0,*QCH],[3.0,*QCH]],flutter=1.2,trail=0.1,size=34,gkeys=[[0,0.9],[0.6,1.4],[1.3,0.9],[2.0,1.4],[2.7,0.9]]),
         "glints":[halo(*QCH, size=120, base=0.25)]})
shot("third breath", at("l02",4), "forest_ashram",
     [A(x=QX, speech=False, adjust=STILL, **SEAT, actions=[["pose",1.0,0.25,{"brow":2.0,"nod":-2},"quick"],["pose",1.2,0.2,{"eye":0.5}]])],
     cam=[[0,QX+20,ASH-150,4.2,980,"lin"],[1,QX+20,ASH-150,4.6,980,"out"]], size="medium",
     fx={"spark":fly([[0,*QCH],[0.9,*QCH,{"flutter":1.5}],[1.5,QCH[0]+180,QCH[1]-260,{"ease":"out","arc":50,"flutter":10}]],size=30,gkeys=[[0,1.0],[0.5,1.4],[0.9,1.6]])})
shot("the meeting", at("l02",10), "forest_ashram",
     [A(x=QX, speech=False, adjust={"eye":0.7,"brow":2.0,"nod":-6}, **SEAT, actions=[["pose",0.6,0.6,dict(SAD, eye=0.7),"soft"]])],
     cam=[[0,800,ASH,1.2,FEET,"lin"],[1,560,ASH,1.3,FEET,"inout"]],
     fx={"spark":fly([[0,880,1020],[0.6,960,1120,{"arc":30,"flutter":12}],[1.2,820,960,{"arc":-30}],[1.9,980,1060,{"arc":30}]],size=48,trail=0.5,gkeys=[[0,1.6]]),
         "glints":[halo(900, 1050, size=200, base=0.25)]})
# ============ l03: Arjuna's complaint ============
shot("this mind", at("l03",0), "battlefield",
     [A(x=430, pose="stand", adjust=WORRY, actions=[["pose",0.1,0.5,{"arm_near":[62,112],"hn":1,"brow":2.0},"soft"]])],
     cam=[[0,450,BAT-200,3.0,900,"lin"],[1,445,BAT-215,3.4,900,"inout"]], size="medium",
     fx={"spark":fly([[0,ACR(60,-10)],[0.5,ACR(-50,-40),{"arc":30,"flutter":8}],[1.0,ACR(70,-50),{"arc":-30}],[1.6,ACR(-40,-20),{"arc":30}]],size=30)})
shot("restless", at("l03",4), "battlefield",
     [A(x=430, pose="stand", adjust=dict(TENSE, eye=1.0), actions=[["pose",0.4,0.4,{"brow":3.0,"nod":4}]] + BLINK(1.1))],
     cam=[[0,438,BAT-HEAD+4,5.8,820,"lin"],[1,436,BAT-HEAD+4,6.4,820,"inout"]], size="medium",
     fx={"blur_q":1,"spark":fly([[0,370,1170],[0.45,510,1230,{"arc":30,"flutter":10}],[0.9,380,1255,{"arc":-30}],[1.5,515,1175,{"arc":30}]],size=26,trail=0.6,gkeys=[[0,1.4]])})
shot("stubborn", at("l03",6), "battlefield",
     [A(x=400, pose="stand", adjust=WORRY, actions=[["pose",0.2,0.6,{"arm_near":[110,40],"hn":4,"brow":2.0},"soft"],["pose",1.6,0.6,{"arm_near":[40,60],"hn":1,"nod":10},"soft"],["pose",2.6,0.5,{"arm_near":[62,112],"hn":1},"soft"]]),
      K(x=690, support="chariot", face=-1, pose="listen", speech=False, actions=[["pose",1.0,0.6,{"nod":6,"smile":0.6},"soft"]])],
     cam=[[0,440,BAT,1.3,FEET,"lin"],[1,620,BAT,1.45,FEET,"inout"]], chariot=CH,
     fx={"spark":fly([[0,ACR(50,-60)],[0.7,ACR(-70,-20),{"arc":40,"flutter":12}],[1.4,ACR(90,-90),{"arc":-40}],[2.1,ACR(-50,10),{"arc":40}],[2.8,ACR(80,-30),{"arc":-30}],[3.6,ACR(-40,-70),{"arc":30}]],size=40,gkeys=[[0,1.5]]),
         "glints":[crown("krishna", color=COOL, size=100)]},
     after=[["dust",1.3,7,30],["grass",1.5,3,1545,-300,1400,7,2.0]])
shot("rein it in", at("l03",10), "battlefield",
     [A(x=600, face=-1, pose="stand", adjust=TENSE,
        actions=[["pose",0.1,0.3,{"arm_near":[110,40],"hn":3,"lean":4,"eye":1.0},"quick"],["pose",0.7,0.3,{"arm_near":[96,30],"hn":3},"quick"]])],
     cam=[[0,580,BAT-170,2.5,920,"lin"],[0.3,575,BAT-170,2.8,920,"whip_in"],[1,575,BAT-175,2.9,920,"inout"]], size="medium",
     fx={"blur_q":1,"spark":fly([[0,500,1190],[0.4,470,1110,{"arc":30,"flutter":14}],[0.8,540,1080,{"arc":-30}],[1.3,430,1150,{"arc":40}]],size=34,trail=0.6,gkeys=[[0,1.4]])})
shot("stopping wind", at("l03",19), "seaside_army",
     [A(x=440, pose="stand", speech=False, adjust=dict(WORRY, arm_near=[90,120], hn=1),
        actions=[["pose",0.2,0.6,{"arm_near":[120,150],"lean":4},"soft"],["pose",1.4,0.6,{"arm_near":[30,40],"nod":12,"brow":2.0},"soft"]])],
     cam=[[0,520,SEA,1.35,FEET,"lin"],[1,560,SEA,1.5,FEET,"inout"]],
     fx={"wind":{"n":16,"gain":0.22,"y0":0.2,"y1":0.7},"blur_q":1,
         "spark":fly([[0,ACR(60,-40)],[0.5,700,1050,{"ease":"out","arc":30,"flutter":14}],[1.4,900,880,{"arc":-30,"flutter":18}],[2.4,1080,760,{"ease":"in","flutter":20}]],size=46,trail=0.7,gkeys=[[0,1.6]])})
# ============ l04: Krishna: no doubt... but by practice and dispassion ============
shot("krishna smiles", at("l04",0,0.9), "battlefield",
     [K(x=660, support="chariot", face=-1, pose="listen", actions=[["pose",0.1,0.8,{"smile":1.0,"nod":-4},"soft"]] + BLINK(1.2) + [["pose",1.6,0.6,{"nod":6},"soft"]])],
     cam=[[0,652,1408-HEAD+4,5.0,800,"lin"],[1,650,1408-HEAD+4,5.8,800,"out"]], chariot=CH, size="medium",
     fx={"glints":[crown("krishna", color=COOL, size=120, base=0.2, at=[0.5])],
         "spark":fly([[0,520,1140],[1.2,580,1120,{"arc":20,"flutter":6}],[2.4,540,1160,{"arc":-20}],[3.6,575,1130,{"arc":20}]],size=18,trail=0.4)})
shot("krishna catches", at("l04",5), "seaside_army",
     [K(x=560, pose="stand", actions=[["right_hand",0.9,0.6,{},"big"],["pose",1.7,0.5,{"smile":0.9,"nod":4},"soft"]])],
     cam=[[0,565,SEA-200,2.3,930,"lin"],[1,575,SEA-210,2.6,930,"inout"]], size="medium",
     fx={"spark":fly([[0,260,1080],[0.6,420,1200,{"arc":40,"flutter":12}],[1.2,KH(),{"ease":"out","arc":50,"flutter":6}],[3.4,KH(30,-46),{"flutter":1.0}]],size=34,gkeys=[[0,1.3],[1.2,1.0],[2.0,1.5]]),
         "glints":[crown("krishna", color=COOL, at=[1.3])]}, after=[["bloom",1.4,1.6,580,1100,420,0.2]])
shot("son of kunti", at("l04",13), "cosmic",
     [K(x=540, pose="stand", adjust={"arm_near":[60,40],"hn":1}, actions=[["open_palms",0.1,0.7,{},"soft"],["pose",0.8,0.4,{"smile":0.8,"nod":-3},"soft"]])],
     cam=[[0,540,COS,1.2,FEET+120,"lin"],[1,540,COS,1.38,FEET+120,"inout"]],
     fx={"spark":fly([[0,540,1150],[2.0,540,1140]],flutter=0.8,trail=0.1,size=42,gkeys=[[0,1.2],[0.8,1.6]])},
     after=[["bloom",0.0,1.4,540,1080,480,0.18]])
shot("by practice", at("l04",18), "forest_ashram",
     [A(x=QX, speech=False, adjust=STILL, **SEAT, actions=[["pose",0.3,0.6,{"arm_near":[60,40],"hn":1},"soft"],["pose",1.0,0.5,{"smile":0.8},"soft"]])],
     cam=[[0,QX+60,ASH-110,2.7,1040,"lin"],[1,QX+70,ASH-110,2.45,1040,"inout"]], size="medium",
     fx={"spark":fly([[0,*QCH],[0.4,QCH[0]+170,QCH[1]-150,{"ease":"out","arc":30,"flutter":8}],[1.1,*QHD,{"ease":"inout","arc":-30,"flutter":3}],[1.8,*QHD,{"flutter":1}]],size=32,gkeys=[[0,1.3]])})
shot("reined in", at("l04",21), "forest_ashram",
     [A(x=QX, speech=False, adjust=dict(STILL, arm_near=[60,40], hn=1), **SEAT, actions=[["pose",0.4,0.8,{"smile":1.0,"nod":2},"soft"]])],
     cam=[[0,QHD[0]-20,QHD[1]-40,5.0,960,"lin"],[1,QHD[0]-20,QHD[1]-40,5.5,960,"inout"]], size="medium",
     fx={"spark":fly([[0,QHD[0],QHD[1]-8],[2.0,*QHD]],flutter=0.6,trail=0.05,size=22,gkeys=[[0,1.0],[1.0,1.6]]),
         "glints":[halo(*QHD, size=110, base=0.2, peak=0.4)]}, after=[["bloom",0.6,1.2,QHD[0],QHD[1],260,0.2]])
# ============ l05: practice = bring it back without anger; dispassion = don't chase ============
shot("practice means", at("l05",0), "seaside_army",
     [A(x=SX, speech=False, adjust=STILL, **SEAT, actions=[["pose",1.4,0.6,{"arm_near":[60,40],"hn":1,"smile":0.6},"soft"]])],
     cam=[[0,430,SEA,1.3,FEET,"lin"],[1,520,SEA,1.38,FEET,"inout"]],
     fx={"spark":fly([[0,*SCH],[0.6,SCH[0]+260,SCH[1]-160,{"ease":"out","arc":40,"flutter":8}],[1.6,*SHD,{"ease":"inout","arc":-40,"flutter":3}],[2.6,*SHD,{"flutter":1}]],size=44,gkeys=[[0,1.6]]),
         "glints":[halo(*SCH, size=100, base=0.2)]}, after=[["bloom",0.0,2.5,800,1000,520,0.14]])
shot("bring it back", at("l05",9), "battlefield",
     [A(x=420, pose="stand", speech=False, adjust=CALM, actions=[["open_palms",0.4,0.7,{},"soft"],["pose",1.3,0.6,{"smile":1.0,"nod":-3},"soft"]])],
     cam=[[0,440,BAT-150,2.2,960,"lin"],[1,450,BAT-150,2.45,960,"inout"]], size="medium",
     fx={"spark":fly([[0,640,1140],[0.5,600,1160,{"arc":10,"flutter":4}],[1.3,AC(20,-10),{"ease":"inout","arc":-30,"flutter":2}],[2.4,AC(20,-10),{"flutter":0.8}]],size=32,gkeys=[[0,1.0],[1.3,1.5]])})
shot("dispassion", at("l05",11), "forest_ashram",
     [A(x=500, pose="stand", speech=False, adjust=CALM, actions=[["walk",0.0,1.4,{"from":420,"to":540}],["pose",0.4,0.6,{"smile":0.8,"nod":-2},"soft"]])],
     cam=[[0,470,ASH,1.6,FEET,"lin"],[1,540,ASH,1.65,FEET,"inout"]],
     fx={"spark":fly([[0,AC(14,-6)],[2.0,AC(14,-6)]],flutter=0.8,trail=0.15,size=34,gkeys=[[0,1.4]]),
         "glints":thoughts(1180, n=4)})
shot("dont chase", at("l05",15), "forest_ashram",
     [A(x=520, pose="stand", speech=False, adjust=dict(CALM, eye=1.0), actions=[["pose",0.5,0.6,{"eye":0.0,"smile":0.9,"nod":4},"soft"]])],
     cam=[[0,528,ASH-HEAD+4,5.4,820,"lin"],[1,527,ASH-HEAD+4,6.0,820,"inout"]], size="medium",
     fx={"spark":fly([[0,588,1235],[2.5,590,1232]],flutter=0.6,trail=0.05,size=18,gkeys=[[0,1.3]]),
         "glints":[{"world":[420,1150],"size":40,"base":0.2,"peak":0.2,"period":1.5,"color":THOUGHT},{"world":[640,1120],"size":36,"base":0.18,"peak":0.2,"period":1.9,"color":THOUGHT}]})
# ============ verse card (one dark shot) + loop ============
shot("card", round((END5 + 0.03) * 60) / 60, "cosmic",
     [K(x=540, pose="stand", speech=False, actions=[["namaste",0.4,1.0,{},"soft"]])],
     cam=[[0,540,COS,1.5,FEET+170,"lin"],[1,540,COS,1.62,FEET+170,"inout"]], verse_card="l07",
     fx={"spark":fly([[0,540,1180],[8,540,1176]],flutter=0.8,trail=0.1,size=30)}, after=[["bloom",0.0,3.2,540,1100,520,0.2]])
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,SX+40,SEA-120,2.75,1050,"lin"],[0.9,SX+40,SEA-120,2.5,1050,"inout"],[1,SX+40,SEA-120,2.5,1050,"lin"]],
              "spark":fly([[0,*SCH],[2,*SCH]],flutter=1.2,trail=0.1,size=38,gkeys=[[0,1.2]]), "glints":[halo(*SCH, size=130)]}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
