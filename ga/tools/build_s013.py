#!/usr/bin/env python3
"""Short s013 shot plan: burnout (4 h sleep, 14 h work) -> Gita 6.16-6.17 (measured food, rest, work, sleep ends sorrow).
Idea-object: the BOWSTRING as a vertical line of light (narrator's picture only; Krishna never speaks of a bowstring).
Too tight = bright cold points that flicker (shaking) and snap; slack = dim warm sagging curve; tuned = steady gold line
with a pluck of light running along it. Voice recorded first; every cut hangs on a real word time."""
import json, sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s013"
FEET = 1425; HEAD = 262
SEA, BED, ASH, COS = 1460, 1470, 1450, 1450          # floors: seaside_army, bedchamber, forest_ashram, cosmic
BEDY = 1352                                          # Arjuna's head height on the couch (x=560)
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
TIRED = {"nod":14,"brow":1.2,"lean":3,"eye":0.5}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
GOLD = (1.0, 0.86, 0.50); COOL = (0.80, 0.93, 1.0); ICE = (0.78, 0.90, 1.0); WARM = (1.0, 0.72, 0.34); MOON = (0.75, 0.85, 1.0)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6}, **k)
def string(x, y0, y1, mode, n=11, sag=0, **k):
    """the bowstring of light: a vertical row of points from y0 (top) to y1 (bottom)"""
    out = []
    for i in range(n):
        u = i / (n - 1); px = x + sag * math.sin(math.pi * u); py = y0 + (y1 - y0) * u
        if mode == "tight": g = {"size":48,"base":0.60,"peak":1.0,"period":0.19 + 0.04 * (i % 3),"phase":(i * 0.37) % 1,"color":ICE}
        elif mode == "slack": g = {"size":40,"base":0.28,"peak":0.15,"period":3.3,"phase":u * 0.4,"color":WARM}
        else: g = {"size":44,"base":0.75,"peak":0.35,"period":2.4,"phase":-u * 0.5,"color":GOLD}
        g["world"] = [round(px), round(py)]; g.update(k)
        if "on_step" in g:                                     # points appear one after another (the string being strung)
            a, s_ = g.pop("on_step"); g["on"] = [a + s_ * i, 99]
        out.append(g)
    return out
def pluck(x, y0, y1, dur=1.2, flutter=1.0, **k):
    """a bead of light running down the string and back"""
    d = {"size":22,"flutter":flutter,"orbit":0,"trail":0.3,"color":GOLD,
         "path":[[0,x,y0],[dur*0.5,x,y1,{"ease":"inout"}],[dur,x,y0,{"ease":"inout"}],[dur*1.5,x,y1,{"ease":"inout"}],[dur*2,x,y0,{"ease":"inout"}],[dur*3,x,y1,{"ease":"inout"}]]}
    d.update(k); return d
def lamp(x, y, g=None, **k):
    d = {"shape":"flame","size":24,"flutter":1.2,"orbit":0,"trail":0.06,"color":WARM,"path":[[0,x,y],[30,x,y]]}
    if g: d["gkeys"] = g
    d.update(k); return d
def flyer(path, **k):
    d = {"size":26,"flutter":4,"trail":0.4,"color":GOLD,"path":path}; d.update(k); return d
def moon(size=230, **k): return dict({"world":[0,0],"size":size,"base":0.55,"peak":0.2,"period":5.0,"color":MOON,"bm":"bedchamber"}, **k)
KH = lambda dx=30, dy=-44: {"who":"krishna","joint":"hand","dx":dx,"dy":dy}
AH = lambda dx=0, dy=-18: {"who":"arjuna","joint":"hand","dx":dx,"dy":dy}
STX = 430; ST = ["stool", STX, SEA - 58, 74]; SX = 545      # night camp stool by the sea; the string stands beside him
BST = ["stool", 420, BED - 58, 74]
CAMP = lambda g=None: lamp(330, SEA - 20, g)

# ============ HOOK: nodding off over work, the string too tight ============
shot("nodding", 0, "seaside_army",
     [A(x=STX, support="stool", pose="sit", speech=False, adjust=TIRED,
        actions=[["pose",0.1,0.9,{"nod":24,"eye":0.0,"lean":5},"soft"],["pose",1.3,0.18,{"nod":2,"eye":1.0,"brow":3.0,"lean":0}]])],
     cam=[[0,470,1300,2.3,1010,"lin"],[1,475,1300,2.6,1010,"inout"]],
     fx={"glints":string(SX, 1160, 1400, "tight", gain=1.4)}, before=[ST], size="medium")
shot("jerk awake", at("l01",4), "seaside_army",
     [A(x=STX, support="stool", pose="sit", speech=False, adjust={"nod":2,"brow":3.0,"eye":1.0},
        actions=BLINK(0.5) + [["pose",0.9,0.5,{"nod":10,"brow":1.5,"eye":0.6},"soft"]])],
     cam=[[0,455,1250,4.6,880,"lin"],[1,455,1250,5.1,880,"out"]],
     fx={"glints":string(SX, 1160, 1400, "tight", gain=1.1)}, before=[ST], size="medium")
shot("reach again", at("l01",8), "seaside_army",
     [A(x=STX, support="stool", pose="sit", speech=False, adjust={"nod":8,"brow":1.5,"eye":0.7},
        actions=[["pose",0.1,0.5,{"arm_near":[110,40],"hn":4,"lean":4},"soft"]])],
     cam=[[0,500,1360,1.7,1140,"lin"],[0.3,500,1350,2.1,1110,"whip_in"],[1,500,1350,2.2,1110,"inout"]],
     fx={"blur_q":1,"glints":string(SX, 1160, 1400, "tight"),"spark":pluck(SX, 1170, 1390, 0.35, flutter=12, color=ICE)},
     before=[ST], size="medium")
shot("behind", at("l01",12), "seaside_army",
     [A(x=STX, support="stool", pose="sit", speech=False, adjust=dict(SAD, eye=0.6), actions=[["pose",0.4,0.8,{"nod":18},"soft"]])],
     cam=[[0,500,SEA,1.45,FEET,"lin"],[1,520,SEA,1.2,FEET,"inout"]],
     fx={"spark":CAMP([[0,0.8]]),"glints":string(SX, 1160, 1400, "tight", gain=0.8)}, before=[ST])
shot("plain rule", at("l01",16), "seaside_army",
     [K(x=640, face=-1, pose="stand", speech=False, actions=[["right_hand",0.2,0.6,{},"big"],["pose",1.0,0.5,{"smile":0.9,"nod":4},"soft"]])],
     cam=[[0,630,1265,2.3,960,"lin"],[1,635,1255,2.75,960,"inout"]],
     fx={"spark":flyer([[0,250,1300],[0.8,KH(),{"ease":"out","arc":50,"flutter":2}],[3.0,KH(30,-46),{"flutter":1.0}]],gkeys=[[0,0.6],[0.8,1.2]]),
         "glints":[crown("krishna", color=COOL, at=[0.8])]}, size="medium")
# ============ the picture: too tight ============
shot("you think", at("l02",0), "bedchamber",
     [A(x=420, support="stool", pose="sit", speech=False, adjust={"nod":12,"arm_near":[50,82],"hn":2,"brow":1.5},
        actions=[["pose",0.3,0.6,{"nod":6,"brow":2.2},"soft"]] + BLINK(0.9))],
     cam=[[0,470,1340,2.0,1090,"lin"],[1,480,1340,2.3,1090,"inout"]],
     fx={"spark":lamp(530, BED - 22, [[0,1.0]]),"glints":[moon()] + string(600, 1180, 1410, "tight", gain=0.7)},
     before=[BST], size="medium")
shot("tighten", at("l02",3), "bedchamber",
     [A(x=480, pose="stand", adjust={"brow":2.5,"smile":-0.3,"hn":0,"arm_near":[30,40]},
        actions=[["pose",0.3,0.5,{"brow":3.0,"nod":4},"soft"]] + BLINK(1.2))],
     cam=[[0,488,BED-HEAD+4,5.5,820,"lin"],[1,486,BED-HEAD+4,6.1,820,"inout"]],
     fx={"glints":string(552, 1150, 1400, "tight")}, size="medium")
shot("too tight", at("l02",7), "bedchamber",
     [A(x=460, pose="stand", speech=False, adjust=dict(TENSE, eye=1.0),
        actions=[["pose",0.1,0.6,{"arm_near":[86,4],"hn":1,"lean":-3},"soft"],["pose",1.4,0.4,{"brow":3.0,"nod":2}]])],
     cam=[[0,520,1300,2.2,960,"lin"],[1,530,1300,2.55,960,"inout"]],
     fx={"glints":string(600, 1160, 1410, "tight", gain=1.2),"spark":pluck(600, 1170, 1400, 0.3, flutter=10, color=ICE, gkeys=[[0,0.5],[2,1.0]])},
     size="medium")
shot("shakes", at("l02",13), "bedchamber",
     [A(x=460, pose="stand", speech=False, adjust=dict(TENSE, eye=1.0, arm_near=[86,4], hn=1))],
     cam=[[0,585,1290,3.9,960,"lin"],[1,590,1285,4.4,960,"inout"]],
     fx={"glints":string(600, 1160, 1410, "tight", gain=1.4, period=0.14),"spark":pluck(600, 1170, 1400, 0.18, flutter=18, color=ICE)},
     size="medium")
shot("snaps", at("l02",16), "bedchamber",
     [A(x=460, pose="stand", speech=False, adjust=dict(TENSE, eye=1.0),
        actions=[["pose",0.05,0.25,{"lean":-6,"brow":3.0,"arm_near":[40,120],"hn":4},"big"],["pose",0.6,0.5,dict(SAD),"soft"]])],
     cam=[[0,520,BED,1.6,FEET,"lin"],[0.2,520,BED,1.6,FEET,"lin"],[1,500,BED,1.45,FEET,"whip_out"]],
     fx={"blur_q":1,"glints":string(600, 1160, 1410, "tight", gain=1.5, on=[0,0.22]),
         "spark":flyer([[0,600,1280],[0.7,900,1000,{"ease":"out","arc":60,"flutter":10}]],color=ICE,trail=0.5,t_out=0.7)},
     after=[["bloom",0.0,0.4,600,1280,380,0.3]])
# ============ too slack ============
shot("slack", at("l03",0), "forest_ashram",
     [A(x=430, pose="lie", speech=False, adjust={"eye":0.4,"smile":0.3}, actions=[["pose",0.6,0.8,{"eye":0.1},"soft"]])],
     cam=[[0,500,1400,2.4,1160,"lin"],[1,505,1395,2.7,1160,"inout"]],
     fx={"glints":string(600, 1220, 1430, "slack", sag=70)}, size="medium")
shot("arrow drops", at("l03",5), "forest_ashram",
     [A(x=420, pose="stand", speech=False, adjust=dict(SAD, nod=6), actions=[["pose",0.2,0.4,{"arm_near":[70,20],"hn":1}],["pose",0.9,0.6,{"nod":16,"arm_near":[24,30]},"soft"]])],
     cam=[[0,480,1300,2.5,1000,"lin"],[1,500,1310,2.3,1000,"inout"]],
     fx={"spark":flyer([[0,AH(20,-20)],[0.5,600,1230,{"ease":"out","arc":30,"flutter":3}],[1.3,680,ASH-10,{"ease":"in","flutter":2}],[3,680,ASH-10]],gkeys=[[0,1.0],[1.3,0.6],[1.8,0.15]],color=WARM),
         "glints":string(330, 1220, 1430, "slack", sag=-50, gain=0.8)}, size="medium")
shot("hear krishna", at("l03",10), "forest_ashram",
     [K(x=600, face=-1, pose="stand", speech=False, actions=[["open_palms",0.2,0.8,{},"soft"],["pose",1.0,0.5,{"smile":0.8,"nod":-3},"soft"]])],
     cam=[[0,560,ASH,1.3,FEET,"lin"],[1,590,ASH-20,1.6,FEET,"inout"]],
     fx={"glints":[crown("krishna", color=COOL, size=110, at=[0.6])],"spark":flyer([[0,KH(0,-60)],[1.5,KH(0,-80),{"flutter":2}]],flutter=2,gkeys=[[0,0.4],[1.0,1.0]])})
# ============ Krishna: 6.16 ============
shot("arjuna", at("l04",0), "seaside_army",
     [A(x=STX, support="stool", pose="sit", speech=False, adjust=dict(WORRY, eye=1.0), actions=[["pose",0.3,0.5,{"nod":-2},"soft"]]),
      K(x=690, face=-1, pose="stand", actions=[["open_palms",0.1,0.7,{},"soft"]])],
     cam=[[0,560,SEA,1.55,FEET,"lin"],[1,555,SEA-10,1.7,FEET,"inout"]],
     fx={"glints":[crown("krishna", color=COOL, size=100)] + string(SX, 1160, 1400, "tight", gain=0.6),"spark":CAMP([[0,0.8]])}, before=[ST])
shot("eats too much", at("l04",1), "seaside_army",
     [K(x=690, face=-1, pose="stand", actions=[["pose",0.4,0.6,{"smile":0.6,"nod":4},"soft"]] + BLINK(1.6) + [["pose",2.0,0.5,{"nod":-2}]])],
     cam=[[0,682,SEA-HEAD+4,5.3,820,"lin"],[1,680,SEA-HEAD+4,5.9,820,"inout"]],
     fx={"glints":[crown("krishna", color=COOL, size=120, base=0.2, at=[0.5,2.0])]}, size="medium")
shot("not at all", at("l04",10), "seaside_army",
     [A(x=STX, support="stool", pose="sit", speech=False, adjust=dict(WORRY, eye=1.0), actions=[["pose",0.4,0.6,{"nod":12,"brow":2.0},"soft"]] + BLINK(1.3))],
     cam=[[0,480,1310,3.0,1010,"lin"],[1,470,1315,2.75,1010,"inout"]],
     fx={"glints":string(SX, 1160, 1400, "tight", gain=0.8),"spark":pluck(SX, 1170, 1390, 0.5, flutter=6, color=ICE, gkeys=[[0,0.6]])},
     before=[ST], size="medium")
shot("sleeps too much", at("l04",16), "bedchamber",
     [A(x=560, support="couch", pose="lie", speech=False, adjust={"eye":0.0,"smile":0.2})],
     cam=[[0,620,BED,1.5,FEET,"lin"],[1,590,BED-30,1.7,FEET-20,"inout"]],
     fx={"glints":[moon()] + string(760, 1200, 1420, "slack", sag=60)})
shot("always awake", at("l04",21), "bedchamber",
     [A(x=560, support="couch", pose="lie", speech=False, adjust={"eye":1.0,"brow":2.0}, actions=BLINK(0.4) + BLINK(1.1) + [["pose",0.6,0.4,{"arm_near":[150,40]}]])],
     cam=[[0,500,BEDY,3.0,1150,"lin"],[1,490,BEDY,3.4,1150,"inout"]],
     fx={"glints":string(640, 1200, 1400, "tight", gain=1.2)}, size="medium")
# ============ Krishna: 6.17 ============
shot("measured", at("l05",0), "cosmic",
     [K(x=520, pose="stand", actions=[["open_palms",0.2,0.8,{},"soft"],["pose",1.2,0.6,{"smile":0.8,"nod":-4},"soft"]])],
     cam=[[0,540,COS,1.15,FEET+120,"lin"],[1,540,COS,1.35,FEET+120,"inout"]],
     fx={"glints":string(660, 1150, 1420, "tuned", on_step=(0.3, 0.18), gain=1.6, size=60),"spark":pluck(660, 1150, 1420, 1.3, t_in=1.6, size=30)},
     after=[["bloom",0.3,1.6,540,1100,520,0.18]])
shot("work measured", at("l05",6), "seaside_army",
     [A(x=380, pose="stand", speech=False, adjust=CALM, actions=[["walk",0.0,1.2,{"from":380,"to":480}],["pose",1.0,0.5,{"smile":0.9,"nod":-3},"soft"]])],
     cam=[[0,420,SEA,1.65,FEET,"lin"],[1,500,SEA,1.75,FEET,"inout"]],
     fx={"glints":string(620, 1160, 1420, "tuned"),"spark":CAMP([[0,0.9]])},
     after=[["dust",1.3,9,36]])
shot("sleep wake", at("l05",9), "bedchamber",
     [A(x=560, support="couch", pose="lie", speech=False, adjust={"eye":1.0,"smile":0.3}, actions=[["pose",0.4,0.8,{"eye":0.0,"smile":0.8},"soft"]])],
     cam=[[0,520,BEDY,2.3,1200,"lin"],[1,515,BEDY,2.55,1200,"inout"]],
     fx={"glints":[moon(base=0.45)] + string(690, 1200, 1400, "tuned", gain=0.9)}, size="medium")
shot("ends sorrow", at("l05",12), "forest_ashram",
     [K(x=560, pose="stand", actions=[["pose",0.1,0.5,{"smile":1.0,"nod":-3},"soft"]] + BLINK(1.0) + [["pose",1.4,0.5,{"nod":5}]])],
     cam=[[0,552,ASH-HEAD+4,5.0,800,"lin"],[1,550,ASH-HEAD+4,5.8,800,"inout"]],
     fx={"glints":[crown("krishna", color=COOL, size=120, base=0.22, at=[0.3])]}, size="medium",
     after=[["bloom",0.8,1.2,550,1150,420,0.2]])
# ============ what it means for you ============
shot("cutting sleep", at("l06",0), "seaside_army",
     [A(x=440, pose="stand", speech=False, adjust={"brow":1.6,"nod":6}, actions=[["pose",0.5,0.6,{"brow":0.3,"smile":0.6,"nod":-2},"soft"]] + BLINK(1.3))],
     cam=[[0,448,SEA-HEAD+4,5.2,820,"lin"],[1,446,SEA-HEAD+4,5.8,820,"inout"]],
     fx={"glints":string(520, 1140, 1400, "tuned", gain=0.8)}, size="medium")
shot("right tension", at("l06",5), "forest_ashram",
     [A(x=440, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.2,0.6,{"arm_near":[62,112],"hn":1},"soft"],["pose",1.4,0.5,{"smile":1.0,"nod":-4},"soft"]])],
     cam=[[0,480,ASH,1.6,FEET,"lin"],[1,495,ASH-10,1.8,FEET,"inout"]],
     fx={"glints":string(570, 1140, 1420, "tuned", gain=1.1),"spark":pluck(570, 1150, 1410, 0.9)})
shot("straight", at("l06",10), "seaside_army",
     [A(x=360, pose="stand", speech=False, adjust=dict(CALM, brow=0.8), actions=[["pose",0.0,0.3,{"arm_near":[86,4],"hn":1}],["pose",0.5,0.5,{"smile":0.9},"soft"]])],
     cam=[[0,420,SEA,1.7,FEET,"lin"],[0.25,440,SEA,1.6,FEET,"whip_in"],[1,560,SEA,1.4,FEET,"inout"]],
     fx={"blur_q":1,"spark":flyer([[0,AH(30,-20)],[0.35,AH(40,-20)],[1.2,1100,1190,{"ease":"in","flutter":0}],[3,1100,1190]],flutter=0,trail=0.6,size=30),
         "glints":string(330, 1140, 1400, "tuned", gain=0.7)},
     after=[["dust",1.3,11,40]])
# ============ verse card + loop ============
shot("card a", at("l07",0), "cosmic",
     [K(x=540, pose="stand", speech=False, actions=[["namaste",0.4,1.0,{},"soft"]])],
     cam=[[0,540,COS,1.5,FEET+170,"lin"],[1,540,COS,1.62,FEET+170,"inout"]], verse_card="l07",
     fx={"glints":string(540, 1060, 1240, "tuned", gain=0.8)}, after=[["bloom",0.0,3.2,540,1100,520,0.2]])
shot("card b", at("l07",5), "bedchamber",
     [A(x=560, support="couch", pose="lie", speech=False, adjust={"eye":1.0,"smile":0.4}, actions=[["pose",1.0,0.9,{"eye":0.0,"smile":0.7},"soft"]])],
     cam=[[0,600,BED,1.6,FEET,"lin"],[1,585,BED-20,1.75,FEET-10,"inout"]], verse_card="l07",
     fx={"glints":[moon()] + string(760, 1200, 1420, "tuned", gain=0.9)})
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,470,1300,2.0,1010,"lin"],[0.9,470,1300,2.3,1010,"inout"],[1,470,1300,2.3,1010,"lin"]],
              "glints":string(SX, 1160, 1400, "tight", gain=1.4)}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
