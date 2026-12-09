#!/usr/bin/env python3
"""Short s033 (first ENGLISH Short) shot plan: only Rs 500 in the envelope, so you skipped the wedding? -> Gita 9.26
(a leaf, a flower, a fruit, water, offered with devotion: that I accept).
Idea-object: a small LEAF OF GREEN LIGHT in Arjuna's palm (emerald-lime, the only green in the film). The guests carry
big gold lights (dimmed to about half). He closes his fist over the leaf and turns away (exits LEFT); Krishna names
what he accepts; Arjuna offers it with both hands and on "accept" Krishna's palm meets it and it flares brighter than
every gold light. Back among the gold lights it now outshines them; he walks in, head up (moving RIGHT).
Screen direction: the hall + Krishna always screen-right. The wedding is the narrator's reading, not a Mahabharata event.
Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s033"
FEET = 1425; HEAD = 262
DW, FC, CO, GA = 1458, 1460, 1450, 1470            # floors: dwaraka forest_clearing cosmic gold_army
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
def rel(cl, cw, line, word, lead=0.06): return round(W[line][word] - (W[cl][cw] - lead), 2)
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
G = lambda who, **k: {"character":who,"scale":2.0,"speech":False, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
SHAME = {"brow":1.6,"smile":-0.6,"nod":16,"lean":4}; HEADUP = {"smile":0.8,"nod":-6,"brow":0.2}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
PALM = {"arm_near":[38,92],"hn":1}                  # open palm at chest height, the leaf lying on it
FISTUP = {"arm_near":[38,92],"hn":0}                # fingers closed over it, still at the chest
FIST = {"arm_near":[28,36],"hn":0}                  # fist dropped to the hip, hiding it
OFFER = {"arm_near":[84,14],"arm_far":[84,14],"hn":1,"hf":1}     # both hands held out, palms up
LAMP = {"arm_near":[60,70],"hn":1}                  # a guest carries his big gold gift
KPALM = {"arm_near":[80,16],"hn":1}                 # Krishna's palm out to receive
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
LEAFC = (0.52, 1.0, 0.36); GOLD = (1.0, 0.80, 0.42); SILVER = (0.88, 0.92, 1.0); COOL = (0.80, 0.93, 1.0)
def leaf(size=62, gain=1.7, halo=2.4, on=None, at_=(), who="arjuna", dx=4, dy=-12):
    """the leaf of green light on the palm + its halo (the brightest thing in every shot)"""
    g = {"who":who,"joint":"hand","dx":dx,"dy":dy,"size":size,"base":0.95,"peak":0.45,"period":2.2,"color":LEAFC,"gain":gain}
    h = dict(g, size=round(size*halo), base=0.32, peak=0.10, gain=1.0)
    out = [g, h]
    for x in out:
        if on: x["on"] = list(on)
        if at_: x["at"] = list(at_); x["flash"] = 0.7
    return out
def leak(size=40, gain=0.9, on=None, who="arjuna", dx=2, dy=-6):
    """green light leaking through the closed fingers"""
    g = {"who":who,"joint":"hand","dx":dx,"dy":dy,"size":size,"base":0.55,"peak":0.2,"period":2.8,"color":LEAFC,"gain":gain}
    h = dict(g, size=size*2.6, base=0.22, peak=0.06, gain=1.0)
    if on: g["on"] = list(on); h["on"] = list(on)
    return [g, h]
def gift(who, size=110, color=GOLD, dy=-24, **k):
    """a guest's big gold gift light, about half brightness"""
    return dict({"who":who,"joint":"hand","dx":6,"dy":dy,"size":size,"base":0.30,"peak":0.16,"period":3.0,"color":color}, **k)
def door(x, y, size=320, **k):
    """the warm gold key from screen-right (the hall door)"""
    return dict({"world":[x, y],"size":size,"base":0.30,"peak":0.08,"period":4.0,"color":GOLD}, **k)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":110,"base":0.18,"peak":0.6,"period":2.6,"color":COOL}, **k)
def army(xs, y, size=90, base=0.26, **k):
    return [dict({"world":[x, y + (i % 3)*18],"size":size,"base":base,"peak":0.14,"period":3.0,"phase":i*0.27,"color":GOLD}, **k) for i, x in enumerate(xs)]

# ============ HOOK (dwaraka, the wedding hall): the leaf in his palm, gold gifts behind; fingers close ============
FC1 = rel("l01",0,"l01",6) + 0.3                                       # fingers close on "envelope"
OPEN_CAST = lambda: [A(x=470, pose="stand", speech=False, adjust=dict(WORRY, **PALM), actions=[["pose",0.4,0.5,{"nod":14,"brow":1.4},"soft"]] + BLINK(1.2)
                                                                                 + [["pose",FC1,0.35,FISTUP,"soft"]]),
                     G("dhrishtadyumna", x=700, face=-1, pose="stand", adjust=LAMP), G("drona", x=790, face=-1, pose="stand", adjust=LAMP)]
OPEN_CAM = [[0,512,DW-228,5.3,920,"lin"],[1,510,DW-228,5.6,920,"inout"]]
GUESTS = lambda: [door(590, DW - 300, 150, base=0.26, peak=0.12), door(560, DW - 345, 110, base=0.22, peak=0.12, phase=0.4), door(700, DW - 330)]
OPEN_FX = lambda: {"glints":leaf(92, on=[-1, FC1 + 0.2]) + leak(52, on=[FC1 + 0.1, 99]) + GUESTS()}
shot("palm", 0, "dwaraka", OPEN_CAST(), cam=OPEN_CAM, fx=OPEN_FX(), size="medium")
shot("skipped", at("l01",7), "dwaraka",
     [A(x=470, pose="stand", speech=False, adjust=dict(SHAME, **FISTUP), actions=[["pose",0.3,0.6,{"nod":20,"brow":2.2},"soft"]] + BLINK(1.1))],
     cam=[[0,470,DW-HEAD+4,6.5,800,"lin"],[1,470,DW-HEAD+4,6.0,800,"out"]],
     fx={"glints":leak(46, 1.1) + [door(640, DW - 300, 260)]}, size="closeup")
# ============ cousins bring big gifts; yours fits in one hand, so you hide it ============
shot("cousins", at("l02",0), "dwaraka",
     [G("dhrishtadyumna", x=420, pose="stand", adjust=LAMP, actions=[["walk",0.0,1.0,{"from":420,"to":520}]]),
      G("bhishma", x=560, pose="stand", adjust=LAMP, actions=[["walk",0.0,1.0,{"from":560,"to":640}]]),
      A(x=300, pose="stand", speech=False, adjust=dict(SHAME, **FIST))],
     cam=[[0,500,DW,1.3,FEET,"lin"],[1,520,DW-10,1.4,FEET,"inout"]],
     fx={"glints":leak(52, 1.3) + [dict(leak(52)[1], size=230, base=0.30)] + [gift("dhrishtadyumna", 130), gift("bhishma", 130), door(820, DW - 300, 420)]},
     size="wide")
shot("mixer grinder", at("l02",4), "dwaraka",
     [G("drona", x=600, face=-1, pose="stand", adjust=LAMP, actions=[["pose",0.4,0.6,{"smile":0.8,"nod":-4},"soft"]]),
      A(x=440, pose="stand", speech=False, adjust=dict(SHAME, **FIST), actions=[["pose",0.3,0.5,{"nod":18},"soft"]])],
     cam=[[0,560,DW-200,2.4,960,"lin"],[1,575,DW-205,2.6,960,"inout"]],
     fx={"glints":[gift("drona", 170)] + leak(44, 1.2)}, size="medium")
shot("silver set", at("l02",7), "dwaraka",
     [G("bhishma", x=560, face=-1, pose="stand", adjust=LAMP, actions=[["pose",0.3,0.6,{"nod":-4},"soft"]])],
     cam=[[0,560,DW-230,4.2,880,"lin"],[1,550,DW-230,3.9,880,"out"]],
     fx={"glints":[gift("bhishma", 190, color=SILVER, base=0.45), gift("bhishma", 70, color=SILVER, dx=-30, dy=-50, base=0.26)] + [door(700, DW - 280, 300)]},
     size="medium")
FC2 = rel("l02",9,"l02",14)
shot("one hand", at("l02",9), "dwaraka",
     [A(x=560, face=-1, pose="stand", speech=False, adjust=dict(WORRY, **PALM), actions=[["pose",FC2-0.1,0.35,FISTUP,"soft"]])],
     cam=[[0,520,DW-190,7.2,1000,"lin"],[1,524,DW-192,7.6,1000,"inout"]],
     fx={"glints":leaf(58, on=[-1, FC2 + 0.15]) + leak(on=[FC2, 99]) + [door(640, DW - 230, 200)]}, size="insert")
shot("hide it", at("l02",14), "dwaraka",
     [A(x=520, face=-1, pose="stand", speech=False, adjust=dict(SHAME, **FIST), actions=[["walk",0.1,1.2,{"from":520,"to":400}]]),
      G("drona", x=720, face=-1, pose="stand", adjust=LAMP)],
     cam=[[0,520,DW,1.75,FEET,"lin"],[1,470,DW-10,1.85,FEET,"inout"]],
     fx={"glints":leak(50, 1.2, dx=85, dy=-30) + [gift("drona", 120), door(760, DW - 300, 380)]}, size="full")
# ============ alone in the clearing; Krishna joins from the right ============
shot("now hear", at("l03",0), "forest_clearing",
     [A(x=380, pose="stand", speech=False, adjust=dict(SAD, **FIST), actions=BLINK(1.0) + [["pose",1.3,0.5,{"nod":6,"brow":0.6},"soft"]])],
     cam=[[0,470,FC,1.25,FEET,"lin"],[1,455,FC-10,1.35,FEET,"inout"]],
     fx={"glints":leak(58, 1.4) + [dict(leak(58)[1], size=260, base=0.34)] + [door(760, FC - 320, 360, base=0.22)]}, size="wide")
shot("krishna himself", at("l03",3), "forest_clearing",
     [K(x=620, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["walk",0.0,1.0,{"from":680,"to":620}],["open_palms",1.1,0.7,{},"soft"]] + BLINK(1.9))],
     cam=[[0,640,FC-210,2.7,900,"lin"],[1,622,FC-215,2.9,900,"inout"]],
     fx={"glints":[crown("krishna", at=[0.6])],
         "spark":{"size":24,"color":LEAFC,"trail":0.2,"flutter":1.5,"gain":0.7,"path":[[0,500,FC-170],[3,520,FC-175]]}}, size="medium")
# ============ Krishna: whoever offers me, with devotion, a leaf, a flower, a fruit, or water ============
shot("whoever offers", at("l04",0), "forest_clearing",
     [K(x=650, face=-1, pose="stand", actions=[["open_palms",0.2,0.8,{},"soft"]]),
      A(x=440, pose="stand", speech=False, adjust=dict(WORRY, **FIST), actions=[["pose",0.8,0.5,{"nod":2,"brow":0.6},"soft"]] + BLINK(1.2))],
     cam=[[0,545,FC,1.6,FEET,"lin"],[1,545,FC-10,1.75,FEET,"inout"]],
     fx={"glints":leak(48, 1.3) + [crown("krishna", size=90, base=0.14)]}, size="full")
OP = rel("l04",3,"l04",4)
shot("with devotion", at("l04",3), "forest_clearing",
     [A(x=470, pose="stand", speech=False, adjust=dict(WORRY, **FISTUP), actions=[["pose",OP,0.6,dict(CALM, nod=10, **PALM),"soft"]] + BLINK(0.3))],
     cam=[[0,478,FC-HEAD+30,4.6,860,"lin"],[1,480,FC-HEAD+30,5.1,860,"inout"]],
     fx={"glints":leak(42, 1.1, on=[-1, OP + 0.3]) + leaf(56, on=[OP + 0.2, 99])}, size="closeup")
def items(x0, y0, pops, step=58, size=84, f=1, i0=0):
    """the four small lights of the list, each pops on its word, all dimmer than the palm leaf"""
    cols = [(0.96, 0.94, 0.80), (1.0, 0.62, 0.72), (1.0, 0.66, 0.30), (0.55, 0.75, 1.0)]
    out = []
    for i, t in enumerate(pops):
        out.append({"world":[x0 + f*i*step, y0 - (12 if i % 2 else 0)],"size":size,"base":0.75,"peak":0.2,"period":2.6,"phase":i*0.3,
                    "color":cols[i0 + i],"at":[t],"flash":0.6,"on":[t, 99]})
    return out
P4 = [rel("l04",6,"l04",w) for w in (6, 8)]
shot("leaf flower", at("l04",6), "forest_clearing",
     [A(x=470, pose="stand", speech=False, adjust=dict(CALM, **PALM), actions=[["pose",1.0,0.5,{"nod":4,"smile":0.5},"soft"]])],
     cam=[[0,500,FC-230,4.0,1050,"lin"],[1,508,FC-232,4.3,1050,"inout"]],
     fx={"glints":leaf(60) + items(530, FC - 110, P4, step=62)}, size="insert")
P5 = [rel("l04",10,"l04",w) for w in (10, 12)]
shot("fruit water", at("l04",10), "forest_clearing",
     [K(x=600, face=-1, pose="stand", adjust=dict(CALM, **KPALM), actions=BLINK(0.6))],
     cam=[[0,585,FC-HEAD+30,3.6,900,"lin"],[1,590,FC-HEAD+30,3.85,900,"inout"]],
     fx={"glints":items(450, FC - 110, P5, step=62, i0=2) + [crown("krishna", size=90, base=0.14)]}, size="medium")
# ============ cosmic: the offering, and "I accept" (Krishna before the disc in ONE shot) ============
shot("that offering", at("l05",0), "cosmic",
     [A(x=400, pose="stand", speech=False, adjust=dict(CALM, **OFFER), actions=[["walk",0.0,2.6,{"from":400,"to":480}],["pose",2.7,0.4,{"nod":4,"smile":0.6},"soft"]])],
     cam=[[0,420,CO,1.5,FEET,"lin"],[1,470,CO-20,1.7,FEET,"inout"]],
     fx={"glints":leaf(70, halo=3.0)}, size="full", after=[["bloom",0.2,1.6,450,1100,420,0.12]])
AC = rel("l05",8,"l05",10)                                             # "accept", shot-relative
shot("i accept", at("l05",8), "cosmic",
     [A(x=470, pose="stand", speech=False, adjust=dict(CALM, **OFFER), actions=[["pose",AC+0.2,0.6,{"smile":1.0,"nod":-4},"soft"]]),
      K(x=640, face=-1, pose="stand", adjust={"smile":0.2}, actions=[["pose",AC-0.45,0.45,{"arm_near":[88,10],"hn":1},"soft"],["pose",AC,0.35,{"smile":0.85},"soft"]])],
     cam=[[0,545,CO-205,2.6,940,"lin"],[1,545,CO-205,2.6,940,"lin"]],
     fx={"glints":leaf(62, at_=[AC]) + [crown("krishna", size=90, base=0.12)],
         "spark":{"size":30,"color":LEAFC,"trail":0.1,"flutter":0.6,"t_in":AC-0.05,"path":[[0,{"who":"arjuna","joint":"hand","dx":4,"dy":-14}],[9,{"who":"arjuna","joint":"hand","dx":4,"dy":-14}]],
                  "gkeys":[[AC-0.05,0.0],[AC+0.25,2.2],[AC+1.2,1.3]]}},
     size="medium", after=[["bloom",AC,1.6,540,1000,520,0.28]])
# ============ gold_army: back among the gold lights, now outshone ============
AXS = [140, 230, 330, 750, 850, 950]
shot("water", at("l06",2), "gold_army",
     [A(x=540, pose="stand", speech=False, adjust=dict(HAPPY, **PALM), actions=BLINK(0.5))],
     cam=[[0,540,GA,1.3,FEET,"lin"],[1,540,GA-10,1.42,FEET,"inout"]],
     fx={"glints":leaf(78, halo=3.4, gain=1.9) + army(AXS, GA - 130, 110, base=0.32)}, size="wide")
NP = rel("l06",3,"l06",7)
shot("no price", at("l06",3), "gold_army",
     [G("dhrishtadyumna", x=420, pose="stand", adjust=LAMP), A(x=600, pose="stand", speech=False, adjust=dict(CALM, **PALM))],
     cam=[[0,420,GA-220,3.0,920,"lin"],[1,590,GA-215,3.2,920,"inout"]],
     fx={"glints":[gift("dhrishtadyumna", 130)] + leaf(60)}, size="medium")
shot("only devotion", at("l06",8), "gold_army",
     [A(x=500, pose="stand", speech=False, adjust=dict(HEADUP, **PALM), actions=BLINK(0.4) + [["pose",0.7,0.6,{"smile":1.0,"nod":-8},"soft"]])],
     cam=[[0,508,GA-HEAD+20,5.3,840,"lin"],[1,508,GA-HEAD+20,5.8,840,"inout"]],
     fx={"glints":leaf(52, gain=1.6) + [door(650, GA - 300, 240)]}, size="closeup")
shot("that verse", at("l07",0), "gold_army",
     [K(x=600, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["open_palms",0.3,0.8,{},"soft"],["pose",1.3,0.5,{"nod":4},"soft"]] + BLINK(2.0))],
     cam=[[0,590,GA-180,2.3,980,"lin"],[1,585,GA-185,2.5,980,"inout"]],
     fx={"glints":[crown("krishna")] + army([380, 470, 720, 800], GA - 130, 100, base=0.3)}, size="medium")
shot("carry it", at("l07",7), "gold_army",
     [A(x=330, pose="stand", speech=False, adjust=dict(CALM, **PALM), actions=[["walk",0.0,2.0,{"from":330,"to":470}]]),
      G("drona", x=720, face=-1, pose="stand", adjust=LAMP), G("bhishma", x=820, face=-1, pose="stand", adjust=LAMP)],
     cam=[[0,470,GA,1.2,FEET,"lin"],[1,540,GA-10,1.3,FEET,"inout"]],
     fx={"glints":leaf(74, halo=3.4, gain=1.9) + [gift("drona", 140), gift("bhishma", 140), door(900, GA - 320, 420)]}, size="wide")
shot("both hands", at("l07",13), "gold_army",
     [A(x=480, pose="stand", speech=False, adjust=dict(CALM, **OFFER), actions=[["pose",0.4,0.6,{"smile":0.9,"nod":-2},"soft"]])],
     cam=[[0,535,GA-205,4.6,1000,"lin"],[1,540,GA-205,5.0,1000,"inout"]],
     fx={"glints":leaf(58) + [door(660, GA - 260, 240)]}, size="insert")
shot("walk in", at("l07",22), "gold_army",
     [A(x=380, pose="stand", speech=False, adjust=dict(HEADUP, **PALM), actions=[["walk",0.0,1.4,{"from":380,"to":500}]]),
      G("dhrishtadyumna", x=720, face=-1, pose="stand", adjust=dict(LAMP, smile=0.8))],
     cam=[[0,470,GA,1.7,FEET,"lin"],[1,520,GA-10,1.8,FEET,"inout"]],
     fx={"glints":leaf(66, halo=3.0, gain=1.9) + [gift("dhrishtadyumna", 110), door(800, GA - 300, 380)]}, size="full")
# ============ verse card (plain dark) + loop ============
shot("card", at("l08",0,0.3), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,FEET+170,"lin"],[1,540,CO,1.62,FEET+170,"inout"]], verse_card="l08",
     fx={"spark":{"size":22,"color":LEAFC,"flutter":2,"trail":0.2,"gain":0.8,"path":[[0,560,1150],[7.5,600,900,{"ease":"inout"}]]}}, after=[["bloom",0.0,3.2,540,1100,520,0.14]])
S.append({"name":"loop","at": round((TL["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,510,DW-228,5.6,920,"lin"],[0.9,512,DW-228,5.3,920,"inout"],[1,512,DW-228,5.3,920,"lin"]],
              "glints":leaf(92) + GUESTS()}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
