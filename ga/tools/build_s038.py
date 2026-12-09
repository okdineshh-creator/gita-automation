#!/usr/bin/env python3
"""Short s038 (ENGLISH): seven a.m. Monday, and you want to quit everything? -> Gita 5.1-5.2
(Arjuna: renouncing action or the yoga of action, which is better? Krishna: both lead to the highest bliss; of the two
the yoga of action is better). Card shows 5.2.
Idea-object: a FAR PEAK OF LIGHT, a tall white triangle glowing on the horizon (screen-locked, so however far he walks
it never comes nearer). The ranks (gold army lights, about half brightness) are always screen-RIGHT; the peak screen-LEFT.
He walks LEFT toward it; on "better" he turns back RIGHT to the ranks and the same white light is in his own hands;
the peak fades. Renunciation in 5.1-5.2 is a spiritual path, not a resignation letter (the narrator says so).
Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s038"
FEET = 1425; HEAD = 262
GA, FC, BF, CO = 1470, 1460, 1462, 1450            # floors: gold_army forest_clearing battlefield cosmic
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
def rel(cl, cw, line, word, lead=0.06): return round(W[line][word] - (W[cl][cw] - lead), 2)
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
G = lambda who, **k: {"character":who,"scale":2.0,"speech":False, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
LONG = {"brow":1.2,"smile":0.3,"nod":-6}             # longing gaze up at the far peak
HEADUP = {"smile":0.8,"nod":-6,"brow":0.2}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
REACH = {"arm_near":[82,12],"hn":1}                  # arm out toward the peak
CUP = {"arm_near":[40,90],"hn":1}                    # one palm up at chest height, the light lying in it
OFFER = {"arm_near":[84,14],"arm_far":[84,14],"hn":1,"hf":1}     # both hands out, palms up
DOWN = {"arm_near":[10,10],"hn":0}
KPALM = {"arm_near":[80,16],"hn":1}
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
WHITE = (0.94, 0.97, 1.0); GOLD = (1.0, 0.80, 0.42); COOL = (0.80, 0.93, 1.0)
def peak(sx=250, sy=820, w=280, h=350, z=1.0, gain=1.5, on=None, rows=11):
    """the far peak of light: a tall white triangle locked to the SCREEN (it never comes nearer), apex up, base on sy.
    z = the shot's zoom (glint sizes grow with zoom**0.55; divide it out so the peak is the same size in every shot)."""
    zs = z ** 0.55; out = []
    for r in range(rows):
        f = r / (rows - 1); y = sy - h * f; half = w / 2 * (1 - f) + 6
        n = max(1, int(round(2 * half / 24)))
        for i in range(n):
            x = sx - half + (2 * half) * (i + 0.5) / n
            out.append({"world":[0, 0],"screen":[x, y],"size":round(105 / zs),"base":0.62 + 0.25 * f,"peak":0.05,"period":3.3,
                        "phase":(i * 0.37 + r * 0.21) % 1,"color":WHITE,"gain":gain})
    out.append({"world":[0, 0],"screen":[sx, sy - h * 0.62],"size":round(70 / zs),"base":0.9,"peak":0.5,"period":2.6,"color":WHITE,"gain":gain})  # apex star
    out.append({"world":[0, 0],"screen":[sx, sy - h * 0.38],"size":round(w * 1.5 / zs),"base":0.30,"peak":0.04,"period":4.0,"color":COOL,"gain":gain})  # halo
    if on:
        for g in out: g["on"] = list(on)
    return out
def hand(size=60, gain=1.7, halo=2.6, on=None, at_=(), dx=4, dy=-12):
    """the same white light, now in his own hand"""
    g = {"who":"arjuna","joint":"hand","dx":dx,"dy":dy,"size":size,"base":0.95,"peak":0.45,"period":2.2,"color":WHITE,"gain":gain}
    h = dict(g, size=round(size*halo), base=0.32, peak=0.10, gain=1.0)
    out = [g, h]
    for x in out:
        if on: x["on"] = list(on)
        if at_: x["at"] = list(at_); x["flash"] = 0.7
    return out
def army(xs, y, size=90, base=0.24, **k):
    """the ranks: gold lights at about half the peak's brightness, always screen-right"""
    return [dict({"world":[x, y + (i % 3)*18],"size":size,"base":base,"peak":0.12,"period":3.0,"phase":i*0.27,"color":GOLD}, **k) for i, x in enumerate(xs)]
def crown(who, **k): return dict({"who":who,"joint":"crown","size":110,"base":0.18,"peak":0.6,"period":2.6,"color":COOL}, **k)
RX = [700, 790, 880, 970, 1060]                      # army light x (world) on the right

# ============ HOOK (gold_army dawn): 7 a.m. Monday; back to the ranks, eyes on the far peak ============
OPEN_CAM = [[0,470,GA-230,3.0,1000,"lin"],[1,478,GA-230,3.2,1000,"inout"]]
OPEN_CAST = lambda: [A(x=520, face=-1, pose="stand", speech=False, adjust=LONG, actions=BLINK(1.0) + [["pose",1.6,0.6,{"nod":-10,"brow":1.6},"soft"]])]
OPEN_FX = lambda: {"glints":peak(220, 820, z=3.0) + army([640, 700], GA - 200, 110, base=0.22)}
shot("peak", 0, "gold_army", OPEN_CAST(), cam=OPEN_CAM, fx=OPEN_FX(), size="medium")
shot("quit", at("l01",7), "gold_army",
     [A(x=500, face=-1, pose="stand", speech=False, adjust=dict(TENSE, eye=1.0), actions=[["pose",0.3,0.5,{"nod":-8,"brow":2.0},"soft"]] + BLINK(0.9))],
     cam=[[0,492,GA-HEAD+20,6.0,900,"lin"],[1,492,GA-HEAD+20,5.6,900,"out"]],
     fx={"glints":peak(170, 700, w=200, h=270, z=6.0, gain=0.9)}, size="closeup")
# ============ resign. move to the hills. open a cafe. (he turns his back on the ranks and walks left) ============
shot("resign", at("l02",0), "gold_army",
     [A(x=640, face=-1, pose="stand", speech=False, adjust=dict(WORRY), actions=[["walk",0.2,1.0,{"from":640,"to":540}]]),
      G("dhrishtadyumna", x=790, pose="stand")],
     cam=[[0,640,GA,2.5,1600,"lin"],[1,600,GA-10,2.6,1600,"inout"]],
     fx={"glints":peak(200, 860, z=2.1) + army(RX, GA - 150, 100)}, size="wide")
shot("hills", at("l02",1), "forest_clearing",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=dict(HAPPY), actions=[["walk",0.0,1.2,{"from":600,"to":500}]])],
     cam=[[0,560,FC,2.6,1610,"lin"],[1,510,FC-10,2.7,1610,"inout"]],
     fx={"glints":peak(250, 840, z=2.2)}, size="wide")
shot("cafe", at("l02",5), "forest_clearing",
     [A(x=520, face=-1, pose="stand", speech=False, adjust=dict(HAPPY, **REACH), actions=BLINK(0.4) + [["pose",0.6,0.5,{"smile":1.0,"nod":-6},"soft"]])],
     cam=[[0,470,FC-210,3.4,980,"lin"],[1,460,FC-212,3.7,980,"inout"]],
     fx={"glints":peak(210, 780, z=3.4)}, size="medium")
# ============ Arjuna wanted out too: he walks and walks; the peak stays the same size ============
shot("wanted out", at("l03",0), "battlefield",
     [A(x=700, face=-1, pose="stand", speech=False, adjust=WORRY, actions=[["walk",0.0,1.7,{"from":700,"to":520}]])],
     cam=[[0,690,BF,2.4,1580,"lin"],[1,520,BF-10,2.4,1580,"inout"]],
     fx={"glints":peak(190, 740, z=2.4)}, size="full")
shot("asked krishna", at("l03",4), "forest_clearing",
     [K(x=640, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["walk",0.0,0.8,{"from":700,"to":640}]] + BLINK(1.0)),
      A(x=400, pose="stand", speech=False, adjust=WORRY)],
     cam=[[0,520,FC,1.8,1560,"lin"],[1,520,FC-10,1.95,1560,"inout"]],
     fx={"glints":[crown("krishna", size=90, base=0.14)] + peak(170, 760, w=180, h=240, z=1.8, gain=0.7)}, size="full")
# ============ Arjuna asks (5.1) ============
shot("arjuna asks", at("l04",0), "forest_clearing",
     [A(x=470, pose="stand", adjust=WORRY, actions=BLINK(0.6) + [["pose",0.9,0.5,{"brow":1.8,"nod":4},"soft"]])],
     cam=[[0,478,FC-HEAD+30,5.6,880,"lin"],[1,478,FC-HEAD+30,6.1,880,"inout"]],
     fx={"glints":[{"world":[300, FC - 330],"size":200,"base":0.22,"peak":0.06,"period":4,"color":COOL}]}, size="closeup")
shot("renouncing", at("l04",3), "forest_clearing",
     [A(x=560, face=-1, pose="stand", adjust=dict(WORRY, **REACH)),
      K(x=715, face=-1, pose="stand", speech=False, adjust=CALM)],
     cam=[[0,560,FC-200,2.5,980,"lin"],[1,540,FC-205,2.7,980,"inout"]],
     fx={"glints":peak(190, 800, z=2.5)}, size="medium")
shot("yoga of action", at("l04",8), "forest_clearing",
     [A(x=430, pose="stand", adjust=dict(WORRY, arm_near=[60,40], hn=1)),
      K(x=640, face=-1, pose="stand", speech=False, adjust=CALM, actions=BLINK(0.5))],
     cam=[[0,530,FC,1.6,1500,"lin"],[1,535,FC-10,1.7,1500,"inout"]],
     fx={"glints":army([820, 900, 980], FC - 140, 90, base=0.22) + [crown("krishna", size=90, base=0.14)]}, size="full")
shot("which better", at("l05",0), "battlefield",
     [A(x=520, face=-1, pose="stand", adjust=TENSE, actions=[["pose",0.4,0.5,{"brow":2.4,"nod":6},"soft"]])],
     cam=[[0,500,BF-190,3.3,960,"lin"],[1,505,BF-195,3.6,960,"inout"]],
     fx={"glints":peak(200, 760, w=210, h=280, z=3.3, gain=0.85) + army([740, 820], BF - 170, 100)}, size="medium")
shot("for certain", at("l05",7), "battlefield",
     [A(x=500, pose="stand", adjust=dict(TENSE, eye=1.0), actions=[["pose",0.2,0.5,{"nod":-4,"brow":2.6},"soft"]])],
     cam=[[0,508,BF-HEAD+24,6.4,860,"lin"],[1,508,BF-HEAD+24,6.0,860,"out"]],
     fx={"glints":[crown("arjuna", size=80, base=0.10, dx=60)]}, size="closeup")
# ============ Krishna (5.2): both lead to the highest bliss ============
shot("both paths", at("l06",0), "cosmic",
     [K(x=540, pose="stand", adjust=CALM, actions=[["open_palms",0.3,0.9,{},"soft"]] + BLINK(1.6))],
     cam=[[0,540,CO-200,2.6,960,"lin"],[1,540,CO-205,2.85,960,"inout"]],
     fx={"glints":[crown("krishna")]}, size="medium")
shot("both lead", at("l06",7), "battlefield",
     [A(x=540, pose="stand", speech=False, adjust=dict(WORRY, nod=2), actions=BLINK(0.5))],
     cam=[[0,540,BF,2.4,1560,"lin"],[1,540,BF-10,2.5,1560,"inout"]],
     fx={"glints":peak(200, 840, z=1.85) + army([830, 910, 990], BF - 140, 100, base=0.30)}, size="wide")
shot("highest bliss", at("l06",11), "battlefield",
     [K(x=600, face=-1, pose="stand", adjust=dict(CALM, smile=0.9), actions=BLINK(0.4))],
     cam=[[0,588,BF-HEAD+28,5.2,900,"lin"],[1,588,BF-HEAD+28,5.6,900,"inout"]],
     fx={"glints":[crown("krishna", size=90, base=0.16)]}, size="closeup")
# ============ BIG MOMENT: "better" -> he turns back to the ranks, the white light is in his own hands ============
BT = rel("l07",0,"l07",9)                                              # "better", shot-relative
shot("of the two", at("l07",0), "battlefield",
     [A(x=545, face=-1, pose="stand", speech=False, adjust=dict(LONG, **DOWN), actions=BLINK(0.8) + [["pose",BT-0.3,0.45,dict(CALM, face=1, **CUP),"soft"]]),
      K(x=760, face=-1, pose="stand", adjust=CALM)],
     cam=[[0,580,BF-195,2.5,980,"lin"],[1,585,BF-195,2.5,980,"lin"]],
     fx={"glints":peak(165, 700, w=240, h=300, z=2.5, on=[-1, BT + 0.15]) + hand(110, gain=2.0, halo=3.0, on=[BT - 0.2, 99], at_=[BT])},
     size="medium", after=[["bloom",BT,1.6,480,1000,480,0.26]])
shot("renouncing action", at("l07",12), "battlefield",
     [A(x=520, pose="stand", speech=False, adjust=dict(HAPPY, **CUP), actions=BLINK(0.4))],
     cam=[[0,520,BF-HEAD+60,4.3,960,"lin"],[1,522,BF-HEAD+60,4.6,960,"inout"]],
     fx={"glints":hand(58)}, size="insert")
# ============ honesty: a path, not a resignation letter; nothing about jobs ============
shot("he meant", at("l08",0), "gold_army",
     [A(x=380, pose="stand", speech=False, adjust=dict(CALM, **CUP), actions=[["walk",0.0,2.0,{"from":380,"to":540}]])],
     cam=[[0,470,GA,2.4,1600,"lin"],[1,560,GA-10,2.5,1600,"inout"]],
     fx={"glints":hand(70, halo=3.2, gain=1.9) + army(RX, GA - 150, 100)}, size="wide")
shot("resignation letter", at("l08",6), "gold_army",
     [A(x=520, pose="stand", speech=False, adjust=dict(CALM, **OFFER), actions=[["pose",0.4,0.5,{"nod":4},"soft"]])],
     cam=[[0,565,GA-205,4.6,1000,"lin"],[1,568,GA-205,5.0,1000,"inout"]],
     fx={"glints":hand(56)}, size="insert")
shot("never said", at("l09",0), "gold_army",
     [K(x=600, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.3,0.5,{"nod":6,"smile":0.9},"soft"]] + BLINK(1.3)),
      A(x=380, pose="stand", speech=False, adjust=dict(CALM, **CUP))],
     cam=[[0,520,GA-190,2.4,1000,"lin"],[1,530,GA-195,2.6,1000,"inout"]],
     fx={"glints":hand(54) + [crown("krishna", size=90, base=0.14)]}, size="medium")
# ============ my reading: the peace can start right here, in the work ============
shot("my reading", at("l10",0), "gold_army",
     [A(x=500, pose="stand", speech=False, adjust=dict(HEADUP, **CUP), actions=BLINK(0.4) + [["pose",0.8,0.6,{"smile":1.0,"nod":-8},"soft"]])],
     cam=[[0,508,GA-HEAD+40,5.0,880,"lin"],[1,508,GA-HEAD+40,5.4,880,"inout"]],
     fx={"glints":hand(52, gain=1.6)}, size="closeup")
shot("right here", at("l10",6), "gold_army",
     [A(x=480, pose="stand", speech=False, adjust=dict(HEADUP, **CUP)),
      G("dhrishtadyumna", x=720, face=-1, pose="stand", adjust={"smile":0.6})],
     cam=[[0,600,GA,2.4,1600,"lin"],[1,610,GA-10,2.5,1600,"inout"]],
     fx={"glints":hand(72, halo=3.2, gain=1.9) + army([860, 920], GA - 150, 100)}, size="wide")
# ============ verse card (plain dark) + loop ============
shot("card", at("l11",0,1.1), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,FEET+170,"lin"],[1,540,CO,1.62,FEET+170,"inout"]], verse_card="l11",
     fx={"spark":{"size":22,"color":WHITE,"flutter":2,"trail":0.2,"gain":0.8,"path":[[0,560,1150],[7.5,600,900,{"ease":"inout"}]]}}, after=[["bloom",0.0,3.2,540,1100,520,0.14]])
S.append({"name":"loop","at": round((TL["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,478,GA-230,3.2,1000,"lin"],[0.9,470,GA-230,3.0,1000,"inout"],[1,470,GA-230,3.0,1000,"lin"]],
              "glints":peak(220, 820, z=3.0) + army([640, 700], GA - 200, 110, base=0.22)}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
