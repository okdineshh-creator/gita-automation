#!/usr/bin/env python3
"""Short s025 shot plan: parents getting old -> Gita 2.13 (childhood, youth, old age in one body; the steadfast one is not shaken).
Idea-object: ONE CHEST-LIGHT in three bodies: the same small warm glow (same world size, same colour) in a small young
Arjuna, in Arjuna now, and in the old man. Frame 1: bedchamber, an old man sits down on the bed end, hand trembling; Arjuna at
the door, his own hand half-rising to help. The old man (bhishma model) is an unnamed modern illustration, not a Mahabharata
event, never named, never called Arjuna's father. No props (glints only). Voice recorded first."""
import json, sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s025"
FEET = 1425; HEAD = 262
SEA, BED, ASH, COS = 1460, 1470, 1450, 1450          # floors: seaside_army, bedchamber, forest_ashram, cosmic
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
YA = lambda **k: {"character":"arjuna","scale":1.25,"speech":False, **k}           # small young Arjuna
K = lambda **k: {"character":"krishna","scale":2.0, **k}
O = lambda **k: {"character":"bhishma","scale":2.0,"speech":False, **k}            # the unnamed old man
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
def tremble(t0, t1, a=(46, 70), d=5):
    """small fast shakes of the near arm (old man's hand)."""
    out = []; t = t0; k = 0
    while t < t1:
        s = d if k % 2 else -d
        out.append(["pose", round(t, 2), 0.11, {"arm_near":[a[0] + s, a[1] - s], "hn":2}]); t += 0.13; k += 1
    return out
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
WARM = (1.0, 0.74, 0.38); WHITE = (1.0, 0.97, 0.92); COOL = (0.80, 0.93, 1.0)
GLOW = {"size":70,"base":1.0,"peak":0.3,"period":2.6,"color":WARM,"gain":2.3}       # the one chest-light: never resize/recolour
def glow(who=None, world=None, dx=0, dy=0, **k):
    g = dict(GLOW)
    if who: g.update({"who":who,"joint":"heart","dx":dx,"dy":dy})
    else: g["world"] = [round(world[0]), round(world[1])]
    g.update(k); return g
def crown(who, **k): return dict({"who":who,"joint":"crown","size":110,"base":0.16,"peak":0.85,"period":2.6,"color":COOL}, **k)
def drift(path, **k):
    d = {"size":22,"flutter":1.5,"trail":0.5,"color":WARM,"path":path}; d.update(k); return d
# heart offsets (world) measured from debug stills
HS = 180                      # standing scale-2 heart height above floor
YHS = HS * 1.25 / 2.0         # small Arjuna heart height above floor
ygl = lambda x, floor, face=1: glow(world=(x + 3 * face, floor - YHS))
BX = 820; BST = ["stool", BX, 1412, 74]                 # bed end (s019 / s007 geometry)
OSIT = lambda **k: O(x=BX, support="stool", pose="sit", face=-1, **k)
OGL = (BX - 24, 1322)                                    # seated old man's chest (world), from debug
ogl = lambda **k: glow(world=OGL, **k)
DOOR = 590                                              # Arjuna at the door (bedchamber)
REACH = {"arm_near":[38,66],"hn":1}

# ============ HOOK: shaking hands, a hand half-rises ============
OPEN_CAM = [[0,712,1290,3.05,1000,"lin"],[1,712,1290,3.2,1000,"inout"]]
OPEN_CAST = lambda: [OSIT(adjust={"nod":12,"lean":5,"brow":0.6}, actions=[["pose",0.0,0.9,{"nod":6,"lean":2},"soft"]] + tremble(0.3, 3.0)),
                     A(x=DOOR, pose="stand", speech=False, adjust=dict(WORRY, eye=1.0), actions=[["pose",0.5,0.9,dict(REACH, brow=1.6),"soft"]] + BLINK(2.0))]
OPEN_FX = lambda: [ogl(), glow("arjuna")]
shot("hands shake", 0, "bedchamber", OPEN_CAST(), cam=OPEN_CAM, fx={"glints":OPEN_FX()}, before=[BST], size="medium")
shot("papa hands", at("l01",4), "bedchamber",
     [OSIT(adjust={"nod":14,"lean":5}, actions=tremble(0.0, 2.0, d=6))],
     cam=[[0,BX-30,1330,5.0,1000,"lin"],[1,BX-30,1330,5.5,1000,"inout"]], before=[BST], size="medium",
     fx={"glints":[ogl()]})
shot("son face", at("l01",6), "bedchamber",
     [A(x=DOOR, pose="stand", speech=False, adjust=dict(SAD, eye=1.0), actions=[["pose",0.3,0.6,{"nod":16,"brow":1.4},"soft"]] + BLINK(0.6))],
     cam=[[0,DOOR+8,BED-HEAD+4,5.6,820,"lin"],[1,DOOR+8,BED-HEAD+4,6.2,820,"inout"]], size="medium",
     fx={"glints":[glow("arjuna")]})
shot("krishna said", at("l01",8), "cosmic",
     [K(x=540, pose="stand", actions=[["pose",0.1,0.6,{"smile":0.8,"nod":4},"soft"]] + BLINK(1.0))],
     cam=[[0,540,COS-200,2.4,900,"lin"],[1,540,COS-215,2.75,900,"inout"]], size="medium",
     fx={"glints":[crown("krishna", at=[0.4]), glow("krishna")]},
     after=[["bloom",0.3,1.0,540,1000,460,0.16]])
shot("childhood", at("l01",10), "forest_ashram",
     [YA(x=520, pose="stand", adjust=HAPPY, actions=[["pose",0.2,0.5,{"nod":-6},"soft"]])],
     cam=[[0,520,ASH-60,2.6,1100,"lin"],[1,520,ASH-60,2.8,1100,"out"]], size="medium",
     fx={"glints":[ygl(520, ASH)]})
shot("youth", at("l01",11), "seaside_army",
     [A(x=480, pose="stand", speech=False, adjust=CALM, actions=[["walk",0.0,1.0,{"from":440,"to":540}]])],
     cam=[[0,470,SEA,1.6,FEET,"lin"],[1,520,SEA,1.6,FEET,"out"]],
     fx={"glints":[glow("arjuna")]})
shot("old age", at("l01",13), "bedchamber",
     [OSIT(adjust={"nod":10,"lean":4}, actions=[["pose",0.2,0.6,{"nod":14},"soft"]] + BLINK(0.5))],
     cam=[[0,BX+10,1240,4.2,880,"lin"],[1,BX+10,1240,4.6,880,"inout"]], before=[BST], size="medium",
     fx={"glints":[ogl()]})
shot("one journey", at("l01",17), "seaside_army",
     [YA(x=260, pose="stand", actions=[["walk",0.0,2.0,{"from":260,"to":340}]]),
      A(x=520, pose="stand", speech=False, adjust=CALM, actions=[["walk",0.0,2.0,{"from":520,"to":600}]]),
      O(x=780, pose="stand", adjust=CALM, actions=[["walk",0.0,2.0,{"from":780,"to":840}]])],
     cam=[[0,540,SEA,1.05,FEET+80,"lin"],[1,580,SEA,1.0,FEET+80,"out"]],
     fx={"glints":[glow("arjuna"), glow("bhishma"), {**GLOW, "world":[300, SEA-YHS]}]})
# ============ the shoulders that carried you ============
shot("shoulders", at("l02",0), "forest_ashram",
     [O(x=600, face=-1, pose="stand", adjust=HAPPY, actions=[["open_palms",0.3,0.8,{},"soft"]]),
      YA(x=430, pose="stand", adjust=HAPPY, actions=[["pose",0.4,0.6,{"nod":-8},"soft"]])],
     cam=[[0,520,ASH,1.5,FEET+40,"lin"],[1,525,ASH,1.65,FEET+40,"inout"]],
     fx={"glints":[glow("bhishma"), ygl(430, ASH)]})
shot("needs support", at("l02",7), "bedchamber",
     [OSIT(adjust={"nod":16,"lean":6,"brow":0.8}, actions=[["pose",0.2,0.9,{"lean":8,"nod":18},"soft"]] + tremble(0.6, 1.6))],
     cam=[[0,BX-40,BED,1.9,FEET+60,"lin"],[1,BX-60,BED,1.75,FEET+60,"out"]], before=[BST],
     fx={"glints":[ogl()]})
shot("steps in", at("l02",11), "bedchamber",
     [OSIT(adjust={"nod":12,"lean":4}),
      A(x=440, pose="stand", speech=False, adjust=WORRY, actions=[["walk",0.0,1.2,{"from":440,"to":660}],["pose",1.2,0.6,REACH,"soft"]])],
     cam=[[0,620,1260,2.3,1000,"lin"],[1,690,1260,2.5,1000,"inout"]], before=[BST], size="medium",
     fx={"glints":[ogl(), glow("arjuna")]})
# ============ Krishna told Arjuna ============
shot("told arjuna", at("l03",0), "seaside_army",
     [A(x=380, pose="stand", speech=False, adjust=dict(SAD, nod=8)),
      K(x=640, face=-1, pose="stand", speech=False, actions=[["pose",0.3,0.6,{"smile":0.8,"nod":4},"soft"]])],
     cam=[[0,520,SEA,1.1,FEET+40,"lin"],[1,510,SEA,1.2,FEET+40,"inout"]],
     fx={"glints":[glow("arjuna"), crown("krishna", at=[0.5])]})
# ============ Krishna 2.13 ============
shot("just as", at("l04",0), "seaside_army",
     [K(x=560, face=-1, pose="stand", actions=[["open_palms",0.2,0.8,{},"soft"],["pose",1.2,0.5,{"smile":0.7,"nod":-3}]])],
     cam=[[0,570,SEA-190,2.6,940,"lin"],[1,575,SEA-200,2.95,940,"inout"]], size="medium",
     fx={"glints":[crown("krishna", at=[0.5]), glow("krishna")]})
shot("dweller", at("l04",5), "seaside_army",
     [A(x=480, pose="stand", speech=False, adjust=dict(WORRY, eye=1.0), actions=[["pose",0.3,0.6,{"nod":4,"brow":0.4},"soft"]])],
     cam=[[0,480,SEA-HS,5.0,1000,"lin"],[1,480,SEA-HS,5.6,1000,"inout"]], size="medium",
     fx={"glints":[glow("arjuna")]})
shot("child", at("l04",11), "forest_ashram",
     [YA(x=560, face=-1, pose="stand", adjust=HAPPY, actions=[["pose",0.1,0.4,{"nod":-6}]])],
     cam=[[0,560,ASH-YHS,4.2,1000,"lin"],[1,560,ASH-YHS,4.4,1000,"lin"]], size="medium",
     fx={"glints":[ygl(560, ASH, -1)]})
shot("young", at("l04",12), "forest_ashram",
     [A(x=420, pose="stand", speech=False, adjust=CALM, actions=[["walk",0.0,1.0,{"from":420,"to":520}]])],
     cam=[[0,470,ASH,1.25,FEET+30,"lin"],[1,490,ASH,1.25,FEET+30,"lin"]],
     fx={"glints":[glow("arjuna")]})
shot("old", at("l04",14), "bedchamber",
     [O(x=700, pose="stand", adjust={"nod":18,"lean":10,"brow":0.8}, actions=[["pose",0.1,1.0,{"lean":12,"nod":20},"soft"]])],
     cam=[[0,700,BED,1.8,FEET+20,"lin"],[1,700,BED,1.95,FEET+20,"inout"]],
     fx={"glints":[glow("bhishma")]})
shot("another body", at("l04",16), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.3,0.8,{"nod":-6,"smile":0.5},"soft"]])],
     cam=[[0,540,COS,1.15,FEET+120,"lin"],[1,540,COS,1.35,FEET+120,"inout"]],
     fx={"glints":[glow("arjuna")], "spark":drift([[0,540,COS-HS],[2.0,760,COS-HS-260,{"ease":"inout"}]], size=18)},
     after=[["bloom",0.0,1.4,540,1100,520,0.16]])
# ============ the steady one is not shaken ============
shot("steady", at("l05",0), "seaside_army",
     [K(x=540, pose="stand", actions=[["pose",0.1,0.5,{"smile":0.8,"nod":-3},"soft"]] + BLINK(0.9))],
     cam=[[0,546,SEA-HEAD+4,5.4,820,"lin"],[1,546,SEA-HEAD+4,6.0,820,"inout"]], size="medium",
     fx={"glints":[crown("krishna", size=80, at=[0.3]), glow("krishna")]})
shot("not shaken", at("l05",5), "bedchamber",
     [OSIT(adjust=dict(CALM, nod=8)),
      A(x=650, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.2,0.6,{"nod":4,"smile":0.6},"soft"]])],
     cam=[[0,740,BED,1.9,FEET+40,"lin"],[1,740,BED,2.05,FEET+40,"inout"]], before=[BST],
     fx={"glints":[ogl(), glow("arjuna")]})
# ============ honesty: sadness is allowed; the one inside is the same ============
shot("sad ok", at("l06",0), "forest_ashram",
     [A(x=500, pose="stand", speech=False, adjust=dict(SAD, eye=1.0), actions=[["pose",0.6,0.8,{"nod":10,"brow":-0.6},"soft"]] + BLINK(1.6))],
     cam=[[0,506,ASH-HEAD+4,5.6,820,"lin"],[1,506,ASH-HEAD+4,6.3,820,"inout"]], size="medium",
     fx={"glints":[glow("arjuna")]})
shot("he says", at("l06",6), "seaside_army",
     [K(x=380, pose="stand", speech=False, actions=[["open_palms",0.1,0.8,{},"soft"]]),
      A(x=640, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.4,0.6,{"nod":-4},"soft"]])],
     cam=[[0,520,SEA-150,2.0,1040,"lin"],[1,520,SEA-160,2.2,1040,"inout"]], size="medium",
     fx={"glints":[glow("arjuna"), crown("krishna", at=[0.4])]})
shot("same inside", at("l06",10), "forest_ashram",
     [YA(x=330, pose="stand", adjust=CALM),
      A(x=540, pose="stand", speech=False, adjust=CALM),
      O(x=760, face=-1, pose="stand", adjust=CALM)],
     cam=[[0,545,ASH-HS,1.5,1000,"lin"],[1,545,ASH-HS,1.85,1000,"inout"]],
     fx={"glints":[glow("arjuna"), glow("bhishma"), ygl(330, ASH)]})
# ============ the same person who taught you to walk ============
shot("hands again", at("l07",0), "bedchamber",
     [OSIT(adjust={"nod":16,"lean":5}, actions=tremble(0.0, 1.8, d=5)),
      A(x=640, pose="kneel", speech=False, adjust=dict(CALM, nod=-6), actions=[["pose",0.4,0.9,dict(REACH, smile=0.6),"soft"]])],
     cam=[[0,735,1330,2.7,1040,"lin"],[1,740,1330,2.95,1040,"inout"]], before=[BST], size="medium",
     fx={"glints":[ogl(), glow("arjuna")]})
shot("taught walk", at("l07",7), "forest_ashram",
     [O(x=400, pose="stand", adjust=HAPPY, actions=[["walk",0.0,2.2,{"from":400,"to":560}]]),
      YA(x=520, pose="stand", adjust=HAPPY, actions=[["walk",0.0,2.2,{"from":520,"to":680}]])],
     cam=[[0,470,ASH,1.4,FEET+40,"lin"],[1,620,ASH,1.4,FEET+40,"inout"]],
     fx={"glints":[glow("bhishma"), {**GLOW, "who":"arjuna","joint":"heart"}]})
shot("call tonight", at("l07",11), "bedchamber",
     [A(x=DOOR, pose="stand", speech=False, adjust=dict(CALM, eye=1.0), actions=[["pose",0.3,0.6,{"nod":-4,"smile":0.6,"brow":0.3},"soft"]] + BLINK(1.2))],
     cam=[[0,DOOR+8,BED-HEAD+30,4.6,880,"lin"],[1,DOOR+8,BED-HEAD+30,5.1,880,"inout"]], size="medium",
     fx={"glints":[glow("arjuna"), {"who":"arjuna","joint":"hand","shape":"phone","size":40,"base":0.6,"peak":0.5,"period":1.4,"color":WHITE,"on":[0.9,99]}]})
# ============ verse card (one dark shot) + loop ============
shot("card", at("l08",0,0.86), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,COS,1.5,FEET+170,"lin"],[1,540,COS,1.62,FEET+170,"inout"]], verse_card="l08",
     fx={"glints":[glow("arjuna", gain=1.2)]},
     after=[["bloom",0.0,3.2,540,1100,520,0.14]])
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,712,1290,3.3,1000,"lin"],[0.9,712,1290,3.05,1000,"inout"],[1,712,1290,3.05,1000,"lin"]], "glints":OPEN_FX()}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
