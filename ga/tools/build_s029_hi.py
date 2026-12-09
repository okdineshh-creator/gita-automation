#!/usr/bin/env python3
"""Short s029 shot plan: polite to the boss, rude to the waiter -> Gita 5.18 (the wise look with the same eyes on a
learned Brahmana, a cow, an elephant, a dog and the one counted lowest). Idea-object: a BROW-STAR, one four-point white
star on the forehead. At first Arjuna sees it only on the seated king; at the end the identical star (same size and
brightness) is on the attendant and on the dog. The king, the attendant and the dog are unnamed: modern illustration,
not a Mahabharata event. Copied from build_s021 (structure, cameras) and build_s018 (dog, unnamed helpers).
Every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s029"
FEET = 1425; HEAD = 262
PAL, DW, FA, COS = 1470, 1458, 1450, 1450          # floors: palace_night dwaraka forest_ashram cosmic
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
KG = lambda **k: {"character":"dhritarashtra","scale":2.0,"speech":False, **k}     # unnamed king
AT = lambda **k: {"character":"sanjaya","scale":2.0,"speech":False, **k}           # unnamed attendant
BR = lambda **k: {"character":"drona","scale":2.0,"speech":False, **k}             # the verse's learned Brahmana
DOG = lambda **k: {"character":"dog","scale":2.0,"speech":False, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
BOW = {"nod":24,"lean":9,"smile":0.5}                                        # head bowed low
SNAP = {"arm_near":[95,20],"hn":3,"brow":2.2,"smile":-0.3,"nod":-6}         # 'hey, you' beckon
LAMP = {"arm_near":[60,70],"hn":1}                                           # attendant carries a lamp
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
WHITE = (1.0, 0.98, 0.94); COOL = (0.80, 0.93, 1.0); WARM = (1.0, 0.72, 0.34)
def star(who=None, world=None, size=34, face=1, on=None, flash=None, halo=1.0, dx=4, dy=-18):
    """THE brow-star: same white, same size and brightness on everyone. Standing figures track joint 'head';
    seated king and dog use world coords (from --debug)."""
    g = {"size":size*1.6,"base":0.95,"peak":0.25,"period":2.2,"color":WHITE}
    if who: g.update({"who":who,"joint":"head","dx":dx*face,"dy":dy})
    else: g["world"] = list(world)
    if on is not None: g["on"] = [on, 99]
    if flash is not None: g["at"] = [flash]; g["flash"] = 0.7
    h = dict(g, size=size*1.6*2.6*halo, base=0.30, peak=0.1, flash=0.3)
    return [g, h]
def crown(who, **k): return dict({"who":who,"joint":"crown","size":110,"base":0.16,"peak":0.85,"period":2.6,"color":COOL}, **k)
def lamp(who, dx=16, dy=-20, **k):
    d = {"shape":"flame","size":30,"flutter":1.5,"trail":0.08,"color":WARM,
         "path":[[0, {"who":who,"joint":"hand","dx":dx,"dy":dy}], [30, {"who":who,"joint":"hand","dx":dx,"dy":dy}]]}
    d.update(k); return d
ST = lambda x, fl: ["stool", x, fl - 58, 74]
KX = 760; KHEAD = (722, 1222)          # seated king (palace_night, face -1): brow, world (debug)
DX = 220; DHEAD = (304, 1304)           # dog (palace_night, face 1): brow, world (debug)
AX = 520
KING = lambda **k: KG(x=KX, support="stool", pose="sit", face=-1, adjust={"smile":0.3,"nod":-4}, **k)

# ============ l01 HOOK: 'yes sir' to the king, 'hey you' to the attendant ============
OPEN_CAM = [[0,635,PAL-250,2.5,1020,"lin"],[1,635,PAL-250,2.75,1020,"inout"]]
OPEN_CAST = lambda: [KING(), A(x=AX, pose="stand", speech=False, adjust=dict(BOW, eye=1.0), actions=[["namaste",0.0,0.9,{},"soft"],["pose",0.2,0.8,{"nod":28,"lean":11},"soft"]])]
shot("yes sir", 0, "palace_night", OPEN_CAST(), cam=OPEN_CAM, size="medium",
     fx={"glints":star(world=KHEAD, size=70, halo=1.8)}, before=[ST(KX, PAL)])
shot("hey you", at("l01",5), "palace_night",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=dict(TENSE, eye=1.0), actions=[["pose",0.2,0.4,SNAP,"quick"]]),
      AT(x=330, pose="stand", adjust=dict(SAD, **LAMP), actions=[["pose",0.5,0.6,{"nod":18},"soft"]])],
     cam=[[0,470,PAL,1.45,FEET,"lin"],[1,490,PAL,1.55,FEET,"inout"]],
     fx={"spark":lamp("sanjaya", size=40)})
shot("krishna said", at("l01",11), "dwaraka",
     [K(x=600, face=-1, pose="stand", actions=[["pose",0.2,0.6,{"smile":0.9,"nod":4},"soft"],["open_palms",0.6,0.7,{},"soft"]]),
      A(x=360, pose="stand", speech=False, adjust=WORRY, actions=BLINK(1.0))],
     cam=[[0,480,DW,1.3,FEET,"lin"],[1,500,DW,1.38,FEET,"inout"]],
     fx={"glints":[crown("krishna", at=[0.3])]}, after=[["dust",0.3,7,30]])
shot("how they look", at("l01",16), "forest_ashram",
     [K(x=540, pose="stand", speech=False, adjust=dict(CALM, eye=1.0), actions=[["pose",0.2,0.6,{"smile":1.0,"nod":-3},"soft"]] + BLINK(0.7))],
     cam=[[0,546,FA-HEAD+4,5.4,1050,"lin"],[1,546,FA-HEAD+4,6.0,1050,"inout"]], size="medium",
     fx={"glints":[crown("krishna", size=70, base=0.4)]})
# ============ l02: the head bows to the title; the one who brings water gets no glance ============
shot("big title", at("l02",0), "palace_night",
     [KING(), A(x=430, pose="stand", speech=False, adjust=BOW, actions=[["namaste",0.1,0.8,{},"soft"],["pose",0.4,0.9,{"nod":30,"lean":12},"soft"]])],
     cam=[[0,600,PAL,1.18,FEET,"lin"],[1,620,PAL,1.26,FEET,"inout"]],
     fx={"glints":star(world=KHEAD, size=80, halo=2.4)}, before=[ST(KX, PAL)])
shot("head bows", at("l02",5), "palace_night",
     [A(x=AX, pose="stand", speech=False, adjust=dict(BOW, eye=0.4), actions=[["pose",0.1,0.7,{"nod":30,"lean":12,"eye":0.0},"soft"]])],
     cam=[[0,AX+10,PAL-HEAD+20,4.6,1000,"lin"],[1,AX+12,PAL-HEAD+20,5.2,1000,"inout"]], size="medium",
     fx={"glints":star(world=(AX+90, PAL-HEAD-70), size=40, halo=1.6)})
shot("brings water", at("l02",9), "palace_night",
     [AT(x=250, pose="stand", adjust=dict(SAD, **LAMP), actions=[["walk",0.0,1.4,{"from":250,"to":430}],["pose",1.2,0.5,{"nod":16},"soft"]])],
     cam=[[0,360,PAL-330,2.4,1060,"lin"],[1,410,PAL-330,2.6,1060,"inout"]], size="medium",
     fx={"spark":lamp("sanjaya", size=44)})
shot("opens door", at("l02",14), "palace_night",
     [AT(x=640, face=-1, pose="stand", adjust=dict(SAD, **LAMP), actions=[["pose",0.2,0.6,{"nod":20,"lean":4},"soft"]]),
      A(x=260, pose="stand", speech=False, adjust={"nod":-8,"smile":0.2,"brow":0.6}, actions=[["walk",0.0,1.6,{"from":260,"to":820}]])],
     cam=[[0,520,PAL,1.4,FEET,"lin"],[1,580,PAL,1.4,FEET,"inout"]],
     fx={"spark":lamp("sanjaya", size=42)})
shot("no glance", at("l02",17), "palace_night",
     [DOG(x=DX), A(x=120, pose="stand", speech=False, adjust={"nod":-8,"smile":0.2}, actions=[["walk",0.0,1.4,{"from":120,"to":520}]])],
     cam=[[0,290,PAL-140,2.2,1150,"lin"],[1,300,PAL-140,2.4,1150,"inout"]], size="medium",
     fx={"glints":[{"world":[DX+150, PAL-30],"size":40,"base":0.9,"peak":0.3,"period":1.7,"color":WARM},
                   {"world":[DX+150, PAL-30],"size":120,"base":0.3,"peak":0.1,"period":1.7,"color":WARM}]})
# ============ l03: Krishna named no boss, no waiter; only how the wise see ============
shot("never named", at("l03",0), "dwaraka",
     [K(x=380, pose="stand", actions=[["walk",0.0,1.4,{"from":300,"to":420}],["open_palms",1.4,0.7,{},"soft"]]),
      A(x=700, face=-1, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.6,0.5,{"nod":10},"soft"]] + BLINK(1.6))],
     cam=[[0,560,DW-260,2.0,1040,"lin"],[1,560,DW-265,1.85,1040,"out"]], size="medium",
     fx={"glints":[crown("krishna")]})
shot("palm star", at("l03",2), "dwaraka",
     [K(x=480, pose="stand", speech=False, adjust=dict(CALM, arm_near=[62,100], hn=1), actions=[["pose",0.4,0.6,{"smile":0.9},"soft"]])],
     cam=[[0,560,DW-200,4.0,980,"lin"],[1,560,DW-205,4.4,980,"inout"]], size="medium",
     fx={"spark":{"size":44,"flutter":0.8,"trail":0.1,"color":WHITE,"path":[[0,{"who":"krishna","joint":"hand","dx":6,"dy":-34}],[30,{"who":"krishna","joint":"hand","dx":6,"dy":-34}]]}})
shot("only told", at("l03",9), "dwaraka",
     [A(x=560, face=-1, pose="stand", speech=False, adjust=dict(WORRY, eye=1.0), actions=[["pose",0.3,0.5,{"brow":0.4,"nod":2},"soft"]] + BLINK(1.2))],
     cam=[[0,552,DW-HEAD+4,5.6,1050,"lin"],[1,552,DW-HEAD+4,6.2,1050,"inout"]], size="medium",
     fx={"spark":{"size":36,"flutter":1.0,"trail":0.5,"color":WHITE,"path":[[0,640,DW-HEAD-90],[1.2,598,DW-HEAD-60,{"ease":"inout","arc":14}],[3,594,DW-HEAD-60]]}})
shot("how the wise see", at("l03",14), "forest_ashram",
     [K(x=640, face=-1, pose="stand", actions=[["right_hand",0.2,0.6,{},"soft"],["pose",0.8,0.5,{"smile":0.9,"nod":5},"soft"]] + BLINK(1.3))],
     cam=[[0,600,FA-330,2.5,1080,"lin"],[0.3,600,FA-330,2.9,1080,"whip_in"],[1,600,FA-335,3.0,1080,"inout"]], size="medium",
     fx={"glints":[crown("krishna", size=90)]})
# ============ l04: Krishna speaks 5.18 ============
shot("the wise", at("l04",0,0.3), "cosmic",
     [K(x=540, pose="stand", adjust=CALM, actions=[["open_palms",0.3,0.8,{},"soft"]])],
     cam=[[0,540,COS,1.2,FEET+120,"lin"],[1,540,COS,1.35,FEET+120,"inout"]],
     fx={"glints":[crown("krishna", size=140)]}, after=[["bloom",0.0,1.6,540,860,480,0.16]])
shot("brahmana", at("l04",2), "cosmic",
     [BR(x=520, pose="stand", adjust=dict(CALM, eye=1.0), actions=[["namaste",0.2,0.8,{},"soft"]] + BLINK(1.0))],
     cam=[[0,520,COS-330,2.6,1060,"lin"],[1,522,COS-335,2.9,1060,"inout"]], size="medium",
     fx={"glints":star("drona", size=34, on=0.2, flash=0.2)})
shot("cow elephant", at("l04",8), "forest_ashram",
     [K(x=380, pose="stand", speech=False, adjust=CALM, actions=[["open_palms",0.1,0.6,{},"soft"],["pose",0.8,0.5,{"nod":6},"soft"]])],
     cam=[[0,520,FA,1.25,FEET,"lin"],[1,560,FA,1.32,FEET,"inout"]],
     fx={"glints":star(world=(650, FA-650), size=60, on=0.15, flash=0.15, halo=2.2) + star(world=(430, FA-780), size=60, on=0.9, flash=0.9, halo=2.2)})
shot("a dog", at("l04",12), "palace_night",
     [DOG(x=DX, adjust={"nod":-4})],
     cam=[[0,DX+40,PAL-80,4.2,1000,"lin"],[1,DX+40,PAL-80,4.6,1000,"inout"]], size="medium",
     fx={"glints":star(world=DHEAD, size=32, on=0.3, flash=0.3)})
shot("counted lowest", at("l04",14), "palace_night",
     [AT(x=480, pose="stand", adjust=dict(SAD, eye=1.0), actions=[["pose",0.3,0.6,{"nod":2,"brow":0.2,"smile":0.2},"soft"]] + BLINK(1.6))],
     cam=[[0,488,PAL-HEAD+10,4.4,1020,"lin"],[1,488,PAL-HEAD+10,4.9,1020,"inout"]], size="medium",
     fx={"glints":star("sanjaya", size=34, on=0.6, flash=0.6)})
shot("same eyes", at("l04",22), "dwaraka",
     [K(x=540, pose="stand", adjust=dict(CALM, eye=1.0), actions=[["pose",0.1,0.6,{"smile":1.0,"nod":-3},"soft"]] + BLINK(0.9))],
     cam=[[0,560,DW-320,2.6,1080,"lin"],[0.3,560,DW-320,3.0,1080,"whip_in"],[1,560,DW-322,3.1,1080,"inout"]], size="medium",
     fx={"glints":[crown("krishna", size=70, base=0.4)]})
# ============ l05: the title is the chair's; the same light on the king, the waiter, the dog ============
shot("the chair", at("l05",0), "palace_night",
     [KG(x=600, face=-1, pose="stand", adjust={"smile":0.3}, actions=[["pose",0.4,0.6,{"nod":6},"soft"]])],
     cam=[[0,720,PAL-200,2.2,1100,"lin"],[1,710,PAL-205,2.4,1100,"inout"]], size="medium",
     fx={"glints":star("dhritarashtra", face=-1, size=40, halo=1.3)}, before=[ST(KX, PAL)])
shot("king brow", at("l05",8), "palace_night",
     [KG(x=600, face=-1, pose="stand", adjust=dict(CALM, eye=1.0), actions=BLINK(0.8))],
     cam=[[0,594,PAL-HEAD+4,5.6,1050,"lin"],[1,594,PAL-HEAD+4,6.2,1050,"inout"]], size="medium",
     fx={"glints":star("dhritarashtra", face=-1, size=34)})
shot("waiter brow", at("l05",15), "palace_night",
     [AT(x=480, pose="stand", adjust=dict(HAPPY, eye=1.0), actions=[["pose",0.2,0.6,{"nod":-4,"smile":0.9},"soft"]] + BLINK(0.6))],
     cam=[[0,486,PAL-HEAD+4,6.4,1050,"lin"],[1,486,PAL-HEAD+4,5.5,1050,"out"]], size="medium",
     fx={"glints":star("sanjaya", size=34)})
shot("all three", at("l05",18), "palace_night",
     [KING(), AT(x=470, pose="stand", adjust=dict(HAPPY, **LAMP)), DOG(x=DX),
      A(x=340, pose="stand", speech=False, adjust=HAPPY, actions=[["kneel",0.1,0.8,{},"soft"],["pose",0.9,0.5,{"smile":1.0,"nod":6},"soft"]])],
     cam=[[0,480,PAL,1.55,1500,"lin"],[1,480,PAL,1.65,1500,"inout"]],
     fx={"glints":star(world=KHEAD, size=56, halo=2.2) + star("sanjaya", size=56, halo=2.2) + star(world=DHEAD, size=56, halo=2.2)},
     before=[ST(KX, PAL)])
# ============ verse card (one dark shot) + loop ============
shot("card", at("l06",0,0.66), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,COS,1.5,FEET+170,"lin"],[1,540,COS,1.62,FEET+170,"inout"]], verse_card="l06",
     fx={"glints":star("arjuna", size=24, halo=1.2)}, after=[["bloom",0.0,3.2,540,1100,520,0.2]])
S.append({"name":"loop","at": round((TL["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = dict({"glints":star(world=KHEAD, size=70, halo=1.8)}, cam=[[0,635,PAL-250,2.85,1020,"lin"],[0.9,635,PAL-250,2.5,1020,"inout"],[1,635,PAL-250,2.5,1020,"lin"]])
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
