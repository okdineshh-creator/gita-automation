#!/usr/bin/env python3
"""Short s016 shot plan: dead after lunch -> Gita 17.8-17.10 (the three kinds of food, sorted by the eater's nature).
Idea-object: THREE ORBS OF LIGHT for the three foods: a steady GOLD one (sattvic), a spitting RED one (rajasic),
a dull GREY one (tamasic). The grey one sits heavy at his belly in frame 1 while he dozes in the day court; at the
end he reaches past red and grey for the gold. No plates or bowls are drawn. Voice recorded first; every cut hangs
on a real word time. Seated/lying figures: orbs are placed in world coords (joint tracking unreliable)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s016"
FEET = 1425; HEAD = 262
DW, FA, SP, CO = 1470, 1450, 1462, 1460      # floors: dwaraka forest_ashram split cosmic
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
B_ = lambda **k: {"character":"bhishma","scale":2.0, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
DROWSY = {"eye":0.35,"brow":-0.6,"nod":10,"lean":2}
def BL(t): return [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
def NODOFF(t0, n=2, gap=1.1):            # head sinks slowly, snaps back up, sinks again
    a = []
    for i in range(n):
        t = t0 + i * gap
        a += [["pose",t,0.7,{"nod":20,"eye":0.0,"lean":4},"soft"],["pose",t+0.72,0.18,{"nod":6,"eye":0.6,"lean":1}]]
    return a
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
GOLD = (1.0, 0.86, 0.45); RED = (1.0, 0.30, 0.16); GREY = (0.80, 0.82, 0.88); COOL = (0.80, 0.93, 1.0); WARM = (1.0, 0.72, 0.34)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6}, **k)
# the three orbs (glints, world coords or joint-tracked for standing figures)
def gold(w=None, **k):
    d = {"size":120,"base":0.85,"peak":0.25,"period":2.6,"color":GOLD}
    if w: d["world"] = list(w)
    d.update(k); d["size"] = round(d["size"] * 1.2); d.setdefault("gain", 1.2); return d
def red(w=None, **k):
    d = {"size":100,"base":0.55,"peak":0.85,"period":0.42,"color":RED}
    if w: d["world"] = list(w)
    d.update(k); d["size"] = round(d["size"] * 1.3); d.setdefault("gain", 1.35); return d
def grey(w=None, **k):
    d = {"size":150,"base":0.80,"peak":0.12,"period":4.2,"color":GREY}
    if w: d["world"] = list(w)
    d.update(k); d["size"] = round(d["size"] * 1.35); d.setdefault("gain", 1.45); return d
def on_hand(f, who, dx=6, dy=-18, **k): return f(None, who=who, joint="hand", dx=dx, dy=dy, **k)
def flyer(path, color=GOLD, **k):
    d = {"size":30,"flutter":3,"trail":0.4,"color":color,"path":path}; d.update(k); return d
KP = {"arm_near":[72,24],"hn":1}                    # Krishna's open palm holding an orb
AX = 430; ST = ["stool", AX, DW - 58, 74]           # Arjuna on a stool in the day court (dwaraka)
BELLY = (450, DW - 120)                              # world spot of the grey orb at his belly (seated, from --debug)
AX2 = 650; ST2 = ["stool", AX2, DW - 58, 74]          # mirrored seat for the late court shots
BELLY2 = (628, DW - 128)
FX_AX = 420; STF = ["stool", FX_AX, FA - 58, 74]      # forest_ashram seat
BELLYF = (432, FA - 100)
LIE = (395, SP - 62)                                 # lying Arjuna's belly on the split floor

# ============ HOOK: dozing in the day court, the grey orb heavy at his belly ============
shot("dozing", 0, "dwaraka",
     [A(x=AX, support="stool", pose="sit", speech=False, adjust=DROWSY, actions=NODOFF(0.25, 2, 1.15))],
     cam=[[0,465,DW-150,2.8,1040,"lin"],[1,465,DW-150,3.1,1040,"inout"]],
     fx={"glints":[grey(BELLY, size=210, base=1.0)]}, before=[ST], size="medium")
shot("eyes close", at("l01",2), "dwaraka",
     [A(x=AX, support="stool", pose="sit", speech=False, adjust=dict(DROWSY, eye=0.5), actions=[["pose",0.1,0.9,{"eye":0.0,"nod":16},"soft"],["pose",1.2,0.2,{"eye":0.7,"nod":4}],["pose",1.6,0.8,{"eye":0.1,"nod":18},"soft"]])],
     cam=[[0,452,DW-215,4.6,860,"lin"],[1,452,DW-215,5.1,860,"inout"]],
     fx={"glints":[grey(BELLY, size=150, base=0.9)]}, before=[ST], size="medium")
shot("three kinds", at("l01",10), "split",
     [K(x=540, pose="stand", speech=False, actions=[["open_palms",0.15,0.8,{},"soft"],["pose",1.0,0.5,{"smile":0.8,"nod":-3}]])],
     cam=[[0,540,SP,1.8,1250,"lin"],[1,540,SP,1.95,1250,"inout"]],
     fx={"glints":[gold((410,SP+70), size=170, on=[0.2,9]), red((540,SP+90), size=150, on=[0.5,9]), grey((670,SP+70), size=190, on=[0.8,9])]})
shot("your plate", at("l01",16), "dwaraka",
     [A(x=AX, support="stool", pose="sit", speech=False, adjust=dict(DROWSY, nod=16, eye=0.0), actions=[["pose",0.4,0.8,{"nod":20,"lean":5},"soft"]])],
     cam=[[0,450,BELLY[1]-10,3.6,960,"lin"],[1,452,BELLY[1]-5,4.2,960,"inout"]],
     fx={"glints":[grey(BELLY, size=170, base=1.0, peak=0.25, at=[0.6], flash=1.2)]}, before=[ST], size="medium")
# ============ the 2 o'clock meeting, head dropping ============
shot("meeting", at("l02",0), "dwaraka",
     [B_(x=760, face=-1, pose="stand", speech=False, actions=[["pose",0.2,0.6,{"arm_near":[80,40],"hn":1},"soft"],["pose",1.2,0.6,{"arm_near":[50,70],"hn":1},"soft"],["open_palms",2.2,0.8,{},"soft"]]),
      A(x=AX, support="stool", pose="sit", speech=False, adjust=DROWSY, actions=NODOFF(0.4, 2, 1.0))],
     cam=[[0,600,DW,1.3,FEET,"lin"],[1,580,DW,1.4,FEET,"inout"]],
     fx={"glints":[grey(BELLY, size=260, base=1.0), crown("bhishma", color=COOL, size=80, base=0.1, peak=0.3)]}, before=[ST])
shot("head drops", at("l02",4), "dwaraka",
     [A(x=AX, support="stool", pose="sit", speech=False, adjust=dict(DROWSY, eye=0.2), actions=[["pose",0.0,0.6,{"nod":22,"lean":6,"eye":0.0},"soft"],["pose",0.9,0.16,{"nod":2,"lean":0,"eye":1.0,"brow":2.0}],["pose",1.4,0.7,{"nod":14,"eye":0.3},"soft"]])],
     cam=[[0,500,DW-170,3.2,960,"lin"],[1,490,DW-160,3.0,960,"out"]],
     fx={"glints":[grey(BELLY, size=180, base=1.0, gain=1.9)]}, before=[ST], size="medium")
# ============ honesty line: Krishna never named lunch; as the nature, so the food ============
shot("never lunch", at("l03",0), "forest_ashram",
     [K(x=560, pose="stand", speech=False, adjust=KP, actions=[["pose",0.2,0.6,{"smile":1.0,"nod":-4},"soft"]] + BL(1.3))],
     cam=[[0,560,FA,1.6,FEET,"lin"],[1,560,FA-30,1.8,FEET,"inout"]],
     fx={"glints":[on_hand(gold, "krishna", size=110), red((380,FA+60), size=100, base=0.5), grey((740,FA+60), size=120)]})
shot("as nature", at("l03",4), "forest_ashram",
     [K(x=560, pose="stand", speech=False, actions=[["pose",0.2,0.8,{"nod":4,"smile":0.8},"soft"]] + BL(1.6))],
     cam=[[0,568,FA-HEAD+4,5.4,820,"lin"],[1,566,FA-HEAD+4,6.0,820,"inout"]], size="medium",
     fx={"glints":[crown("krishna", color=COOL, size=110, base=0.2, at=[0.4]), gold((566,FA-165), size=110, base=0.9)]})
# ============ 17.8 sattvic: the gold orb ============
shot("gold food", at("l04",0), "split",
     [K(x=560, pose="stand", adjust=dict(KP, smile=0.7), actions=[["pose",0.6,1.2,{"arm_near":[80,30],"nod":3},"soft"]])],
     cam=[[0,575,SP-200,2.4,900,"lin"],[1,580,SP-215,2.85,900,"inout"]], size="medium",
     fx={"spark":flyer([[0,860,1100],[0.7,{"who":"krishna","joint":"hand","dx":6,"dy":-24},{"ease":"out","arc":50,"flutter":2}],[3.0,{"who":"krishna","joint":"hand","dx":6,"dy":-24},{"flutter":1}]], size=34),
         "glints":[on_hand(gold, "krishna", dy=-24, size=130, on=[0.7,9])]}, after=[["bloom",0.7,1.2,580,1050,420,0.2]])
shot("strength", at("l04",4), "forest_ashram",
     [A(x=430, pose="stand", speech=False, adjust=dict(WORRY, nod=10, lean=3), actions=[["pose",0.5,1.0,{"nod":-4,"lean":-1,"smile":0.8,"brow":0.0},"soft"]] + BL(1.8))],
     cam=[[0,450,FA,1.6,FEET,"lin"],[1,440,FA,1.75,FEET,"inout"]],
     fx={"spark":flyer([[0,820,1020],[0.9,{"who":"arjuna","joint":"heart"},{"ease":"inout","arc":40,"flutter":3}],[3.0,{"who":"arjuna","joint":"heart"},{"flutter":1}]], size=34),
         "glints":[gold(None, who="arjuna", joint="heart", size=120, on=[0.9,9])]}, after=[["bloom",0.9,1.4,440,1150,420,0.18]])
shot("juicy lasting", at("l04",8), "cosmic",
     [K(x=540, pose="stand", adjust=dict(KP, smile=0.8), actions=[["pose",0.3,0.9,{"nod":-4},"soft"]])],
     cam=[[0,540,CO-70,1.9,1300,"lin"],[1,540,CO-80,2.15,1300,"inout"]],
     fx={"glints":[on_hand(gold, "krishna", size=150, base=1.0)]}, after=[["bloom",0.0,1.6,540,1000,520,0.18]])
shot("dear to pure", at("l04",14), "forest_ashram",
     [A(x=440, pose="stand", speech=False, adjust=HAPPY, actions=[["pose",0.2,0.6,{"nod":-6,"smile":1.0},"soft"]] + BL(0.8))],
     cam=[[0,448,FA-HEAD+4,5.4,820,"lin"],[1,448,FA-HEAD+4,6.1,820,"inout"]], size="medium",
     fx={"glints":[gold(None, who="arjuna", joint="heart", dy=-10, size=150, base=0.8)]})
# ============ 17.9 rajasic: the spitting red orb ============
shot("bitter sour", at("l05",0), "split",
     [K(x=680, face=-1, pose="stand", adjust=dict(KP, brow=0.8), actions=[["pose",0.4,0.8,{"nod":5,"brow":1.2},"soft"]])],
     cam=[[0,640,SP-215,2.6,900,"lin"],[1,650,SP-225,3.0,900,"inout"]], size="medium",
     fx={"glints":[on_hand(red, "krishna", dx=-6, size=120, at=[0.5,1.3,2.0])]}, after=[["embers",0.3,2.5,14,600,SP-280]])
shot("too hot", at("l05",3), "dwaraka",
     [A(x=480, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.1,0.4,{"arm_near":[70,40],"hn":1},"soft"],["pose",0.8,0.25,dict(TENSE, eye=1.0, arm_near=[20,20], lean=-4)],["pose",1.6,0.6,{"brow":2.0,"lean":0},"soft"]])],
     cam=[[0,520,DW-190,2.7,920,"lin"],[1,515,DW-195,3.1,920,"inout"]], size="medium",
     fx={"glints":[red((560,DW-230), size=150, at=[0.75,1.4,2.1], flash=0.35)]}, after=[["embers",0.7,2.0,16,600,DW-230]])
shot("restless", at("l05",11), "dwaraka",
     [A(x=360, pose="stand", speech=False, adjust=dict(TENSE, eye=1.0), actions=[["walk",0.0,0.8,{"from":360,"to":560}],["walk",0.9,0.8,{"from":560,"to":420}],["pose",0.2,0.6,{"brow":3.0},"soft"]])],
     cam=[[0,500,DW,1.35,FEET,"lin"],[1,470,DW,1.45,FEET,"inout"]],
     fx={"spark":flyer([[0,{"who":"arjuna","joint":"crown","dx":40,"dy":-30}],[1.7,{"who":"arjuna","joint":"crown","dx":40,"dy":-30}]], color=RED, flutter=14, trail=0.3, size=34, pulse=0.6),
         "glints":[red(None, who="arjuna", joint="crown", dx=40, dy=-30, size=170)]})
shot("pain disease", at("l05",12), "split",
     [A(x=460, pose="stand", speech=False, adjust=dict(SAD, brow=2.0), actions=[["pose",0.3,0.6,{"nod":14,"lean":4},"soft"]] + BL(1.1))],
     cam=[[0,468,SP-HEAD+4,5.4,820,"lin"],[1,468,SP-HEAD+4,6.0,820,"inout"]], size="medium",
     fx={"glints":[red(None, who="arjuna", joint="heart", dy=-6, size=140, base=0.6)]})
# ============ 17.10 tamasic: the dull grey orb ============
shot("stale", at("l06",0), "forest_ashram",
     [K(x=560, pose="stand", adjust=dict(KP, brow=0.6, smile=0.2), actions=[["pose",0.6,0.9,{"nod":6},"soft"]])],
     cam=[[0,575,FA-200,2.4,900,"lin"],[1,578,FA-205,2.6,900,"out"]], size="medium",
     fx={"glints":[on_hand(grey, "krishna", size=140, base=0.9)]})
shot("rotten", at("l06",3), "forest_ashram",
     [A(x=FX_AX, support="stool", pose="sit", speech=False, adjust=dict(SAD, eye=0.3), actions=[["pose",0.3,1.2,{"nod":20,"lean":6,"eye":0.0},"soft"]])],
     cam=[[0,540,FA,1.75,FEET,"lin"],[1,500,FA,1.6,FEET,"out"]],
     fx={"glints":[grey(BELLYF, size=220, base=1.0)]}, before=[STF])
shot("dear to dull", at("l06",7), "split",
     [A(x=430, pose="lie", speech=False, adjust={"eye":0.0,"brow":-0.5}, actions=[["pose",0.6,0.5,{"nod":4},"soft"]])],
     cam=[[0,425,SP-60,1.95,1150,"lin"],[1,435,SP-60,2.1,1150,"inout"]], size="medium",
     fx={"glints":[grey(LIE, size=190, base=1.0)]})
# ============ which was today's plate? tomorrow: reach past red and grey for the gold ============
shot("which plate", at("l07",0), "dwaraka",
     [A(x=AX2, support="stool", pose="sit", face=-1, speech=False, adjust=dict(WORRY, eye=1.0), actions=[["pose",0.4,0.6,{"nod":-4,"brow":1.6},"soft"]] + BL(1.3))],
     cam=[[0,560,DW-150,2.3,1040,"lin"],[1,570,DW-150,2.6,1040,"inout"]], size="medium",
     fx={"glints":[gold((440,DW-250), size=110), red((370,DW-200), size=100), grey((440,DW-150), size=130)]}, before=[ST2])
shot("reach gold", at("l07",5), "forest_ashram",
     [A(x=430, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.2,0.8,{"arm_near":[95,40],"hn":1,"lean":3},"soft"],["pose",1.3,0.6,{"arm_near":[72,24],"smile":1.0,"lean":0},"soft"]])],
     cam=[[0,520,FA,1.55,FEET,"lin"],[1,500,FA-20,1.75,FEET,"inout"]],
     fx={"glints":[red((640,FA-330), size=110, on=[0,1.0]), grey((620,FA-200), size=130, on=[0,1.0]), on_hand(gold, "arjuna", size=130, on=[0.8,9])],
         "spark":flyer([[0,700,FA-420],[0.9,{"who":"arjuna","joint":"hand","dx":6,"dy":-18},{"ease":"inout","arc":30,"flutter":2}],[3.0,{"who":"arjuna","joint":"hand","dx":6,"dy":-18},{"flutter":1}]], size=32)},
     after=[["bloom",0.9,1.3,500,1150,420,0.2]])
shot("see yourself", at("l07",9), "dwaraka",
     [A(x=500, pose="stand", speech=False, adjust=dict(HAPPY, arm_near=[72,24], hn=1), actions=[["pose",0.3,0.6,{"nod":-6,"smile":1.0},"soft"]] + BL(1.0))],
     cam=[[0,560,DW-230,4.0,880,"lin"],[1,560,DW-235,4.4,880,"inout"]], size="medium",
     fx={"glints":[on_hand(gold, "arjuna", size=140, base=1.0), crown("arjuna", color=GOLD, size=90, base=0.1, peak=0.3)]})
# ============ verse card + loop ============
shot("card a", at("l07",10,0.1), "cosmic",
     [K(x=540, pose="stand", speech=False, actions=[["namaste",0.4,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,FEET+170,"lin"],[1,540,CO,1.62,FEET+170,"inout"]], verse_card="l08",
     fx={"glints":[gold((540,CO-470), size=160, base=0.9)]}, after=[["bloom",0.0,3.2,540,1100,520,0.2]])
shot("card b", at("l08",5), "forest_ashram",
     [A(x=FX_AX, support="stool", pose="sit", speech=False, adjust=dict(CALM, eye=1.0), actions=[["pose",1.0,0.6,{"smile":0.9},"soft"]] + BL(1.8))],
     cam=[[0,470,FA-140,2.3,1050,"lin"],[1,460,FA-140,2.5,1050,"inout"]], verse_card="l08",
     fx={"glints":[gold(BELLYF, size=150)]}, before=[STF], size="medium")
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,465,DW-150,2.95,1040,"lin"],[0.9,465,DW-150,2.8,1040,"inout"],[1,465,DW-150,2.8,1040,"lin"]], "glints":[grey(BELLY, size=170, base=0.95)]}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
