#!/usr/bin/env python3
"""Short s018 shot plan: helped everyone, nobody came -> Gita 17.20-17.21 (two ways of giving; only one keeps count).
Idea-object: TALLY-LIGHTS. Each time Arjuna hands his warm flame to someone, one more small gold glint joins a row
floating over his shoulder; the row grows long, heavy and dim. At the end he gives to the dog (who can give nothing
back): no glint is added, and the old row fades out. The people he gives to are unnamed: modern illustration, not a
Mahabharata event. Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s018"
FEET = 1425; HEAD = 262
FA, DW, SE, CO = 1450, 1470, 1450, 1460          # floors: forest_ashram dwaraka seaside_army cosmic
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
def rel(cl, cw, line, word, lead=0.06): return round(W[line][word] - (W[cl][cw] - lead), 2)   # word time inside a shot
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
M1 = lambda **k: {"character":"dhrishtadyumna","scale":2.0,"speech":False, **k}   # unnamed person he helps
M2 = lambda **k: {"character":"sanjaya","scale":2.0,"speech":False, **k}          # unnamed person he helps
DOG = lambda **k: {"character":"dog","scale":2.0,"speech":False, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
GIVE = {"arm_near":[80,26],"hn":1}; DOWN = {"arm_near":[20,24],"hn":1}
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
GOLD = (1.0, 0.90, 0.62); COOL = (0.80, 0.93, 1.0); WARM = (1.0, 0.72, 0.34); DULL = (0.86, 0.66, 0.40); WHITE = (1.0, 0.97, 0.92)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6}, **k)
def flyer(path, **k):
    d = {"shape":"flame","size":30,"flutter":3,"trail":0.35,"color":WARM,"path":path}; d.update(k); return d
def hold(p, **k): return flyer([[0, p], [30, p]], **dict({"flutter":1.5,"trail":0.08}, **k))
AH = lambda dx=18, dy=-16: {"who":"arjuna","joint":"hand","dx":dx,"dy":dy}
KH = lambda dx=30, dy=-44: {"who":"krishna","joint":"hand","dx":dx,"dy":dy}
HEART = lambda who, dx=0, dy=0: {"who":who,"joint":"heart","dx":dx,"dy":dy}
def tally(n, new=None, base=None, size=50, side=-1, off=None, big=1.0):
    """the row of tally-lights over Arjuna's back shoulder. n lit; `new` = shot time when light n+1 pops on;
    off = (t0, dt): lights go out one by one from t0. The row dims as it grows."""
    cnt = n + (1 if new is not None else 0)
    b = base if base is not None else max(0.38, 1.0 - 0.075 * cnt)
    col = tuple(round(g + (d - g) * min(1, cnt / 9), 3) for g, d in zip(GOLD, DULL))
    out = []
    for k in range(cnt):
        g = {"who":"arjuna","joint":"crown","dx":side*(58 + 30*k)*min(big,1.3),"dy":(8 - 3*k)*min(big,1.3),"size":size*big,"base":b,
             "peak":0.25,"period":2.3,"phase":round(k*0.37 % 1, 2),"color":col}
        a = -1.0
        if new is not None and k == n: a = new; g["at"] = [new]; g["flash"] = 0.7
        z = 99 if off is None else round(off[0] + off[1] * (cnt - 1 - k), 2)
        if a > -1 or off is not None: g["on"] = [a, z]
        h = dict(g, size=g["size"]*2.4, base=round(b*0.32,3), peak=0.1, flash=0.3)
        out += [g, h]
    return out
AX = 400

# ============ HOOK: he hands his flame over, the man walks off, a tally-light pops on ============
OPEN_CAST = lambda: [A(x=AX, pose="stand", speech=False, adjust=dict(WORRY, **GIVE), actions=[["pose",0.95,0.4,dict(SAD, **DOWN),"soft"]]),
                     M1(x=575, pose="stand", adjust=HAPPY, actions=[["walk",0.55,1.2,{"from":575,"to":700}]])]
shot("gives", 0, "forest_ashram", OPEN_CAST(),
     cam=[[0,490,FA-150,2.1,1000,"lin"],[1,500,FA-150,2.25,1000,"inout"]], size="medium",
     fx={"spark":flyer([[0,AH()],[0.5,HEART("dhrishtadyumna",-10,0),{"ease":"inout","arc":40,"flutter":3}],[1.5,HEART("dhrishtadyumna",-10,0)]], size=44, gkeys=[[0,1.3]]),
         "glints":tally(3, new=0.5, big=1.2)})
shot("needed", at("l01",3), "forest_ashram",
     [A(x=430, pose="stand", speech=False, adjust=dict(SAD, **DOWN), actions=[["pose",0.3,0.5,dict(WORRY, arm_near=[70,22], hn=1),"soft"],["pose",1.4,0.5,dict(SAD, **DOWN),"soft"]]),
      M1(x=760, pose="stand", adjust=HAPPY, actions=[["walk",0.0,1.6,{"from":760,"to":960}]])],
     cam=[[0,480,FA,1.42,FEET,"lin"],[1,490,FA,1.3,FEET,"out"]],
     fx={"glints":tally(4, big=1.7), "spark":hold(HEART("dhrishtadyumna",-10,0), size=40)})
shot("nobody came", at("l01",8), "forest_ashram",
     [A(x=430, pose="stand", speech=False, adjust=dict(SAD, **DOWN), actions=[["pose",0.2,0.5,{"brow":2.2,"nod":6}],["pose",0.7,0.14,{"eye":0.0}],["pose",0.86,0.16,{"eye":1.0}]])],
     cam=[[0,425,FA-HEAD+4,5.4,800,"lin"],[1,425,FA-HEAD+4,6.0,800,"inout"]], size="medium",
     fx={"glints":tally(4, size=18)})
# ============ Krishna named two ways ============
shot("two ways", at("l01",11), "dwaraka",
     [K(x=560, pose="stand", speech=False, actions=[["right_hand",0.2,0.6,{},"big"],["pose",1.0,0.5,{"smile":0.8,"nod":4}],["pose",1.8,0.14,{"eye":0.0}],["pose",1.96,0.16,{"eye":1.0}]])],
     cam=[[0,575,DW-200,2.4,900,"lin"],[1,580,DW-215,2.85,900,"inout"]], size="medium",
     fx={"spark":flyer([[0,760,1100],[0.6,KH(),{"ease":"out","arc":30,"flutter":2}],[2.8,KH(30,-46),{"flutter":1.0}]], gkeys=[[0,0.7],[0.6,1.2]]),
         "glints":[crown("krishna", color=COOL, at=[0.7])]}, after=[["bloom",0.6,1.2,580,1050,420,0.2]])
shot("keeps count", at("l01",19), "forest_ashram",
     [A(x=500, pose="stand", speech=False, adjust=dict(TENSE, eye=1.0, **DOWN), actions=[["pose",0.4,0.6,{"nod":-6,"brow":2.0},"soft"],["pose",1.8,0.14,{"eye":0.0}],["pose",1.96,0.16,{"eye":1.0}]])],
     cam=[[0,360,FA-250,2.9,900,"lin"],[1,425,FA-255,3.1,900,"inout"]], size="medium",
     fx={"glints":[dict(g, at=[0.35 + 0.35*(k//2)], flash=0.5) for k, g in enumerate(tally(5))]})
# ============ with every favour, one more tally ============
shot("every favour", at("l02",0), "dwaraka",
     [A(x=380, pose="stand", speech=False, adjust=dict(CALM, **GIVE), actions=[["pose",0.9,0.5,dict(WORRY, **DOWN),"soft"]]),
      M2(x=560, pose="stand", adjust=HAPPY, actions=[["walk",0.7,0.9,{"from":560,"to":660}]])],
     cam=[[0,470,DW,1.55,FEET,"lin"],[1,490,DW,1.45,FEET,"out"]],
     fx={"spark":flyer([[0,AH()],[0.45,HEART("sanjaya",-10,0),{"ease":"inout","arc":40}],[2,HEART("sanjaya",-10,0)]], size=36),
         "glints":tally(5, new=0.45, big=1.5)})
shot("tally added", at("l02",3), "dwaraka",
     [A(x=450, pose="stand", speech=False, adjust=dict(WORRY, **DOWN), actions=[["pose",rel("l02",3,"l02",6)-0.1,0.5,{"nod":-8,"brow":1.6},"soft"],["pose",1.8,0.6,{"nod":10},"soft"]])],
     cam=[[0,400,DW-235,3.1,940,"lin"],[1,395,DW-240,3.45,940,"inout"]], size="medium",
     fx={"glints":tally(6, new=rel("l02",3,"l02",6))})
# ============ honesty line: the verse is about alms ============
shot("alms", at("l03",0), "cosmic",
     [K(x=540, pose="stand", speech=False, actions=[["open_palms",0.2,0.8,{},"soft"],["pose",1.2,0.5,{"nod":-4,"smile":0.6}]])],
     cam=[[0,540,CO,1.5,FEET+60,"lin"],[1,540,CO,1.7,FEET+60,"inout"]],
     fx={"spark":flyer([[0,540,1300],[1.0,540,1240,{"ease":"out"}],[3.0,540,1120,{"ease":"inout"}]], size=34, flutter=2, trail=0.1, gkeys=[[0,0.6],[1.0,1.3]]),
         "glints":[crown("krishna", color=COOL, at=[0.5])]}, after=[["bloom",0.0,1.4,540,1000,520,0.18]])
shot("help and time", at("l03",7), "seaside_army",
     [A(x=360, pose="stand", speech=False, adjust=dict(CALM, **GIVE), actions=[["pose",1.1,0.5,dict(WORRY, **DOWN),"soft"]]),
      M1(x=540, pose="stand", adjust=HAPPY, actions=[["walk",0.9,1.8,{"from":540,"to":760}]])],
     cam=[[0,410,SE,1.5,FEET,"lin"],[1,520,SE,1.42,FEET,"inout"]],
     fx={"spark":flyer([[0,AH()],[0.6,HEART("dhrishtadyumna",-10,0),{"ease":"inout","arc":40}],[3.5,HEART("dhrishtadyumna",-10,0)]], size=36),
         "glints":tally(7, new=0.6, big=1.5)})
# ============ Krishna 17.20: the pure gift ============
shot("a gift given", at("l04",0), "seaside_army",
     [K(x=540, face=-1, pose="stand", actions=[["right_hand",0.15,0.6,{},"big"],["pose",1.0,0.5,{"smile":0.7,"nod":4}]])],
     cam=[[0,520,SE-200,2.5,900,"lin"],[1,515,SE-212,2.9,900,"inout"]], size="medium",
     fx={"spark":flyer([[0,KH(-30,-44)],[2.6,KH(-30,-48)]], size=32, flutter=1.2, trail=0.1, gkeys=[[0,0.8],[0.8,1.3]]),
         "glints":[crown("krishna", color=COOL, at=[0.6])]})
shot("right place", at("l04",6), "dwaraka",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["open_palms",0.2,0.8,{},"soft"],["pose",1.2,0.5,{"smile":0.9,"nod":-4},"soft"]])],
     cam=[[0,540,DW,1.8,FEET,"lin"],[1,540,DW,1.6,FEET,"out"]],
     fx={"spark":flyer([[0,HEART("arjuna",0,-10)],[1.0,HEART("arjuna",0,-60),{"ease":"out"}],[2.0,HEART("arjuna",0,-70)]], size=40, flutter=2, trail=0.1, gkeys=[[0,0.9],[1.0,1.4]])},
     after=[["bloom",0.6,1.2,540,1150,420,0.18]])
shot("worthy", at("l04",10), "forest_ashram",
     [K(x=560, pose="stand", actions=[["pose",0.1,0.6,{"smile":0.9,"nod":4},"soft"],["pose",1.0,0.14,{"eye":0.0}],["pose",1.16,0.16,{"eye":1.0}]])],
     cam=[[0,566,FA-HEAD+4,5.2,800,"lin"],[1,566,FA-HEAD+4,5.9,800,"inout"]], size="medium",
     fx={"glints":[crown("krishna", color=COOL, size=120, base=0.22, at=[0.4])]})
# ============ to one who gives nothing back: pure ============
shot("nothing back", at("l05",0), "seaside_army",
     [A(x=560, face=-1, pose="stand", speech=False, adjust=dict(WORRY, **DOWN), actions=[["pose",0.4,0.8,{"nod":2,"brow":0.4,"smile":0.3},"soft"],["pose",2.0,0.14,{"eye":0.0}],["pose",2.16,0.16,{"eye":1.0}]])],
     cam=[[0,640,SE-170,2.7,980,"lin"],[1,590,SE-175,2.85,980,"inout"]], size="medium",
     fx={"glints":tally(7, side=1, base=0.5), "spark":hold(HEART("arjuna",0,-6), size=30, gkeys=[[0,0.6],[1.5,1.2]])})
shot("pure", at("l05",7), "cosmic",
     [K(x=540, pose="stand", speech=False, adjust={"arm_near":[60,40],"hn":1}, actions=[["pose",0.2,0.8,{"nod":-6,"smile":0.8},"soft"]])],
     cam=[[0,540,CO-120,1.6,1060,"lin"],[1,540,CO-120,1.8,1060,"inout"]],
     fx={"spark":flyer([[0,820,1000],[1.2,KH(10,-50),{"ease":"out","arc":40,"flutter":3}],[2.0,KH(10,-56)]], size=34, gkeys=[[0,0.8],[1.2,1.4]]),
         "glints":[crown("krishna", color=COOL, at=[1.1])]}, after=[["bloom",1.0,1.0,540,1050,460,0.22]])
# ============ Krishna 17.21: giving that hopes for a return ============
shot("hoping", at("l06",0), "dwaraka",
     [A(x=430, pose="stand", speech=False, adjust=dict(WORRY, **GIVE), actions=[["pose",0.5,0.5,{"nod":-6,"brow":2.0},"soft"]]),
      M2(x=610, pose="stand", adjust=HAPPY, actions=[["walk",1.0,1.0,{"from":610,"to":720}]])],
     cam=[[0,540,DW-170,2.0,1000,"lin"],[0.25,530,DW-170,2.4,1000,"whip_in"],[1,525,DW-170,2.5,1000,"inout"]], size="medium",
     fx={"blur_q":1,"spark":flyer([[0,AH()],[0.8,HEART("sanjaya",-10,0),{"ease":"inout","arc":40}],[2.5,HEART("sanjaya",-10,0)]], size=34),
         "glints":tally(7, new=0.8)})
shot("eyeing", at("l06",6), "seaside_army",
     [A(x=440, pose="stand", speech=False, adjust=dict(WORRY, **DOWN), actions=[["pose",0.2,0.4,{"nod":-8,"brow":2.4}],["pose",0.9,0.14,{"eye":0.0}],["pose",1.06,0.16,{"eye":1.0}],["pose",1.2,0.3,{"nod":4}]])],
     cam=[[0,432,SE-HEAD+4,6.2,820,"lin"],[1,432,SE-HEAD+4,5.6,820,"out"]], size="medium",
     fx={"glints":tally(8, size=18)})
shot("grudgingly", at("l06",10), "forest_ashram",
     [A(x=620, face=-1, pose="stand", speech=False, adjust=dict(TENSE, eye=1.0, arm_near=[50,40], hn=1), actions=[["pose",0.6,0.4,{"nod":12,"brow":2.5},"soft"]]),
      M1(x=440, face=-1, pose="stand", adjust=CALM, actions=[["walk",0.9,1.0,{"from":440,"to":330}]])],
     cam=[[0,560,FA,1.55,FEET,"lin"],[1,500,FA,1.5,FEET,"inout"]],
     fx={"spark":flyer([[0,AH(-18,-16)],[0.7,HEART("dhrishtadyumna",10,0),{"ease":"inout","arc":20}],[2.2,HEART("dhrishtadyumna",10,0)]], size=26, gkeys=[[0,0.5]]),
         "glints":tally(8, new=0.7, side=1, big=1.5)})
shot("of passion", at("l06",15), "dwaraka",
     [K(x=600, face=-1, pose="stand", actions=[["pose",0.1,0.5,{"nod":6,"smile":0.4}],["pose",0.9,0.14,{"eye":0.0}],["pose",1.06,0.16,{"eye":1.0}]])],
     cam=[[0,590,DW-190,3.0,940,"lin"],[1,588,DW-196,3.35,940,"inout"]], size="medium",
     fx={"glints":[crown("krishna", color=COOL, at=[0.3])], "spark":hold(KH(-20,-30), size=24, color=GOLD)})
# ============ counting turns every favour into a loan ============
shot("loan wide", at("l07",0), "forest_ashram",
     [A(x=540, pose="stand", speech=False, adjust=dict(SAD, **DOWN), actions=[["pose",0.3,1.2,{"lean":7,"nod":18},"soft"]])],
     cam=[[0,540,FA,1.5,FEET,"lin"],[1,540,FA,1.38,FEET,"out"]],
     fx={"glints":tally(9, big=1.9, base=0.45)})
shot("into a loan", at("l07",3), "seaside_army",
     [A(x=470, pose="stand", speech=False, adjust=dict(SAD, lean=6, **DOWN), actions=[["pose",0.4,1.0,{"nod":20,"lean":8,"brow":2.0},"soft"]])],
     cam=[[0,420,SE-220,2.6,960,"lin"],[1,425,SE-230,3.0,960,"inout"]], size="medium",
     fx={"glints":tally(9, base=0.4)})
# ============ don't stop giving; stop counting ============
shot("dog", at("l08",0), "forest_ashram",
     [A(x=430, pose="stand", speech=False, adjust=dict(CALM, **DOWN), actions=[["kneel",0.1,0.8,{},"soft"],["pose",0.9,0.4,dict(HAPPY, arm_near=[70,30], hn=1),"soft"]]),
      DOG(x=600, face=-1)],
     cam=[[0,500,FA,1.6,FEET,"lin"],[1,505,FA-40,1.85,FEET,"inout"]],
     fx={"spark":flyer([[0,AH()],[1.0,AH()],[1.4,600,1400,{"ease":"inout","arc":30}],[2,600,1400]], size=34),
         "glints":tally(9, base=0.4, big=1.3)})
shot("stop counting", at("l08",3), "forest_ashram",
     [A(x=480, pose="stand", speech=False, adjust=dict(HAPPY, **DOWN), actions=[["pose",0.3,0.8,{"nod":-6,"smile":1.0},"soft"]])],
     cam=[[0,420,FA-250,2.7,900,"lin"],[1,430,FA-260,3.0,900,"inout"]], size="medium",
     fx={"glints":tally(9, base=0.42, off=(0.25, 0.12)), "spark":hold(HEART("arjuna",0,-6), size=28, gkeys=[[0,0.8],[1.0,1.3]])})
# ============ verse card (one dark shot) + loop ============
shot("card", at("l09",0,0.66), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,FEET+170,"lin"],[1,540,CO,1.62,FEET+170,"inout"]], verse_card="l09",
     fx={"spark":flyer([[0,560,1150],[7.5,600,900,{"ease":"inout"}]], size=26, flutter=2, trail=0.2)}, after=[["bloom",0.0,3.2,540,1100,520,0.16]])
S.append({"name":"loop","at": round((TL["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,505,FA-150,2.3,1000,"lin"],[0.9,490,FA-150,2.1,1000,"inout"],[1,490,FA-150,2.1,1000,"lin"]],
              "spark":hold(AH(), size=44, gkeys=[[0,1.3]]), "glints":tally(3, big=1.2)}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
