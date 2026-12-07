#!/usr/bin/env python3
"""Short s021 shot plan: "everything falls apart without me" -> Gita 3.27 (all actions are done by nature's qualities;
the ego-deluded one thinks "I am the doer"). Idea-object: a great WHEEL of light (a ring of glints with one bright rim
marker orbiting) turning overhead. Arjuna strains with raised arms as if he turns it; when he lowers them it keeps turning
at the same speed. Never "stop working": he works with a whole heart, he just isn't the axle.
Copied from build_s020 (structure, cameras, acting) and build_s015 (palace_night). Every cut hangs on a real word time."""
import json, sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s021"
FEET = 1425; HEAD = 262
PAL, GLD, SEA, COS = 1470, 1460, 1460, 1450           # floors: palace_night, gold_army, seaside_army, cosmic
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
UP = {"arm_near":[165,12],"arm_far":[165,12],"hn":1,"hf":1}                 # both arms raised, palms up under the wheel
STRAIN = dict(UP, brow=2.6, nod=-8, lean=-2, smile=-0.6)
DOWN = {"arm_near":[4,6],"arm_far":[4,6],"hn":0,"hf":0}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
def shake(t0, t1, k=0.13):                                                    # arms trembling under the load
    out = []; t = t0; i = 0
    while t < t1:
        a = 163 + (3 if i % 2 else -3)
        out.append(["pose", round(t, 2), k, {"arm_near":[a, 14 - (i % 2) * 5], "arm_far":[a - 2, 12 + (i % 2) * 5], "lean":(-2.6 if i % 2 else -1.4)}])
        t += k; i += 1
    return out
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
GOLD = (1.0, 0.86, 0.50); RIM = (1.0, 0.95, 0.74); COOL = (0.80, 0.93, 1.0)
PER = 3.0                                                                     # one turn every 3 s, the same in every shot
def wheel(cx, cy, r, n=22, size=70, mark=48, t0=0.0, base=0.75, dur=12.0, hub=True, **k):
    """ring of glints + one bright rim marker (the spark) orbiting at constant speed (linear keys, 24 per turn)."""
    gl = [dict({"world":[round(cx + r*math.cos(2*math.pi*i/n)), round(cy + 0.92*r*math.sin(2*math.pi*i/n))],"size":size,"base":base,
                "peak":0.25,"period":1.1 + 0.13*(i % 5),"phase":0.17*i,"color":GOLD}, **k) for i in range(n)]
    if hub: gl.append(dict({"world":[cx, cy],"size":size*1.5,"base":base*0.7,"peak":0.2,"period":2.0,"color":RIM}, **k))
    steps = int(dur / PER * 24) + 1; a0 = 2*math.pi*t0/PER
    path = [[round(j*PER/24, 3), round(cx + r*math.cos(a0 + 2*math.pi*j/24)), round(cy + 0.92*r*math.sin(a0 + 2*math.pi*j/24)), {"ease":"lin","flutter":0.6}] for j in range(steps)]
    sp = {"size":mark,"flutter":0.6,"trail":0.55,"color":RIM,"path":path}
    return {"glints":gl, "spark":sp}
def plus(d, glints=(), **k):
    d = dict(d); d["glints"] = list(d["glints"]) + list(glints); d.update(k); return d
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
END5 = [l for l in tl["lines"] if l["id"] == "l05"][0]["end"]
AX = 480                                       # Arjuna's opening mark in the palace
W1 = (AX + 10, PAL - 440)                      # wheel centre above his raised hands

# ============ HOOK (l01): he holds the wheel up, arms shaking ============
shot("holding", 0, "palace_night",
     [A(x=AX, pose="stand", speech=False, adjust=STRAIN, actions=shake(0.0, 8.0))],
     cam=[[0,AX+10,PAL-330,2.7,1080,"lin"],[1,AX+10,PAL-330,3.0,1080,"inout"]], size="medium",
     fx=wheel(*W1, 130, size=80, mark=60), after=[["chamber_fg",-60]])
shot("falls apart", at("l01",8), "palace_night",
     [A(x=AX, pose="stand", speech=False, adjust=dict(STRAIN, eye=1.0), actions=shake(0.0, 3.0, 0.11) + BLINK(1.0))],
     cam=[[0,AX+8,PAL-HEAD-40,4.6,1080,"lin"],[1,AX+8,PAL-HEAD-40,5.2,1080,"inout"]], size="medium",
     fx=wheel(AX+10, PAL-HEAD-130, 95, size=50, mark=52, t0=1.0))
shot("krishna quoted", at("l01",11), "gold_army",
     [K(x=620, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.3,0.6,{"smile":0.9,"nod":4},"soft"],["pose",1.0,0.6,{"arm_near":[62,112],"hn":1},"soft"]]),
      A(x=330, pose="stand", speech=False, adjust=STRAIN, actions=shake(0.0, 4.0))],
     cam=[[0,520,GLD,1.3,FEET,"lin"],[1,470,GLD,1.4,FEET,"inout"]],
     fx=plus(wheel(340, GLD-480, 130, size=70, mark=56, t0=2.0), [{"who":"krishna","joint":"crown","size":110,"base":0.18,"peak":0.7,"period":2.6,"color":COOL}]),
     after=[["dust",1.3,7,30]])
shot("tells himself", at("l01",18), "seaside_army",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=dict(WORRY, **UP), actions=shake(0.0, 3.5, 0.14) + [["pose",1.2,0.4,{"nod":-12,"brow":2.0}]])],
     cam=[[0,560,SEA-420,2.6,900,"lin"],[1,580,SEA-420,2.9,900,"inout"]], size="medium",
     fx=wheel(590, SEA-480, 130, size=74, mark=56, t0=0.5))
# ============ l02: two years, not one day off ============
shot("two years", at("l02",0), "palace_night",
     [A(x=700, face=-1, pose="stand", speech=False, adjust=dict(SAD, **UP), actions=shake(0.0, 4.0, 0.16))],
     cam=[[0,620,PAL,1.25,FEET,"lin"],[1,660,PAL,1.33,FEET,"inout"]],
     fx=wheel(690, PAL-480, 140, size=84, mark=64, t0=1.5), after=[["chamber_fg",-60]])
shot("no day off", at("l02",3), "seaside_army",
     [A(x=500, pose="kneel", speech=False, adjust=dict(SAD, arm_near=[150,30], hn=1), actions=[["pose",0.3,0.8,{"nod":16,"lean":5},"soft"]] + BLINK(1.5))],
     cam=[[0,520,SEA-200,2.1,1000,"lin"],[1,540,SEA-200,1.95,1000,"inout"]], size="medium",
     fx=wheel(520, SEA-430, 110, size=72, mark=56, t0=2.4))
shot("without me", at("l02",7), "palace_night",
     [A(x=AX, pose="stand", adjust=dict(TENSE, eye=1.0), actions=[["pose",0.2,0.4,{"brow":3.0,"nod":4,"lean":3},"quick"]] + BLINK(1.4))],
     cam=[[0,AX+8,PAL-HEAD+4,5.8,1050,"lin"],[1,AX+6,PAL-HEAD+4,6.4,1050,"inout"]], size="medium",
     fx=wheel(AX+8, PAL-HEAD-120, 70, size=40, mark=46, t0=0.3))
# ============ l03: Krishna speaks 3.27 ============
shot("all actions", at("l03",0,0.5), "cosmic",
     [K(x=540, pose="stand", adjust=CALM, actions=[["open_palms",0.3,0.8,{},"soft"],["pose",1.4,0.6,{"smile":0.9,"nod":-3},"soft"]])],
     cam=[[0,540,COS,1.2,FEET+120,"lin"],[1,540,COS,1.35,FEET+120,"inout"]],
     fx=wheel(540, COS-600, 220, size=90, mark=70, t0=0.8), after=[["bloom",0.0,1.6,540,860,480,0.16]])
shot("qualities", at("l03",5), "gold_army",
     [A(x=300, pose="stand", speech=False, adjust=dict(CALM, **DOWN), actions=[["walk",0.0,1.8,{"from":300,"to":420}]]),
      K(x=640, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.6,0.6,{"nod":6},"soft"]])],
     cam=[[0,440,GLD-400,1.9,900,"lin"],[1,460,GLD-400,1.8,900,"inout"]], size="medium",
     fx=wheel(470, GLD-620, 200, n=26, size=90, mark=72, t0=2.3, base=0.5))
shot("are done", at("l03",9), "seaside_army",
     [K(x=640, face=-1, pose="stand", adjust=CALM, actions=[["open_palms",0.2,0.7,{},"soft"]])],
     cam=[[0,560,SEA,1.2,FEET,"lin"],[1,600,SEA,1.28,FEET,"inout"]],
     fx=wheel(480, SEA-640, 250, n=28, size=88, mark=70, t0=1.3, base=0.5))
shot("deluded", at("l03",12), "palace_night",
     [A(x=640, face=-1, pose="stand", speech=False, adjust=STRAIN, actions=shake(0.0, 4.0, 0.12))],
     cam=[[0,630,PAL-330,2.6,1000,"lin"],[1,630,PAL-335,2.9,1000,"inout"]], size="medium",
     fx=wheel(630, PAL-470, 130, size=78, mark=58, t0=0.2), after=[["chamber_fg",-60]])
shot("believes", at("l03",17), "gold_army",
     [K(x=560, pose="stand", actions=[["pose",0.1,0.8,{"smile":1.0,"nod":-4},"soft"]] + BLINK(1.0))],
     cam=[[0,566,GLD-HEAD+4,5.4,1050,"lin"],[1,564,GLD-HEAD+4,6.0,1050,"out"]], size="medium",
     fx=wheel(566, GLD-HEAD-95, 62, size=40, mark=44, t0=1.1))
shot("i am the doer", at("l03",20), "seaside_army",
     [A(x=440, pose="stand", speech=False, adjust=dict(STRAIN, smile=0.4, brow=1.6), actions=shake(0.0, 3.0, 0.13) + [["pose",0.4,0.5,{"nod":-14},"soft"]])],
     cam=[[0,450,SEA-300,2.3,1000,"lin"],[0.3,450,SEA-300,2.7,1000,"whip_in"],[1,450,SEA-305,2.8,1000,"inout"]], size="medium",
     fx=wheel(450, SEA-470, 130, size=74, mark=56, t0=2.6))
# ============ l04: that's the sentence; not praise, delusion ============
shot("the sentence", at("l04",0), "seaside_army",
     [A(x=380, pose="stand", speech=False, adjust=dict(WORRY, **UP), actions=shake(0.0, 4.0, 0.15)),
      K(x=720, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.5,0.6,{"nod":6,"smile":0.6},"soft"]])],
     cam=[[0,470,SEA,1.3,FEET,"lin"],[1,540,SEA,1.38,FEET,"inout"]],
     fx=wheel(385, SEA-480, 130, size=74, mark=56, t0=0.7))
shot("hands insert", at("l04",4), "palace_night",
     [A(x=AX, pose="stand", speech=False, adjust=STRAIN, actions=shake(0.0, 3.0, 0.1))],
     cam=[[0,AX+10,PAL-430,3.2,900,"lin"],[1,AX+10,PAL-440,3.6,900,"inout"]], size="medium",
     fx=wheel(*W1, 130, size=80, mark=62, t0=1.9))
shot("not praise", at("l04",8), "gold_army",
     [K(x=640, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["right_hand",0.3,0.6,{},"big"],["pose",1.2,0.5,{"nod":8,"smile":0.4},"soft"]]),
      A(x=420, pose="stand", speech=False, adjust=dict(WORRY, **UP), actions=shake(0.0, 3.5, 0.15))],
     cam=[[0,530,GLD-260,2.0,1020,"lin"],[1,520,GLD-270,2.2,1020,"inout"]], size="medium",
     fx=wheel(425, GLD-480, 125, size=70, mark=54, t0=0.4))
shot("delusion", at("l04",14), "gold_army",
     [A(x=440, pose="stand", speech=False, adjust=dict(WORRY, eye=1.0), actions=[["pose",0.2,0.5,{"brow":-0.5,"nod":2,"smile":0.2},"soft"]] + BLINK(0.9))],
     cam=[[0,448,GLD-HEAD+4,5.2,1050,"lin"],[1,446,GLD-HEAD+4,5.9,1050,"inout"]], size="medium",
     fx=wheel(448, GLD-HEAD-95, 62, size=40, mark=44, t0=2.2))
# ============ l05: not "quit working"; work fully, just don't think you turn the wheel ============
shot("dont quit", at("l05",0), "gold_army",
     [A(x=520, pose="stand", speech=False, adjust=dict(CALM, **DOWN), actions=[["walk",0.0,2.0,{"from":300,"to":620}],["pose",0.8,0.5,{"smile":0.8},"soft"]])],
     cam=[[0,420,GLD,1.25,FEET,"lin"],[1,600,GLD,1.3,FEET,"inout"]],
     fx=wheel(560, GLD-660, 220, n=28, size=84, mark=66, t0=0.9), after=[["dust",0.4,7,30]])
shot("whole heart", at("l05",7), "seaside_army",
     [A(x=500, pose="stand", speech=False, adjust=dict(HAPPY, **DOWN), actions=[["open_palms",0.2,0.7,{},"soft"],["pose",1.2,0.5,{"nod":-4,"smile":1.0},"soft"]])],
     cam=[[0,510,SEA-170,2.3,960,"lin"],[1,510,SEA-175,2.55,960,"inout"]], size="medium",
     fx=wheel(505, SEA-500, 130, size=70, mark=54, t0=1.6))
shot("lowers arms", at("l05",12), "palace_night",
     [A(x=AX, pose="stand", speech=False, adjust=STRAIN, actions=shake(0.0, 0.3, 0.1) + [["pose",0.35,0.8,dict(DOWN, brow=0.0, nod=6, lean=0, smile=0.4),"soft"],["pose",1.2,0.5,{"nod":-8,"smile":0.8},"soft"]])],
     cam=[[0,AX+10,PAL-380,1.9,980,"lin"],[1,AX+10,PAL-390,1.75,980,"inout"]], size="medium",
     fx=wheel(*W1, 130, size=80, mark=60, t0=0.0), after=[["chamber_fg",-60]])
shot("keeps turning", at("l05",17), "palace_night",
     [A(x=300, pose="stand", speech=False, adjust=dict(HAPPY, **DOWN), actions=[["pose",0.4,0.6,{"nod":-10,"smile":1.0},"soft"]] + BLINK(1.3))],
     cam=[[0,520,PAL,1.15,FEET,"lin"],[1,500,PAL,1.22,FEET,"inout"]],
     fx=wheel(560, PAL-640, 260, n=30, size=92, mark=74, t0=0.4, base=0.5), after=[["chamber_fg",-60]])
# ============ verse card (one dark shot) + loop ============
shot("card", round((END5 + 0.03) * 60) / 60, "cosmic",
     [K(x=540, pose="stand", speech=False, actions=[["namaste",0.4,1.0,{},"soft"]])],
     cam=[[0,540,COS,1.5,FEET+170,"lin"],[1,540,COS,1.62,FEET+170,"inout"]], verse_card="l06",
     fx=wheel(540, 1180, 90, n=16, size=40, mark=30, base=0.3, hub=False), after=[["bloom",0.0,3.2,540,1100,520,0.2]])
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = dict(wheel(*W1, 130, size=80, mark=60), cam=[[0,AX+10,PAL-330,3.1,1080,"lin"],[0.9,AX+10,PAL-330,2.7,1080,"inout"],[1,AX+10,PAL-330,2.7,1080,"lin"]])
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
