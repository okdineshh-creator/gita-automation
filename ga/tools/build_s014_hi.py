#!/usr/bin/env python3
"""Short s014 shot plan: too many options, zero decisions -> Gita 3.2 (Arjuna asks for one clear way) + 3.8 (action beats inaction).
Idea-object: DOORS OF LIGHT. Tall glowing doorways float around Arjuna at a forest fork (job / business / study); he steps
left, stops, steps right, stops. When he finally takes one step, the doors fold into a single lit path on the ground.
Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s014"
FEET = 1425; HEAD = 262
FC, DW, BF, CO = 1450, 1470, 1458, 1460      # floors: forest_clearing dwaraka battlefield cosmic
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
GOLD = (1.0, 0.90, 0.62); COOL = (0.80, 0.93, 1.0); WARM = (1.0, 0.72, 0.34); ROSE = (1.0, 0.80, 0.70)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6}, **k)
def door(x, y=FC-200, size=190, mult=2.2, **k):
    return dict({"shape":"phone","world":[x,y],"size":round(size*mult),"base":0.55,"peak":0.35,"period":3.0,"color":GOLD}, **k)
def flyer(path, **k):
    d = {"shape":"flame","size":28,"flutter":4,"trail":0.4,"color":WARM,"path":path}; d.update(k); return d
def still(p, **k): return flyer([[0,*p],[30,*p]] if isinstance(p, tuple) else [[0,p],[30,p]], flutter=2, trail=0.06, **k)
KH = lambda dx=30, dy=-44: {"who":"krishna","joint":"hand","dx":dx,"dy":dy}
AH = lambda dx=0, dy=-18: {"who":"arjuna","joint":"hand","dx":dx,"dy":dy}
AC = lambda dx=30, dy=-30: {"who":"arjuna","joint":"crown","dx":dx,"dy":dy}
def path_glints(x0, x1, n=6, t0=0.0, dt=0.12, y=FC+2):
    return [{"world":[round(x0+(x1-x0)*i/(n-1)), y],"size":140,"base":0.55,"peak":0.4,"period":2.2,"phase":i*0.13,"color":WARM,"on":[t0+i*dt,99]} for i in range(n)]
DL, DR = 320, 760          # the two doors of the fork (left: job, right: business); a third (study) floats high centre
CH = [660, 1.0]

# ============ HOOK: at the fork, left two steps, stop; right two steps, stop ============
shot("fork", 0, "forest_clearing",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=WORRY,
        actions=[["walk",0.0,0.9,{"from":600,"to":480}],["pose",0.95,0.4,{"nod":4,"brow":2.0},"soft"]])],
     cam=[[0,540,FC,1.55,FEET,"lin"],[1,520,FC,1.7,FEET,"inout"]],
     fx={"glints":[door(DL, at=[0.9]), door(DR, phase=0.5)]}, size="full")
shot("right", at("l01",2), "forest_clearing",
     [A(x=480, pose="stand", speech=False, adjust=dict(WORRY, brow=2.0),
        actions=[["walk",0.0,0.8,{"from":480,"to":600}],["pose",0.85,0.4,{"nod":10,"arm_near":[30,40]},"soft"]])],
     cam=[[0,500,FC-150,2.9,1060,"lin"],[1,600,FC-150,3.1,1060,"inout"]],
     fx={"glints":[door(DR, size=200, at=[0.8], phase=0.2)]}, size="medium")
shot("or study", at("l01",4), "forest_clearing",
     [A(x=600, pose="stand", speech=False, adjust=dict(WORRY, brow=2.0), actions=[["pose",0.1,0.3,{"nod":-6}],*BLINK(0.9),["pose",1.3,0.4,{"nod":10}]])],
     cam=[[0,608,FC-HEAD+4,5.4,820,"lin"],[1,606,FC-HEAD+4,6.1,820,"inout"]], size="close",
     fx={"glints":[door(680, FC-300, size=40, mult=1, base=0.4, at=[0.3])]})
shot("year gone", at("l01",6), "forest_clearing",
     [A(x=540, pose="stand", speech=False, adjust=SAD, actions=[["pose",0.5,1.5,{"nod":16,"arm_near":[20,24]},"soft"]])],
     cam=[[0,540,FC,1.75,FEET-120,"lin"],[1,540,FC,1.25,FEET,"inout"]],
     fx={"glints":[door(DL, phase=0.1), door(DR, phase=0.6), door(540, FC-420, size=150, phase=0.35)]})
shot("arjuna told", at("l01",10), "battlefield",
     [A(x=400, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.6,0.7,{"nod":4,"brow":2.0,"arm_near":[60,40],"hn":1},"soft"]]),
      K(x=690, support="chariot", pose="reins", speech=False, actions=[["pose",0.9,0.6,{"nod":6,"smile":0.6},"soft"]])],
     cam=[[0,620,BF,1.45,FEET,"lin"],[1,460,BF,1.3,FEET,"inout"]], chariot=CH,
     fx={"glints":[crown("krishna", color=COOL, size=100, phase=0.3)]},
     after=[["dust",1.3,7,30],["grass",1.5,3,1545,-300,1400,7,2.0]])
shot("one way", at("l01",17), "battlefield",
     [A(x=420, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.05,0.4,{"arm_near":[150,60],"hn":1,"brow":2.0},"big"]]),
      K(x=660, support="chariot", face=-1, pose="listen", speech=False)],
     cam=[[0,440,BF-200,3.0,900,"lin"],[0.25,450,BF-210,3.5,900,"whip_in"],[1,450,BF-215,3.7,900,"inout"]], chariot=CH, size="medium",
     fx={"shutter":1.4,"blur_q":1,"spark":flyer([[0,AH(0,-30)],[2.0,AH(0,-34)]],flutter=2,trail=0.1,gkeys=[[0,0.6],[0.5,1.3]])})
# ============ every path good, every path scary -> nothing ============
shot("every path", at("l02",0), "forest_clearing",
     [A(x=540, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.3,0.6,{"nod":-4,"lean":-2},"soft"],["pose",1.4,0.6,{"nod":6,"brow":2.0},"soft"]])],
     cam=[[0,380,FC-80,2.0,1150,"lin"],[1,700,FC-80,2.0,1150,"inout"]],
     fx={"glints":[door(330, on=[0.0,99]), door(750, on=[0.35,99], phase=0.3), door(440, FC-380, size=140, on=[0.7,99], phase=0.6),
                   door(650, FC-400, size=140, on=[1.0,99], phase=0.8)]}, size="full")
shot("fear", at("l02",8), "forest_clearing",
     [A(x=540, pose="stand", speech=False, adjust=TENSE, actions=[["pose",0.3,0.4,{"brow":3.0,"eye":1.0}],*BLINK(0.75)])],
     cam=[[0,548,FC-HEAD+4,6.2,820,"lin"],[1,548,FC-HEAD+4,5.6,820,"out"]], size="close",
     fx={"glints":[door(470, FC-300, size=40, mult=1, base=0.35, at=[0.2]), door(625, FC-330, size=34, mult=1, base=0.3, phase=0.5)]})
shot("choose nothing", at("l02",11), "forest_clearing",
     [A(x=540, pose="stand", speech=False, adjust=TENSE, actions=[["pose",0.1,1.2,dict(SAD, arm_near=[16,20], hn=0),"soft"]])],
     cam=[[0,540,FC,1.35,FEET,"lin"],[1,540,FC,1.5,FEET-40,"inout"]],
     fx={"glints":[door(DL, on=[0,1.3]), door(DR, on=[0,1.0], phase=0.4), door(540, FC-420, size=150, on=[0,0.7])]})
# ============ Arjuna asks (3.2) ============
shot("spinning", at("l03",0), "battlefield",
     [A(x=420, pose="stand", adjust=dict(WORRY, brow=2.0), actions=[["pose",0.3,0.6,{"arm_near":[150,155],"hn":4,"nod":12,"brow":3.0},"soft"]]),
      K(x=660, support="chariot", face=-1, pose="listen", speech=False)],
     cam=[[0,560,BF-140,2.4,1000,"lin"],[1,540,BF-150,2.6,1000,"inout"]], chariot=CH, size="medium",
     fx={"spark":flyer([[0,AC(-60,-20)],[0.5,AC(60,-30),{"arc":40,"flutter":9}],[1.0,AC(-60,-20),{"arc":40,"flutter":9}],[1.5,AC(60,-30),{"arc":40}],[2.0,AC(-60,-20),{"arc":40}]],flutter=9,trail=0.5)},
     after=[["dust",1.3,7,30]])
shot("my mind", at("l03",6), "battlefield",
     [A(x=420, pose="stand", adjust=TENSE, actions=[["pose",0.2,0.6,{"nod":4,"eye":1.0}],*BLINK(1.2)])],
     cam=[[0,430,BF-HEAD+4,5.6,820,"lin"],[1,428,BF-HEAD+4,6.3,820,"inout"]], size="close",
     fx={"spark":flyer([[0,AC(-70,10)],[0.6,AC(70,0),{"arc":60}],[1.2,AC(-70,10),{"arc":60}],[1.8,AC(70,0),{"arc":60}]],flutter=8,trail=0.5,size=22)})
shot("for certain", at("l03",11), "battlefield",
     [A(x=360, pose="stand", adjust=dict(WORRY, brow=2.0), actions=[["walk",0.0,0.9,{"from":360,"to":470}],["pose",0.95,0.5,{"arm_near":[70,60],"hn":1},"soft"]]),
      K(x=690, support="chariot", face=-1, pose="listen", speech=False)],
     cam=[[0,420,BF,1.6,FEET,"lin"],[1,560,BF,1.8,FEET,"inout"]], chariot=CH, size="full",
     fx={"spark":flyer([[0,AC(20,-40)],[2.0,AC(20,-40)]],flutter=3,trail=0.2,gkeys=[[0,0.5],[1.0,1.0]]),"glints":[crown("krishna", color=COOL, size=100)]},
     after=[["dust",1.3,9,36]])
shot("do me good", at("l03",17), "battlefield",
     [K(x=660, support="chariot", face=-1, pose="listen", speech=False, actions=[["pose",0.2,0.8,{"smile":0.8,"nod":6},"soft"],*BLINK(1.1)])],
     cam=[[0,652,BF-50-HEAD+4,5.0,800,"lin"],[1,650,BF-50-HEAD+4,5.6,800,"inout"]], chariot=CH, size="close",
     fx={"glints":[crown("krishna", color=COOL, size=120, base=0.2, at=[0.5])]})
# ============ Krishna: do your work; action beats inaction (3.8) ============
shot("your work", at("l04",0), "dwaraka",
     [K(x=540, pose="stand", actions=[["right_hand",0.15,0.6,{},"big"],["pose",0.9,0.5,{"smile":0.7,"nod":4}]])],
     cam=[[0,540,DW-170,1.9,980,"lin"],[1,560,DW-200,2.4,900,"inout"]], size="medium",
     fx={"spark":flyer([[0,230,1150],[0.8,KH(),{"ease":"out","arc":50,"flutter":3}],[2.0,KH(30,-46),{"flutter":1.2}]],gkeys=[[0,0.6],[0.8,1.3]]),
         "glints":[crown("krishna", color=COOL, phase=0.1)]}, after=[["bloom",0.6,1.0,540,1150,460,0.16]])
shot("doing", at("l04",5), "dwaraka",
     [K(x=560, pose="stand", actions=[["pose",0.1,0.6,{"smile":0.9,"nod":-3},"soft"],*BLINK(1.0)])],
     cam=[[0,568,DW-HEAD+4,5.2,820,"lin"],[1,566,DW-HEAD+4,5.9,820,"inout"]], size="close",
     fx={"glints":[crown("krishna", color=COOL, size=120, base=0.22, at=[0.4])]})
shot("better", at("l04",7), "cosmic",
     [K(x=540, pose="stand", adjust={"arm_near":[60,40],"hn":1}, actions=[["open_palms",0.2,0.8,{},"soft"],["pose",1.2,0.6,{"nod":-5,"smile":0.6},"soft"]])],
     cam=[[0,540,CO,1.15,FEET+120,"lin"],[1,540,CO,1.35,FEET+120,"inout"]],
     fx={"spark":flyer([[0,820,1000],[1.3,620,900,{"arc":40,"flutter":4}]],flutter=4)}, after=[["bloom",0.0,1.4,540,1000,520,0.18]])
shot("krishna laughs", at("l05",0,0.9), "battlefield",
     [K(x=660, support="chariot", face=-1, pose="listen", actions=[["pose",0.1,0.8,{"smile":1.0,"nod":-4},"soft"],*BLINK(1.0),["pose",1.4,0.5,{"nod":6}]])],
     cam=[[0,600,BF-120,2.5,1000,"lin"],[1,630,BF-120,2.8,1000,"out"]], chariot=CH, size="medium",
     fx={"glints":[crown("krishna", color=COOL, size=110, base=0.2, at=[0.4, 1.6])]})
shot("your body", at("l05",5), "battlefield",
     [A(x=420, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.2,0.7,{"arm_near":[110,70],"hn":1,"nod":10,"brow":1.0},"soft"],["pose",1.2,0.6,{"smile":0.4,"brow":0.0},"soft"]])],
     cam=[[0,425,BF-170,3.6,980,"lin"],[1,425,BF-175,3.3,980,"inout"]], size="medium",
     fx={"spark":still({"who":"arjuna","joint":"heart","dy":-6}, size=24, gkeys=[[0,0.4],[1.3,1.2]])})
# ============ meaning: thinking forever is a decision too ============
shot("thinking forever", at("l06",0), "forest_clearing",
     [A(x=540, pose="stand", speech=False, adjust=SAD, actions=[["pose",0.6,0.8,{"nod":4,"arm_near":[24,30]},"soft"],["pose",1.5,0.7,{"nod":14},"soft"]])],
     cam=[[0,420,FC-150,2.3,1080,"lin"],[1,600,FC-150,2.3,1080,"inout"]],
     fx={"glints":[door(330, phase=0.2), door(750, phase=0.6), door(440, FC-390, size=140, phase=0.4), door(650, FC-400, size=140)]}, size="medium")
shot("most expensive", at("l06",8), "forest_clearing",
     [A(x=540, pose="stand", speech=False, adjust=SAD, actions=[["pose",0.1,0.6,{"smile":0.6,"brow":0.6,"nod":2},"soft"],*BLINK(0.9)])],
     cam=[[0,548,FC-HEAD+4,5.6,820,"lin"],[1,548,FC-HEAD+4,6.3,820,"inout"]], size="close",
     fx={"glints":[door(470, FC-300, size=40, mult=1, base=0.35, at=[0.6])]})
# ============ one step: the doors fold into one lit path ============
shot("pick one", at("l07",0), "forest_clearing",
     [A(x=540, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.3,0.6,dict(CALM, nod=-4, brow=0.0),"soft"],["pose",0.9,0.4,{"arm_near":[30,90],"hn":1},"soft"]])],
     cam=[[0,540,FC-60,1.9,1250,"lin"],[0.3,540,FC-60,2.2,1250,"whip_in"],[1,540,FC-60,2.35,1250,"inout"]],
     fx={"blur_q":1,"glints":[door(330), door(750, phase=0.3), door(440, FC-390, size=140, phase=0.6), door(650, FC-400, size=140, at=[1.0], phase=0.1)]}, size="full")
shot("one step", at("l07",4), "forest_clearing",
     [A(x=460, pose="stand", speech=False, adjust=dict(CALM, nod=-2), actions=[["walk",0.1,0.7,{"from":460,"to":540}],["pose",0.85,0.5,{"smile":1.0},"soft"]])],
     cam=[[0,560,FC,1.3,FEET,"lin"],[1,580,FC,1.45,FEET,"inout"]],
     fx={"glints":[door(250, on=[0,0.6]), door(860, on=[0,0.6]), door(420, FC-400, size=140, on=[0,0.45]), door(700, FC-400, size=140, on=[0,0.45])]
                  + path_glints(620, 1000, 6, 0.7, 0.13),
         "spark":flyer([[0,700,1050],[0.7,620,FC-10,{"ease":"in","arc":40,"flutter":2}],[1.5,1000,FC-10,{"ease":"out","flutter":2}]],trail=0.6,gkeys=[[0,0.4],[0.7,1.4]])},
     after=[["bloom",0.6,1.0,700,1400,420,0.2]])
shot("path clear", at("l07",8), "forest_clearing",
     [A(x=360, pose="stand", speech=False, adjust=dict(CALM, smile=1.0), actions=[["walk",0.0,1.8,{"from":360,"to":620}]])],
     cam=[[0,420,FC-120,2.6,1080,"lin"],[1,640,FC-120,2.6,1080,"inout"]], size="medium",
     fx={"glints":path_glints(300, 900, 7, 0.0, 0.0),
         "spark":still(AC(), gkeys=[[0,1.0]])})
shot("not thinking", at("l07",14), "forest_clearing",
     [A(x=540, pose="stand", speech=False, adjust=dict(HAPPY), actions=[["pose",0.1,0.5,{"nod":-5}],*BLINK(0.6)])],
     cam=[[0,546,FC-HEAD+4,6.4,820,"lin"],[1,547,FC-HEAD+4,5.8,820,"out"]], size="close",
     fx={"glints":[{"world":[625,FC-300],"size":120,"base":0.25,"peak":0.25,"period":1.8,"color":WARM}]})
# ============ verse card + loop ============
shot("card a", at("l08",0), "cosmic",
     [K(x=540, pose="stand", speech=False, actions=[["namaste",0.4,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,FEET+170,"lin"],[1,540,CO,1.62,FEET+170,"inout"]], verse_card="l08",
     fx={"spark":still((540, 1180), size=30)}, after=[["bloom",0.0,3.2,540,1100,520,0.2]])
shot("card b", at("l08",5), "forest_clearing",
     [A(x=540, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.4,0.5,{"nod":-4}],["pose",1.6,0.5,{"nod":8,"brow":2.0},"soft"]])],
     cam=[[0,540,FC-150,2.7,1060,"lin"],[1,540,FC-150,2.45,1060,"inout"]], verse_card="l08", size="medium",
     fx={"glints":[door(DL+80), door(DR-80, phase=0.5), door(540, FC-420, size=140, phase=0.3)]})
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,540,FC,1.55,FEET,"lin"],[0.9,540,FC,1.55,FEET,"inout"],[1,540,FC,1.55,FEET,"lin"]], "glints":[door(DL), door(DR, phase=0.5)]}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
