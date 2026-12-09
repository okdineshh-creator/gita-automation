#!/usr/bin/env python3
"""Short s037 (ENGLISH): Sunday ten p.m., and you already dread Monday? -> Gita 2.56 (not shaken amid pains, no craving amid
pleasures, free from passion, fear and anger: a sage of steady mind).
Idea-object: PULSE-RINGS of rose light beating out from under Arjuna's hand on his chest (core + 3 staggered halos at the
"heart" joint). Fast and jagged (period 0.42 s) in the hook; slower with each of Krishna's phrases; on "steady" ONE wide, slow
ring blooms out. Krishna's three named things are three small lights that go out on "passion", "fear", "anger".
Sets: seaside_army (night camp by the sea, opening + loop), bedchamber, gold_army, cosmic. Arjuna looks screen-right (the dark
horizon). The Monday meeting is the narrator's picture; 2.56 describes the sage and is offered as a direction."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s037"
FEET = 1425; HEAD = 262
SEA, BED, GA, CO = 1460, 1470, 1470, 1450            # floors: seaside_army bedchamber gold_army cosmic
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
def rel(cl, cw, line, word, lead=0.06): return round(W[line][word] - (W[cl][cw] - lead), 2)
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
G = lambda who, **k: {"character":who,"scale":2.0,"speech":False, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
DREAD = {"brow":2.2,"smile":-0.5,"nod":4,"lean":3}; EASE = {"smile":0.6,"nod":-2,"brow":0.0}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
CHEST = {"arm_near":[-10,150],"hn":1}                 # flat hand pressed on the chest
DOWN = {"arm_near":[6,10],"hn":1}                    # hand lowered to the side
KOPEN = {"arm_near":[60,40],"hn":1}                  # Krishna's open hand, explaining
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
PULSE = (1.0, 0.58, 0.50); CALMC = (1.0, 0.86, 0.72); GOLD = (1.0, 0.80, 0.42); COOL = (0.80, 0.93, 1.0); MOON = (0.78, 0.86, 1.0)
def rings(per, size=60, gain=1.7, boost=1.7, col=PULSE, who="arjuna", world=None, dx=6, dy=-4, at_=(), on=None, spread=1.0):
    """the pulse-rings: a beating core at the chest + three halos that beat a little later and wider (reads as rings
    travelling outward). per = beat period: 0.42 jagged dread ... 2.6 one slow breath."""
    src = {"world":list(world)} if world else {"who":who,"joint":"heart","dx":dx,"dy":dy}
    out = [dict(src, size=round(size*boost), base=0.7, peak=1.1, period=per, color=col, gain=gain*1.6)]
    for i, m in enumerate((2.0, 3.2, 4.6)):
        out.append(dict(src, size=round(size*m*spread*boost), base=0.16, peak=0.75/(i+1), period=per, phase=-0.07*(i+1), color=col, gain=1.4))
    for g in out:
        if at_: g["at"] = list(at_); g["flash"] = 0.9
        if on: g["on"] = list(on)
    return out
def crown(who, **k): return dict({"who":who,"joint":"crown","size":100,"base":0.16,"peak":0.6,"period":2.6,"color":COOL}, **k)
def fires(xs, y, size=70, base=0.22, **k):
    """distant camp fires / army lights, about half of the rings' brightness"""
    return [dict({"world":[x, y + (i % 3)*14],"size":size,"base":base,"peak":0.12,"period":3.2,"phase":i*0.31,"color":GOLD}, **k) for i, x in enumerate(xs)]
def moon(x, y, size=150, **k): return dict({"world":[x, y],"size":size,"base":0.20,"peak":0.06,"period":5.0,"color":MOON}, **k)

# ============ HOOK (seaside_army, night camp): hand on chest, fast jagged rings, eyes on the dark horizon ============
OPEN_CAST = lambda: [A(x=470, pose="stand", speech=False, adjust=dict(DREAD, **CHEST), actions=[["pose",0.5,0.6,{"brow":2.6,"nod":2},"soft"]] + BLINK(1.4))]
OPEN_CAM = [[0,500,SEA-205,3.4,900,"lin"],[1,505,SEA-205,3.65,900,"inout"]]
OPEN_FX = lambda: {"glints":rings(0.42, 70, 1.9) + fires([700, 790, 880], SEA - 120, 60, base=0.16)}
shot("racing", 0, "seaside_army", OPEN_CAST(), cam=OPEN_CAM, fx=OPEN_FX(), size="medium")
shot("already", at("l01",3), "seaside_army",
     [A(x=470, pose="stand", speech=False, adjust=dict(DREAD, **CHEST), actions=BLINK(0.5) + [["pose",0.7,0.4,{"brow":3.0,"nod":0},"soft"]])],
     cam=[[0,484,SEA-HEAD+6,6.2,820,"lin"],[1,484,SEA-HEAD+6,5.8,820,"out"]],
     fx={"glints":rings(0.42, 40, 1.5, dy=-30, spread=1.3)}, size="closeup")
shot("horizon", at("l01",6), "seaside_army",
     [A(x=380, pose="stand", speech=False, adjust=dict(DREAD, **CHEST))],
     cam=[[0,420,SEA,2.6,1560,"lin"],[1,440,SEA-10,2.75,1560,"inout"]],
     fx={"glints":rings(0.42, 80, 2.0, spread=1.4) + fires([640, 720, 800, 880], SEA - 100, 50, base=0.14) + [moon(760, SEA - 520, 120)]}, size="wide")
# ============ the weekend isn't over; your chest is already in tomorrow's meeting ============
shot("weekend", at("l02",0), "bedchamber",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=dict(SAD, **CHEST), actions=[["pose",0.4,0.8,{"nod":16,"brow":-1.2},"soft"]] + BLINK(1.6))],
     cam=[[0,560,BED,2.3,1560,"lin"],[1,580,BED-10,2.45,1560,"inout"]],
     fx={"glints":rings(0.5, 70, 1.8, dx=-6, spread=1.2) + [moon(380, BED - 380, 110)]}, size="full")
shot("your chest", at("l02",5), "bedchamber",
     [A(x=560, face=-1, pose="stand", speech=False, adjust=dict(TENSE, **CHEST))],
     cam=[[0,548,BED-232,6.4,960,"lin"],[1,546,BED-232,6.9,960,"inout"]],
     fx={"glints":rings(0.42, 54, 1.8, dx=-6)}, size="insert")
shot("meeting", at("l02",9), "gold_army",
     [A(x=360, pose="stand", speech=False, adjust=dict(TENSE, **CHEST), actions=[["pose",0.3,0.5,{"lean":7,"nod":12},"soft"]]),
      G("drona", x=580, face=-1, pose="stand", adjust={"brow":1.6}), G("duryodhana", x=700, face=-1, pose="stand", adjust={"brow":1.2})],
     cam=[[0,470,GA-180,2.9,1100,"lin"],[1,480,GA-180,3.1,1100,"inout"]],
     fx={"glints":rings(0.42, 64, 1.9) + fires([600, 690, 860, 940], GA - 330, 50, base=0.14)}, size="medium")
# ============ Krishna named three things; fear is one ============
shot("krishna named", at("l03",0), "seaside_army",
     [K(x=620, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["open_palms",0.3,0.8,{},"soft"]] + BLINK(1.6))],
     cam=[[0,612,SEA-205,2.9,940,"lin"],[1,616,SEA-210,3.15,940,"inout"]],
     fx={"glints":[crown("krishna", at=[0.4])] + fires([380, 450], SEA - 110, 50, base=0.14)}, size="medium")
P3 = [rel("l03",2,"l03",2) + d for d in (0.0, 0.25, 0.5)]
def three(x0, y0, pops, step=70, size=56, offs=(99, 99, 99)):
    """Krishna's three named things (passion, fear, anger): three small embers, all dimmer than the rings"""
    cols = [(1.0, 0.45, 0.35), (0.75, 0.62, 1.0), (1.0, 0.55, 0.20)]
    return [{"world":[x0 + i*step, y0 - (14 if i == 1 else 0)],"size":size,"base":0.6,"peak":0.25,"period":2.0,"phase":i*0.3,
             "color":cols[i],"at":[t],"flash":0.5,"on":[t, o],"gain":2.4} for i, (t, o) in enumerate(zip(pops, offs))]
shot("three things", at("l03",2), "seaside_army",
     [K(x=560, face=-1, pose="stand", speech=False, adjust=dict(CALM, **KOPEN), actions=BLINK(1.5))],
     cam=[[0,548,SEA-HEAD+20,4.6,860,"lin"],[1,548,SEA-HEAD+20,5.0,860,"inout"]],
     fx={"glints":three(380, SEA - 250, P3, step=60, size=95) + [crown("krishna", size=70, base=0.12)]}, size="closeup")
FO = rel("l03",11,"l03",11)
shot("fear is one", at("l03",11), "seaside_army",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=dict(DREAD, **CHEST), actions=[["pose",0.2,0.4,{"brow":3.0,"eye":1.0},"soft"]] + BLINK(0.8))],
     cam=[[0,590,SEA-215,4.4,960,"lin"],[1,590,SEA-215,4.0,960,"out"]],
     fx={"glints":rings(0.42, 56, 1.9, dx=-6, at_=[FO + 0.1])}, size="medium")
# ============ Krishna 2.56a: not shaken amid pains, no craving amid pleasures (rings begin to slow) ============
shot("one whose mind", at("l04",0), "bedchamber",
     [K(x=720, face=-1, pose="stand", actions=[["open_palms",0.2,0.8,{},"soft"]] + BLINK(2.0)),
      A(x=420, pose="stand", speech=False, adjust=dict(WORRY, **CHEST), actions=[["pose",1.2,0.6,{"nod":4,"brow":0.8},"soft"]])],
     cam=[[0,570,BED,2.05,1560,"lin"],[1,570,BED-10,2.15,1560,"inout"]],
     fx={"glints":rings(0.6, 62, 1.8) + [crown("krishna", size=90, base=0.12)]}, size="full")
shot("amid pains", at("l04",6), "bedchamber",
     [A(x=480, pose="stand", speech=False, adjust=dict(WORRY, **CHEST), actions=BLINK(0.6) + [["pose",0.8,0.5,{"nod":6,"brow":0.4},"soft"]])],
     cam=[[0,490,BED-HEAD+30,4.8,880,"lin"],[1,490,BED-HEAD+30,5.2,880,"inout"]],
     fx={"glints":rings(0.75, 48, 1.7)}, size="closeup")
shot("not crave", at("l04",8), "bedchamber",
     [K(x=600, face=-1, pose="stand", adjust=dict(CALM, **KOPEN), actions=BLINK(0.7) + [["pose",0.9,0.5,{"nod":4},"soft"]])],
     cam=[[0,600,BED-HEAD+40,4.2,900,"lin"],[1,604,BED-HEAD+40,4.5,900,"inout"]],
     fx={"glints":[crown("krishna", at=[0.3])] + rings(0.9, 34, 0.9, world=(440, BED - 200))}, size="medium")
shot("pleasures", at("l04",12), "bedchamber",
     [A(x=560, face=-1, pose="stand", speech=False, adjust=dict(CALM, **CHEST))],
     cam=[[0,548,BED-232,6.0,960,"lin"],[1,550,BED-232,6.3,960,"inout"]],
     fx={"glints":rings(1.0, 52, 1.8, dx=-6)}, size="insert")
# ============ 2.56b: passion, fear, anger go out one by one (gold_army), then the sage of steady mind (cosmic) ============
OFF = [rel("l05",0,"l05",w) + 0.15 for w in (2, 3, 5)]
shot("free from", at("l05",0), "gold_army",
     [A(x=380, pose="stand", speech=False, adjust=dict(WORRY, **CHEST), actions=[["pose",OFF[1],0.6,{"nod":2,"brow":0.2,"smile":0.3},"soft"]]),
      K(x=720, face=-1, pose="stand", actions=[["open_palms",0.2,0.8,{},"soft"]])],
     cam=[[0,550,GA-140,2.1,1100,"lin"],[1,550,GA-145,2.2,1100,"inout"]],
     fx={"glints":rings(1.2, 60, 1.8) + three(470, GA - 50, [0.0, 0.0, 0.0], step=90, size=120, offs=OFF) + [crown("krishna", size=80, base=0.12)]}, size="medium")
shot("a sage", at("l05",6), "cosmic",
     [K(x=560, face=-1, pose="stand", actions=[["pose",0.2,0.6,{"smile":0.7,"nod":-2},"soft"]] + BLINK(1.0))],
     cam=[[0,560,CO-200,2.5,960,"lin"],[1,560,CO-200,2.4,960,"out"]],
     fx={"glints":[crown("krishna", at=[0.3])]}, size="medium", after=[["bloom",0.1,1.0,540,1000,500,0.10]])
ST = rel("l05",10,"l05",11)                                             # "steady", shot-relative (BIG MOMENT)
shot("steady mind", at("l05",10), "cosmic",
     [A(x=520, pose="stand", speech=False, adjust=dict(CALM, **CHEST), actions=[["pose",ST,0.7,{"smile":0.9,"nod":-4,"brow":0.0},"soft"]])],
     cam=[[0,520,CO-HEAD+50,3.8,920,"lin"],[1,520,CO-HEAD+50,3.6,920,"out"]],
     fx={"glints":rings(2.6, 60, 1.8, col=CALMC),
         "spark":{"size":34,"color":CALMC,"trail":0.1,"flutter":0.3,"t_in":ST-0.05,"path":[[0,{"who":"arjuna","joint":"heart","dx":6}],[9,{"who":"arjuna","joint":"heart","dx":6}]],
                  "gkeys":[[ST-0.05,0.0],[ST+0.3,2.4],[ST+1.4,1.0]]}},
     size="medium", after=[["bloom",ST,1.8,520,1000,700,0.30]])
# ============ honesty: a direction, not a switch (back at the shore, rings slow) ============
shot("that verse", at("l06",0), "seaside_army",
     [A(x=380, pose="stand", speech=False, adjust=dict(EASE, **CHEST), actions=[["walk",0.0,2.2,{"from":380,"to":500}]])],
     cam=[[0,440,SEA,2.6,1560,"lin"],[1,500,SEA-10,2.7,1560,"inout"]],
     fx={"glints":rings(1.6, 64, 1.9, col=CALMC, spread=1.3) + fires([700, 800, 900], SEA - 110, 50, base=0.14) + [moon(820, SEA - 520, 120)]}, size="full")
shot("a direction", at("l06",5), "seaside_army",
     [A(x=500, face=-1, pose="stand", speech=False, adjust=dict(EASE, **DOWN), actions=BLINK(1.0) + [["pose",1.4,0.5,{"nod":-4},"soft"]])],
     cam=[[0,500,SEA-205,3.2,940,"lin"],[1,496,SEA-205,3.45,940,"inout"]],
     fx={"glints":rings(1.6, 44, 1.6, col=CALMC, dx=-4, dy=6) + fires([300, 380], SEA - 120, 50, base=0.14)}, size="medium")
# ============ my reading: Monday hasn't come; tonight is only tonight ============
shot("my reading", at("l07",0), "bedchamber",
     [A(x=430, pose="stand", speech=False, adjust=dict(CALM, **DOWN), actions=[["pose",0.6,0.5,{"nod":-2},"soft"]] + BLINK(1.8))],
     cam=[[0,520,BED-150,2.6,1040,"lin"],[1,510,BED-150,2.8,1040,"inout"]],
     fx={"glints":rings(1.8, 50, 1.7, col=CALMC) + [moon(680, BED - 380, 120)]}, size="medium")
shot("tonight", at("l07",6), "bedchamber",
     [A(x=560, face=-1, pose="stand", speech=False, adjust=dict(EASE, eye=1.0), actions=BLINK(0.4) + [["pose",0.6,0.6,{"smile":0.8,"nod":-3},"soft"]])],
     cam=[[0,546,BED-HEAD+6,5.6,820,"lin"],[1,546,BED-HEAD+6,6.1,820,"inout"]],
     fx={"glints":rings(1.8, 34, 1.4, col=CALMC, dx=-6, dy=12, spread=1.2)}, size="closeup")
# ============ hand on your chest, one slow breath; fear is the first thing to set down ============
shot("hand on chest", at("l08",0), "gold_army",
     [A(x=540, pose="stand", speech=False, adjust=dict(CALM, **DOWN), actions=[["pose",0.15,0.7,dict(CALM, **CHEST),"soft"]])],
     cam=[[0,540,GA-232,5.6,960,"lin"],[1,540,GA-232,5.9,960,"inout"]],
     fx={"glints":rings(2.2, 52, 1.8, col=CALMC, on=[0.6, 99])}, size="insert")
shot("slow breath", at("l08",4), "seaside_army",
     [A(x=480, pose="stand", speech=False, adjust=dict(CALM, **CHEST), actions=[["pose",0.3,1.2,{"nod":-6,"lean":-2,"smile":0.8},"soft"]])],
     cam=[[0,520,SEA,2.2,1560,"lin"],[1,520,SEA-10,2.05,1560,"out"]],
     fx={"glints":rings(2.6, 70, 1.9, col=CALMC, spread=1.6) + fires([720, 820, 900], SEA - 110, 50, base=0.14) + [moon(800, SEA - 520, 120)]}, size="wide")
shot("set down", at("l09",0), "gold_army",
     [A(x=500, pose="stand", speech=False, adjust=dict(HAPPY, **CHEST), actions=[["pose",0.5,0.7,dict(HAPPY, **DOWN),"soft"]] + BLINK(1.1))],
     cam=[[0,506,GA-HEAD+40,4.4,900,"lin"],[1,506,GA-HEAD+40,4.7,900,"inout"]],
     fx={"glints":rings(2.6, 44, 1.6, col=CALMC)}, size="medium")
# ============ verse card (plain dark, >= 7.5 s) + loop ============
shot("card", at("l09",6,0.3), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,FEET+170,"lin"],[1,540,CO,1.62,FEET+170,"inout"]], verse_card="l10",
     fx={"spark":{"size":22,"color":CALMC,"flutter":2,"trail":0.2,"gain":0.8,"path":[[0,560,1150],[7.5,600,900,{"ease":"inout"}]]}}, after=[["bloom",0.0,3.2,540,1100,520,0.14]])
S.append({"name":"loop","at": round((TL["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,505,SEA-205,3.65,900,"lin"],[0.9,500,SEA-205,3.4,900,"inout"],[1,500,SEA-205,3.4,900,"lin"]],
              "glints":rings(0.42, 70, 1.9) + fires([700, 790, 880], SEA - 120, 60, base=0.16)}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
