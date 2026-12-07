#!/usr/bin/env python3
"""Short s009 shot plan: waiting for the perfect plan -> Gita 18.48 (every beginning is clouded by flaws, as fire by smoke).
Idea-object: the ALTAR FLAME. Cold coals while he waits (hand half-raised, never lighting); Krishna holds a flame wrapped
in smoke; when Arjuna finally lights it, smoke comes first (grey drifting wisps), then the fire shows through (flare,
embers, bloom). Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s009"
FEET = 1425; HEAD = 262
FA, DW, FC, BF, CO = 1450, 1470, 1450, 1458, 1460      # floors: forest_ashram dwaraka forest_clearing battlefield cosmic
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
def BL(t): return [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
GOLD = (1.0, 0.90, 0.62); COOL = (0.80, 0.93, 1.0); WARM = (1.0, 0.72, 0.34); COLD = (0.62, 0.70, 0.90); SMOKE = (0.60, 0.60, 0.64)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6}, **k)
def flame(x, y, g=None, **k):
    d = {"shape":"flame","size":50,"flutter":1.2,"orbit":0,"trail":0.06,"color":WARM,"path":[[0,x,y],[30,x,y]]}
    if g: d["gkeys"] = g
    d.update(k); return d
def held(who, dx, dy, g=None, **k):
    j = {"who":who,"joint":"hand","dx":dx,"dy":dy}
    return flame(0, 0, g, path=[[0, j], [30, j]], **k)
def coals(x, y, **k): return dict({"world":[x,y],"size":120,"base":0.55,"peak":0.25,"period":3.3,"color":COLD}, **k)
def smoke(cam, wy, gain=0.16, **k):
    c = cam[0]; sy = c[4] + (wy - c[2]) * c[3]
    return dict({"n":9,"speed":140,"color":SMOKE,"gain":gain,"y0":max(0.02,(sy-420)/1920),"y1":min(0.95,(sy-30)/1920)}, **k)
AX = 420; LX, LY = 530, FA - 14                       # Arjuna kneels at x=420; the altar fire sits on the floor in front of him
HALF = {"arm_near":[62,70],"hn":1}                  # hand half-raised toward the altar
KP = {"arm_near":[72,24],"hn":1}                    # Krishna's open palm holding the flame
KH = lambda dx=6, dy=-18: (dx, dy)
CH = [660,1.0]

# ============ HOOK: kneeling at the unlit altar, hand half-raised, never lighting ============
c = [[0,470,FA-90,3.0,1100,"lin"],[1,475,FA-95,3.35,1100,"inout"]]
shot("waiting", 0, "forest_ashram",
     [A(x=AX, pose="kneel", speech=False, adjust=dict(WORRY, **HALF),
        actions=[["pose",0.5,0.6,{"arm_near":[55,60]},"soft"],["pose",1.2,0.5,dict(HALF),"soft"]] + BL(1.0))],
     cam=c, fx={"glints":[coals(LX, LY)]}, size="medium")
shot("three years", at("l01",5), "forest_ashram",
     [A(x=AX, pose="kneel", speech=False, adjust=dict(WORRY, **HALF), actions=[["pose",0.3,1.0,dict(SAD, arm_near=[40,50]),"soft"]])],
     cam=[[0,560,FA,1.35,FEET,"lin"],[1,520,FA,1.22,FEET,"out"]],
     fx={"glints":[coals(LX, LY, size=60), {"world":[820,1020],"size":70,"base":0.15,"peak":0.3,"period":3.0,"color":COOL}]})
shot("krishna said", at("l01",9), "dwaraka",
     [K(x=560, pose="stand", speech=False, actions=[["right_hand",0.15,0.6,{},"big"],["pose",0.8,0.5,{"smile":0.8,"nod":4}]])],
     cam=[[0,575,DW-200,2.4,900,"lin"],[1,580,DW-215,2.85,900,"inout"]], size="medium",
     fx={"spark":{"shape":"flame","size":28,"flutter":3,"trail":0.4,"color":WARM,
                  "path":[[0,860,1100],[0.7,{"who":"krishna","joint":"hand","dx":30,"dy":-44},{"ease":"out","arc":50,"flutter":2}],[3.0,{"who":"krishna","joint":"hand","dx":30,"dy":-46},{"flutter":1.2}]]},
         "glints":[crown("krishna", color=COOL, at=[0.6])]})
c = [[0,668,DW-225,4.4,900,"lin"],[1,672,DW-238,5.0,900,"inout"]]
shot("every fire", at("l01",13), "dwaraka",
     [K(x=560, pose="stand", speech=False, adjust=dict(KP, smile=0.7), actions=[["pose",0.6,1.2,{"arm_near":[80,30],"nod":3},"soft"]])],
     cam=c, size="medium",
     fx={"spark":held("krishna",6,-18,[[0,0.6],[0.8,0.45],[1.8,1.1]]), "wind":smoke(c, DW-260, 0.2)})
# ============ the waiting: right time, everything ready, then ============
shot("right time", at("l02",0,1.0), "forest_clearing",
     [A(x=460, pose="stand", speech=False, adjust=dict(WORRY, nod=-6), actions=[["pose",0.4,1.0,{"nod":-10,"brow":1.5},"soft"]] + BL(1.6))],
     cam=[[0,470,FC,1.6,FEET,"lin"],[1,480,FC-30,1.8,FEET,"inout"]],
     fx={"glints":[{"world":[720,720],"size":170,"base":0.25,"peak":0.8,"period":2.2,"color":COOL}]},
     after=[["grass",1.5,3,1545,-300,1400,6,2.0]])
shot("everything ready", at("l02",4), "forest_clearing",
     [A(x=460, pose="stand", speech=False, adjust=dict(WORRY, nod=-4), actions=[["pose",0.2,0.6,{"brow":2.0,"nod":4},"soft"]] + BL(1.0))],
     cam=[[0,468,FC-HEAD+4,5.4,820,"lin"],[1,468,FC-HEAD+4,6.1,820,"inout"]], size="medium",
     fx={"glints":[crown("arjuna", color=COOL, size=100, base=0.12, peak=0.4)]})
shot("then start", at("l02",7), "forest_ashram",
     [A(x=AX, pose="kneel", speech=False, adjust=dict(WORRY, **HALF), actions=[["pose",0.3,0.8,{"arm_near":[24,14],"hn":0,"nod":12},"soft"]])],
     cam=[[0,500,FA-120,3.6,1000,"lin"],[1,515,FA-70,3.9,1100,"inout"]], size="medium",
     fx={"glints":[coals(LX, LY, base=0.1)]})
# ============ the day never comes; Krishna told Arjuna ============
shot("never comes", at("l03",0), "forest_clearing",
     [A(x=480, pose="stand", speech=False, adjust=SAD, actions=[["pose",0.6,1.0,{"nod":16},"soft"]])],
     cam=[[0,560,FC,1.3,FEET,"lin"],[1,540,FC,1.4,FEET,"inout"]],
     fx={"glints":[{"world":[760,680],"size":160,"base":0.3,"peak":0.4,"period":2.2,"color":COOL,"on":[0,1.3]}]},
     after=[["grass",1.5,3,1545,-300,1400,6,2.0]])
shot("told arjuna", at("l03",6), "battlefield",
     [A(x=400, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.8,0.7,{"nod":10,"brow":2.0},"soft"]]),
      K(x=690, support="chariot", pose="reins", speech=False, actions=[["pose",1.0,0.6,{"nod":6},"soft"]])],
     cam=[[0,620,BF,1.45,FEET,"lin"],[1,440,BF,1.25,FEET,"inout"]], chariot=CH,
     fx={"glints":[crown("krishna", color=COOL, size=100, phase=0.3), {"who":"arjuna","joint":"heart","size":70,"base":0.12,"peak":0.2,"period":3,"color":COLD}]},
     after=[["dust",1.3,7,30]])
# ============ Krishna: don't abandon it ============
shot("kuntiputra", at("l04",0), "battlefield",
     [K(x=660, support="chariot", face=-1, pose="listen", actions=[["pose",0.2,0.6,{"smile":0.7,"nod":4},"soft"],["pose",0.9,0.5,dict(KP),"soft"]]) ],
     cam=[[0,620,BF-230,2.5,900,"lin"],[1,632,BF-240,2.85,900,"inout"]], chariot=CH, size="medium",
     fx={"glints":[crown("krishna", color=COOL, at=[0.5])], "spark":held("krishna",-6,-18,[[0,0.0],[0.9,0.0],[1.4,0.8]])})
shot("yours by nature", at("l04",3), "battlefield",
     [A(x=420, pose="stand", speech=False, adjust=dict(CALM, brow=0.8), actions=[["pose",0.3,0.8,{"nod":-4,"smile":0.4},"soft"]] + BL(1.1))],
     cam=[[0,428,BF-HEAD+4,5.6,820,"lin"],[1,426,BF-HEAD+4,6.3,820,"inout"]], size="medium",
     fx={"glints":[{"who":"arjuna","joint":"heart","dy":-10,"size":110,"base":0.25,"peak":0.6,"period":1.8,"color":WARM}]})
c = [[0,540,CO-70,1.9,1300,"lin"],[1,540,CO-80,2.1,1300,"inout"]]
shot("even with flaws", at("l04",7), "cosmic",
     [K(x=540, pose="stand", adjust=dict(KP, smile=0.5), actions=[["pose",0.3,0.8,{"nod":5},"soft"]])],
     cam=c, fx={"spark":held("krishna",6,-18,[[0,1.0],[0.6,0.45],[1.3,0.9]]), "wind":smoke(c, CO-250, 0.14)},
     after=[["bloom",0.0,1.4,540,1000,520,0.14]])
shot("do not abandon", at("l04",12), "battlefield",
     [K(x=660, support="chariot", face=-1, pose="listen", actions=[["pose",0.1,0.4,{"nod":8,"smile":0.6,"brow":0.6}],["pose",0.7,0.4,{"nod":0}]] + BL(1.0))],
     cam=[[0,652,1408-HEAD+4,5.0,800,"lin"],[1,650,1408-HEAD+4,5.8,800,"out"]], chariot=CH, size="medium",
     fx={"glints":[crown("krishna", color=COOL, size=120, base=0.2, at=[0.3])]})
# ============ every beginning is clouded, as fire by smoke ============
c = [[0,540,DW,1.6,FEET,"lin"],[1,540,DW-20,1.75,FEET,"inout"]]
shot("every beginning", at("l05",0,0.95), "dwaraka",
     [K(x=540, pose="stand", actions=[["pose",0.1,0.8,{"smile":1.0,"nod":-4},"soft"],["pose",0.9,0.6,dict(KP),"soft"]])],
     cam=c, fx={"spark":held("krishna",6,-18,[[0,0.0],[0.9,0.0],[1.4,0.7]]), "wind":smoke(c, DW-250, 0.12, t_in=1.0),
                "glints":[crown("krishna", color=COOL, size=110)]})
c = [[0,500,FA-90,3.2,1100,"lin"],[1,508,FA-90,3.6,1100,"inout"]]
shot("lights it", at("l05",2), "forest_ashram",
     [A(x=AX, pose="kneel", speech=False, adjust=dict(WORRY, **HALF), actions=[["pose",0.15,0.6,{"arm_near":[78,88],"hn":4,"lean":4},"soft"],["pose",1.0,0.6,{"lean":0,"brow":2.0},"soft"]])],
     cam=c, size="medium",
     fx={"spark":flame(LX, LY, [[0,0.0],[0.5,0.3],[1.9,0.4]]), "wind":smoke(c, LY-80, 0.24, t_in=0.5)})
c = [[0,540,CO,1.4,FEET+120,"lin"],[1,540,CO,1.2,FEET+120,"out"]]
shot("as fire", at("l05",7), "cosmic",
     [K(x=540, pose="stand", adjust=dict(KP, smile=0.8), actions=[["pose",0.5,0.6,{"nod":-4,"smile":1.0},"soft"]])],
     cam=c, fx={"spark":held("krishna",6,-18,[[0,0.6],[0.9,1.5]], size=30), "wind":smoke(c, CO-250, 0.16, t_out=0.9)},
     after=[["bloom",0.8,1.2,560,1000,520,0.22]])
# ============ smoke means mistakes, rough work ============
c = [[0,470,FA,1.5,FEET,"lin"],[1,500,FA,1.4,FEET,"inout"]]
shot("smoke means", at("l06",0), "forest_ashram",
     [A(x=AX, pose="kneel", speech=False, adjust=dict(TENSE, eye=1.0, lean=-2), actions=[["pose",0.2,0.5,{"arm_near":[120,60],"hn":4,"lean":-4},"soft"],["pose",0.9,0.4,{"arm_near":[90,40]},"soft"],["pose",1.3,0.4,{"arm_near":[120,60]},"soft"]])],
     cam=c, fx={"spark":flame(LX, LY, [[0,0.4],[1.0,0.3]]), "wind":smoke(c, LY-80, 0.26)})
shot("mistakes", at("l06",2), "forest_clearing",
     [A(x=460, pose="stand", speech=False, adjust=dict(TENSE, eye=1.0), actions=[["pose",0.2,0.7,{"arm_near":[120,150],"hn":4,"nod":14},"soft"]] + BL(1.2))],
     cam=[[0,470,FC-200,2.6,900,"lin"],[1,465,FC-212,3.0,900,"inout"]], size="medium",
     fx={"glints":[{"who":"arjuna","joint":"hand","size":80,"base":0.2,"peak":0.4,"period":1.6,"color":WARM}]})
c = [[0,520,FA-60,4.0,1150,"lin"],[1,525,FA-55,4.4,1150,"inout"]]
shot("rough", at("l06",6), "forest_ashram",
     [A(x=AX, pose="kneel", speech=False, adjust=dict(WORRY, nod=10, lean=4, arm_near=[60,40], hn=1), actions=[["pose",0.3,0.6,{"lean":6,"smile":0.2},"soft"]])],
     cam=c, size="medium", fx={"spark":flame(LX, LY, [[0,0.5],[0.5,0.2],[1.2,0.5]]), "wind":smoke(c, LY-60, 0.2)})
# ============ whoever never lights it, never gets the light ============
shot("afraid", at("l07",0), "battlefield",
     [A(x=520, pose="stand", speech=False, adjust=WORRY, actions=[["walk",0.1,1.4,{"from":520,"to":420}],["pose",1.6,0.6,{"nod":12,"brow":2.0},"soft"]])],
     cam=[[0,520,BF,1.7,FEET,"lin"],[1,470,BF,1.6,FEET,"inout"]],
     fx={"spark":flame(700, BF-12, [[0,0.8]], size=30)}, after=[["dust",1.3,9,36]])
shot("never light", at("l07",10), "dwaraka",
     [A(x=500, pose="stand", speech=False, adjust=SAD, actions=[["pose",0.4,1.0,{"nod":18},"soft"]])],
     cam=[[0,500,DW,1.3,FEET,"lin"],[1,500,DW,1.18,FEET,"out"]],
     fx={"glints":[crown("arjuna", color=COLD, size=130, base=0.45, peak=0.2, period=3, on=[0,1.2])]})
# ============ light it today: smoke, then the fire shows ============
c = [[0,470,FA-60,2.4,1100,"lin"],[0.25,490,FA-80,3.0,1100,"whip_in"],[1,495,FA-85,3.2,1100,"inout"]]
shot("light today", at("l08",0), "forest_ashram",
     [A(x=AX, pose="kneel", speech=False, adjust=dict(CALM, brow=0.5, **HALF), actions=[["pose",0.2,0.5,{"arm_near":[78,88],"hn":4,"lean":4},"soft"],["pose",1.0,0.5,{"smile":0.9,"lean":0}]])],
     cam=c, size="medium", fx={"blur_q":1,"spark":flame(LX, LY, [[0,0.2],[0.5,0.9],[1.2,1.0]]), "wind":smoke(c, LY-80, 0.2)})
shot("own path", at("l08",6), "forest_clearing",
     [A(x=380, pose="stand", speech=False, adjust=dict(CALM, arm_near=[62,70], hn=1), actions=[["walk",0.0,1.6,{"from":380,"to":540}],["pose",0.3,0.8,{"smile":1.0,"nod":-2},"soft"]])],
     cam=[[0,420,FC,1.7,FEET,"lin"],[1,520,FC,1.8,FEET,"inout"]],
     fx={"spark":held("arjuna",4,-16,[[0,1.0]])}, after=[["grass",1.5,3,1545,-300,1400,8,2.0]])
c = [[0,500,FA,1.45,FEET,"lin"],[1,490,FA,1.6,FEET,"inout"]]
shot("smoke clears", at("l08",10), "forest_ashram",
     [A(x=AX, pose="kneel", speech=False, adjust=dict(HAPPY, arm_near=[30,30], hn=1), actions=[["pose",0.4,0.8,{"nod":-6},"soft"]])],
     cam=c, fx={"spark":flame(LX, LY, [[0,1.0],[0.8,1.45]], size=32), "wind":smoke(c, LY-80, 0.16, t_out=0.7)},
     after=[["embers",1.0,3,16,LX,LY-30]])
shot("fire shows", at("l08",12), "dwaraka",
     [A(x=500, pose="stand", speech=False, adjust=HAPPY, actions=[["pose",0.2,0.6,{"nod":-6,"smile":1.0},"soft"]] + BL(0.9))],
     cam=[[0,508,DW-HEAD+4,5.4,820,"lin"],[1,508,DW-HEAD+4,6.0,820,"inout"]], size="medium",
     fx={"glints":[{"who":"arjuna","joint":"heart","dy":-10,"size":140,"base":0.4,"peak":0.6,"period":1.6,"color":WARM}]})
# ============ verse card + loop ============
shot("card a", at("l09",0,0.2), "forest_ashram",
     [A(x=AX, pose="kneel", speech=False, adjust=dict(CALM, arm_near=[30,30], hn=1), actions=[["namaste",0.4,1.0,{},"soft"]])],
     cam=[[0,480,FA-40,1.9,1250,"lin"],[1,480,FA-50,2.05,1250,"inout"]], verse_card="l09",
     fx={"spark":flame(LX, LY, [[0,1.3]], size=30)}, after=[["embers",1.0,5,14,LX,LY-30]])
shot("card b", at("l09",5), "dwaraka",
     [K(x=560, pose="stand", speech=False, adjust=dict(KP, smile=0.9), actions=[["pose",0.5,0.8,{"nod":4},"soft"]])],
     cam=[[0,600,DW-180,2.3,950,"lin"],[1,600,DW-190,2.5,950,"inout"]], verse_card="l09", size="medium",
     fx={"spark":held("krishna",6,-18,[[0,1.2]])})
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,470,FA-90,2.85,1100,"lin"],[0.9,470,FA-90,3.0,1100,"inout"],[1,470,FA-90,3.0,1100,"lin"]], "glints":[coals(LX, LY)]}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
