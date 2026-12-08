#!/usr/bin/env python3
"""Short s030 shot plan: trying to change someone -> Gita 3.33 (beings follow their own nature; what will force achieve?).
Idea-object: a COMPASS NEEDLE OF LIGHT at the chest, a short two-tone bar (gold tip, blue tail) around a white pivot.
Frame 1: split set, Arjuna lectures a calm figure; he pushes that figure's needle the other way and it swings straight back.
In the last shots Arjuna finds the same kind of needle at his own chest. The lectured figure is an unnamed modern
illustration, not a Mahabharata event. Voice recorded first; every cut hangs on a real word time."""
import json, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s030"
FEET = 1425; HEAD = 262
SP, FA, BF, CO = 1462, 1450, 1458, 1450     # floors: split, forest_ashram, battlefield, cosmic
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
M = lambda **k: {"character":"dhrishtadyumna","scale":2.0,"speech":False, **k}     # the unnamed person being lectured
DOG = lambda **k: {"character":"dog","scale":2.0,"speech":False, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
POINT = {"arm_near":[86,4],"hn":1}; PUSH = {"arm_near":[78,22],"hn":1}; CHEST = {"arm_near":[20,120],"hn":1}
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
GOLD = (1.0, 0.84, 0.45); BLUE = (0.55, 0.78, 1.0); WHITE = (1.0, 0.97, 0.92); COOL = (0.80, 0.93, 1.0)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6}, **k)
def heart(who, dx=0, dy=0): return {"who":who,"joint":"heart","dx":dx,"dy":dy}
def needle(c, ang, big=1.0, on=None, at_=None, base=0.9, halo=True, z=2.6):
    """the compass needle of light: gold tip half, blue tail half, white pivot; ang in degrees (0 = right, 90 = up).
    c = heart(...) for a tracked figure or [x, y] world coords."""
    out = []; ca, sa = math.cos(math.radians(ang)), -math.sin(math.radians(ang))
    def put(r, **g):
        if isinstance(c, dict): d = dict(c, dx=round(c.get("dx", 0) + r * ca, 1), dy=round(c.get("dy", 0) + r * sa, 1))
        else: d = {"world":[round(c[0] + r * ca, 1), round(c[1] + r * sa, 1)]}
        d.update(g); return d
    nt = max(7, round(9 * (z / 2.6) ** 0.45)); nb = max(4, round(nt * 0.55))    # denser points in close-ups -> a solid bar
    LT, LB = 40.0 * big, 22.0 * big
    for i in range(1, nt + 1):
        u = i / nt
        out.append(put(LT * u, size=(30 - 12 * u) * big, base=base, peak=0.1, period=3.1, phase=0.05 * i, color=GOLD, gain=3.2))
    for i in range(1, nb + 1):
        u = i / nb
        out.append(put(-LB * u, size=(26 - 10 * u) * big, base=base, peak=0.1, period=3.1, phase=0.05 * i, color=BLUE, gain=2.8))
    out.append(put(LT + 3 * big, size=40 * big, base=1.0, peak=0.5, period=1.3, color=GOLD, gain=3.0))      # the bright tip
    out.append(put(0, size=40 * big, base=1.0, peak=0.4, period=1.6, color=WHITE, gain=3.0))                 # pivot
    if halo: out.append(put(0, size=150 * big, base=0.4, peak=0.2, period=2.2, color=GOLD))
    for g in out:
        if on: g["on"] = on
    if at_: out[-2 if halo else -1].update({"at":at_, "flash":0.5})
    return out
def swing(c, keys, big=1.0, **k):
    """needle that jumps through angles: keys = [[t, ang], ...] (shot-relative); each angle shows until the next key."""
    out = []
    for n, (t, a) in enumerate(keys):
        t1 = keys[n + 1][0] + 0.05 if n + 1 < len(keys) else 99
        out += needle(c, a, big, on=[t if n else -1, t1], halo=False, **k)
    out.append(needle(c, keys[0][1], big)[-1])          # one steady halo at the pivot
    return out
OWN = 55; PUSHED = 140; AOWN = 125          # the person's own direction, pushed direction, Arjuna's own direction
BACK = lambda t: [[t, PUSHED], [t + 0.35, 118], [t + 0.5, 92], [t + 0.65, 68], [t + 0.8, OWN]]   # swings straight back
def star(path, **k): return dict({"size":22,"trail":0.5,"color":WHITE,"path":path}, **k)
KH = lambda dx=30, dy=-44: {"who":"krishna","joint":"hand","dx":dx,"dy":dy}
AX, MX = 430, 600      # opening staging on the split set: Arjuna left, the person right

# ============ HOOK: he lectures; pushes the needle; it swings straight back ============
OPEN_CAST = lambda: [A(x=AX, pose="stand", speech=False, adjust=dict(TENSE, eye=1.0, **POINT),
                       actions=[["pose",0.5,0.3,{"nod":6,"brow":2.5}],["pose",0.8,0.3,{"nod":12}],["pose",1.0,0.4,PUSH,"soft"],["pose",1.9,0.5,POINT,"soft"]]),
                     M(x=MX, face=-1, pose="stand", adjust=CALM, actions=[["pose",0.6,0.5,{"nod":6},"soft"],["pose",1.2,0.5,{"nod":-2},"soft"]])]
OPEN_CAM = [[0,515,SP-160,2.55,1000,"lin"],[1,520,SP-160,2.75,1000,"inout"]]
shot("lecture", 0, "split", OPEN_CAST(), cam=OPEN_CAM, size="medium",
     fx={"glints":swing(heart("dhrishtadyumna"), [[0, OWN]] + BACK(1.25), big=1.5)})
shot("same as ever", at("l01",8), "split",
     [M(x=MX, face=-1, pose="stand", adjust=CALM, actions=[["pose",0.2,0.6,{"smile":0.9,"nod":4},"soft"],["pose",0.9,0.14,{"eye":0.0}],["pose",1.04,0.16,{"eye":1.0}]])],
     cam=[[0,MX+6,SP-HEAD+30,5.2,840,"lin"],[1,MX+6,SP-HEAD+30,5.7,840,"inout"]], size="medium",
     fx={"glints":needle(heart("dhrishtadyumna"), OWN, 1.15, z=5.5)})
CH = [660,1.0]
shot("krishna asked", at("l01",15), "battlefield",
     [A(x=400, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.6,0.7,{"nod":12,"brow":2.0},"soft"]]),
      K(x=690, support="chariot", pose="reins", speech=False, actions=[["pose",0.8,0.6,{"nod":6},"soft"]])],
     cam=[[0,620,BF,1.45,FEET,"lin"],[1,450,BF,1.3,FEET,"inout"]], chariot=CH,
     fx={"glints":[crown("krishna", color=COOL, size=150, base=0.35, at=[0.5])]},
     after=[["dust",1.3,7,30],["grass",1.5,3,1545,-300,1400,7,2.0]])
shot("blunt question", at("l01",19), "battlefield",
     [K(x=660, support="chariot", face=-1, pose="listen", speech=False, actions=[["pose",0.1,0.8,{"smile":0.6,"nod":4},"soft"],["pose",1.2,0.14,{"eye":0.0}],["pose",1.36,0.16,{"eye":1.0}]])],
     cam=[[0,640,BF-190,3.0,960,"lin"],[1,640,BF-195,3.3,960,"inout"]], chariot=CH, size="medium",
     fx={"glints":[crown("krishna", color=COOL, at=[0.6])]})
shot("force", at("l01",24), "split",
     [A(x=500, pose="stand", speech=False, adjust=dict(TENSE, **POINT), actions=[["pose",0.15,0.3,PUSH,"soft"],["pose",1.2,0.5,{"arm_near":[20,30],"hn":0},"soft"]]),
      M(x=610, face=-1, pose="stand", adjust=CALM)],
     cam=[[0,590,SP-205,4.0,960,"lin"],[0.25,585,SP-205,4.3,960,"whip_in"],[1,585,SP-205,4.4,960,"inout"]], size="medium",
     fx={"blur_q":1,"glints":swing(heart("dhrishtadyumna"), [[0, OWN]] + BACK(0.35), big=1.2, z=4.3)})
# ============ explained a hundred times; they nod; same as ever ============
shot("hundred times", at("l02",0), "forest_ashram",
     [A(x=420, pose="stand", speech=False, adjust=WORRY, actions=[["open_palms",0.1,0.6,{},"big"],["pose",0.9,0.5,dict(POINT, nod=6),"soft"],["open_palms",1.6,0.5,{},"soft"]]),
      M(x=640, face=-1, pose="stand", adjust=CALM, actions=[["pose",0.5,0.4,{"nod":8}],["pose",0.9,0.4,{"nod":-2}]])],
     cam=[[0,500,FA,1.25,FEET+40,"lin"],[1,530,FA,1.35,FEET+40,"inout"]],
     fx={"glints":needle(heart("dhrishtadyumna"), OWN, 2.0)})
shot("they nod", at("l02",3), "forest_ashram",
     [M(x=640, face=-1, pose="stand", adjust=CALM, actions=[["pose",0.1,0.3,{"nod":12}],["pose",0.4,0.3,{"nod":0}],["pose",0.7,0.3,{"nod":12}],["pose",1.0,0.3,{"nod":2,"smile":0.9}]])],
     cam=[[0,620,FA-170,3.0,980,"lin"],[1,625,FA-175,3.3,980,"inout"]], size="medium",
     fx={"glints":needle(heart("dhrishtadyumna"), OWN, 1.2)})
shot("vahi ka vahi", at("l02",7), "forest_ashram",
     [A(x=470, pose="stand", speech=False, adjust=dict(SAD, eye=1.0), actions=[["pose",0.2,0.7,{"brow":2.5,"nod":16,"lean":5},"soft"],["pose",0.8,0.14,{"eye":0.0}],["pose",0.96,0.2,{"eye":1.0}]]),
      M(x=600, face=-1, pose="stand", adjust=CALM)],
     cam=[[0,505,FA-HEAD+20,3.9,860,"lin"],[1,500,FA-HEAD+20,4.2,860,"inout"]], size="medium",
     fx={"glints":needle(heart("dhrishtadyumna"), OWN, 1.2, z=4.0)})
# ============ Krishna: even the wise follow their nature; what will force achieve ============
shot("even the wise", at("l03",0), "cosmic",
     [K(x=540, pose="stand", actions=[["open_palms",0.2,0.8,{},"soft"],["pose",1.1,0.5,{"nod":-4,"smile":0.6}]])],
     cam=[[0,540,CO-200,2.3,900,"lin"],[1,540,CO-215,2.7,900,"inout"]], size="medium",
     fx={"glints":[crown("krishna", color=COOL, at=[0.6])], "spark":star([[0,KH(10,-60)],[2.0,KH(10,-70)]], size=18, trail=0.1)},
     after=[["bloom",0.4,1.2,540,1000,460,0.18]])
shot("own nature", at("l03",3), "battlefield",
     [A(x=420, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.5,0.7,{"nod":2,"brow":0.6},"soft"]]),
      K(x=660, support="chariot", face=-1, pose="listen", actions=[["right_hand",0.3,0.6,{},"soft"]])],
     cam=[[0,535,BF-190,2.5,900,"lin"],[1,540,BF-200,2.75,900,"inout"]], chariot=CH, size="medium",
     fx={"glints":[crown("krishna", color=COOL, size=130, at=[0.4])]})
DN = [420, FA-60]       # the dog's chest (world): placed from a --debug still
shot("all beings", at("l03",10), "forest_ashram",
     [DOG(x=400), M(x=640, face=-1, pose="stand", adjust=CALM, actions=[["pose",0.4,0.8,{"nod":-4,"smile":0.8},"soft"]])],
     cam=[[0,500,FA,1.3,FEET+40,"lin"],[1,520,FA,1.42,FEET+40,"inout"]],
     fx={"glints":needle(heart("dhrishtadyumna"), OWN, 2.0) + needle(DN, 30, 1.6)})
shot("follow nature", at("l03",15), "forest_ashram",
     [M(x=600, face=-1, pose="stand", adjust=CALM, actions=[["pose",0.3,0.8,{"nod":6},"soft"]])],
     cam=[[0,592,FA-200-12,6.0,960,"lin"],[1,592,FA-200-12,6.4,960,"inout"]], size="insert",
     fx={"glints":needle(heart("dhrishtadyumna"), OWN, 1.1, at_=[0.5], z=6.2)})
shot("what will force", at("l03",18), "battlefield",
     [K(x=560, pose="stand", actions=[["pose",0.1,0.6,{"smile":1.0,"nod":-4},"soft"],["pose",0.9,0.14,{"eye":0.0}],["pose",1.04,0.16,{"eye":1.0}]])],
     cam=[[0,566,BF-HEAD+4,5.6,800,"lin"],[1,566,BF-HEAD+4,6.2,800,"inout"]], size="medium",
     fx={"glints":[crown("krishna", color=COOL, size=110, base=0.3, at=[0.4])]})
# ============ honesty: not 'people never change', not 'take hurt'; everyone, you first ============
shot("notice", at("l04",0), "battlefield",
     [A(x=440, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.4,0.8,{"nod":4,"brow":0.6},"soft"]]),
      K(x=640, face=-1, pose="stand", actions=[["open_palms",0.3,0.7,{},"soft"]])],
     cam=[[0,540,BF,1.6,FEET,"lin"],[1,540,BF,1.75,FEET,"inout"]],
     fx={"glints":[crown("krishna", color=COOL, size=150, base=0.35, at=[0.6])]}, after=[["dust",1.3,7,30]])
shot("never change", at("l04",7), "split",
     [M(x=560, pose="stand", adjust=CALM, actions=[["pose",0.3,0.9,{"nod":-4,"smile":0.6},"soft"]])],
     cam=[[0,545,SP-170,2.9,980,"lin"],[1,550,SP-175,3.2,980,"inout"]], size="medium",
     fx={"glints":needle(heart("dhrishtadyumna"), 180 - OWN, 1.2)})
shot("taking hurt", at("l04",11), "split",
     [M(x=420, pose="stand", adjust=CALM), A(x=620, face=-1, pose="stand", speech=False, adjust=dict(CALM, brow=0.8), actions=[["pose",0.3,0.7,{"nod":-6,"lean":0},"soft"]])],
     cam=[[0,518,SP-150,2.15,1000,"lin"],[1,512,SP-150,2.35,1000,"inout"]], size="medium",
     fx={"glints":needle(heart("dhrishtadyumna"), 180 - OWN, 1.6, z=2.3)})
shot("krishna says", at("l04",15), "battlefield",
     [K(x=560, pose="stand", actions=[["right_hand",0.2,0.6,{},"big"],["pose",0.9,0.5,{"smile":0.6,"nod":4}]])],
     cam=[[0,575,BF-200,2.4,900,"lin"],[1,580,BF-215,2.85,900,"inout"]], size="medium",
     fx={"glints":[crown("krishna", color=COOL, at=[0.5])], "spark":star([[0,KH(20,-50)],[1.2,KH(20,-56)]], size=16, trail=0.1)})
shot("everyone", at("l04",18), "cosmic",
     [A(x=430, pose="stand", speech=False, adjust=CALM), M(x=650, face=-1, pose="stand", adjust=CALM)],
     cam=[[0,540,CO,1.2,FEET+60,"lin"],[1,540,CO,1.32,FEET+60,"inout"]],
     fx={"glints":needle(heart("dhrishtadyumna"), OWN, 2.0) + needle(heart("arjuna"), AOWN, 2.0, base=0.25, halo=False)},
     after=[["bloom",0.3,1.2,540,1000,500,0.14]])
shot("you first", at("l04",25), "split",
     [A(x=520, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.2,0.6,{"nod":18,"brow":1.4},"soft"],["pose",0.9,0.14,{"eye":0.0}],["pose",1.04,0.16,{"eye":1.0}]])],
     cam=[[0,520,SP-180,3.1,960,"lin"],[1,520,SP-185,3.4,960,"inout"]], size="medium",
     fx={"glints":needle(heart("arjuna"), AOWN, 1.3, at_=[0.3])})
# ============ the needle you push in them... there's one in you ============
shot("pushing", at("l05",0), "split",
     [M(x=460, pose="stand", adjust=CALM), A(x=600, face=-1, pose="stand", speech=False, adjust=dict(TENSE, **POINT), actions=[["pose",0.3,0.3,PUSH,"soft"],["pose",1.6,0.5,{"arm_near":[20,30],"hn":0,"brow":1.0},"soft"]])],
     cam=[[0,530,SP-170,2.6,980,"lin"],[1,525,SP-175,2.85,980,"inout"]], size="medium",
     fx={"glints":swing(heart("dhrishtadyumna"), [[0, 180 - OWN], [0.5, 180 - PUSHED], [0.85, 62], [1.0, 88], [1.15, 112], [1.3, 180 - OWN]], big=1.3)})
shot("one like it", at("l05",9), "forest_ashram",
     [A(x=520, pose="stand", speech=False, adjust=WORRY, actions=[["pose",0.2,0.6,{"nod":16},"soft"]])],
     cam=[[0,512,FA-200-12,6.0,960,"lin"],[1,512,FA-200-12,6.5,960,"inout"]], size="insert",
     fx={"glints":needle(heart("arjuna"), AOWN, 1.1, at_=[0.4], z=6.2)})
shot("in you too", at("l05",13), "forest_ashram",
     [A(x=520, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.1,0.6,CHEST,"soft"],["pose",0.7,0.6,{"nod":10,"smile":0.6},"soft"]])],
     cam=[[0,440,FA,1.6,FEET,"lin"],[1,510,FA,1.75,FEET,"inout"]],
     fx={"glints":needle(heart("arjuna"), AOWN, 2.0)})
shot("look first", at("l05",17), "split",
     [A(x=520, pose="stand", speech=False, adjust=dict(CALM, eye=1.0), actions=[["pose",0.2,0.8,{"nod":6,"smile":1.0},"soft"],["pose",1.2,0.14,{"eye":0.0}],["pose",1.34,0.16,{"eye":1.0}]])],
     cam=[[0,528,SP-HEAD+30,5.3,840,"lin"],[1,528,SP-HEAD+30,5.9,840,"inout"]], size="medium",
     fx={"glints":needle(heart("arjuna"), AOWN, 1.15, z=5.6)})
# ============ verse card (one dark shot) + loop ============
shot("card", at("l06",0,0.5), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,FEET+170,"lin"],[1,540,CO,1.62,FEET+170,"inout"]], verse_card="l06",
     fx={"spark":star([[0,560,1150],[7.5,600,900,{"ease":"inout"}]], size=22, flutter=2, color=GOLD)}, after=[["bloom",0.0,3.2,540,1100,520,0.16]])
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,520,SP-160,2.75,1000,"lin"],[0.9,515,SP-160,2.55,1000,"inout"],[1,515,SP-160,2.55,1000,"lin"]],
              "glints":needle(heart("dhrishtadyumna"), OWN, 1.5)}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
