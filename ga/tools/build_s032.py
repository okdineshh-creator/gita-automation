#!/usr/bin/env python3
"""Short s032 shot plan: snoozed the alarm five times -> Gita 18.35 (the dark firmness that will not let go of sleep).
Idea-object: a BLANKET OF GREY-BLUE LIGHT, a wide soft band of glints over Arjuna's shoulders that he keeps pulling back
up (a bead of light runs from his lap to his shoulder and the band flashes), once for each thing Krishna names.
At the end it slides off (glints switch off, the bead falls away) and the warm dawn light that pulsed at the frame edge
is on him. No cloth, no alarm clock: glints and sparks only. He is seated from frame 1 and is standing only after a cut.
The snoozing morning is the narrator's picture: modern illustration, not a Mahabharata event.
Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s032"
FEET = 1425; HEAD = 262
FA, BED, SEA, CO = 1450, 1470, 1460, 1450          # floors: forest_ashram bedchamber seaside_army cosmic
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
def rel(cl, cw, line, word, lead=0.06): return round(W[line][word] - (W[cl][cw] - lead), 2)
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
SLEEPY = {"nod":14,"brow":1.2,"lean":3,"eye":0.4}; CROSS = {"brow":2.6,"smile":-0.6,"nod":8,"eye":1.0}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
TUCK = {"arm_near":[20,24],"hn":1}                                   # hands in the lap
PULLUP = {"arm_near":[120,70],"hn":4}                                 # near hand up at the shoulder, gripping
def pulls(ts, dur=0.35):
    """arm tugs the blanket back up at each time in ts"""
    out = []
    for t in ts: out += [["pose",max(0,t-0.25),0.25,PULLUP,"soft"],["pose",t+dur,0.45,TUCK,"soft"]]
    return out
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
BLUE = (0.66, 0.76, 0.95); DAWN = (1.0, 0.70, 0.36); GOLD = (1.0, 0.86, 0.52); COOL = (0.80, 0.93, 1.0)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6,"color":COOL}, **k)
BAND = [(-46,10),(-24,-4),(0,-10),(24,-6),(46,6)]
def blanket(cx, cy, f=1, on=None, flashes=(), size=62, gain=1.0, color=BLUE, w=1.0):
    """the blanket of grey-blue light: a wide band of soft glints across the shoulders + one wide halo"""
    out = []
    for i, (dx, dy) in enumerate(BAND):
        g = {"world":[round(cx + f*dx*w), round(cy + dy)],"size":size,"base":0.55*gain,"peak":0.25,"period":3.2,"phase":i*0.2,"color":color}
        if on: g["on"] = on
        if flashes: g["at"] = list(flashes); g["flash"] = 0.6
        out.append(g)
    h = {"world":[round(cx), round(cy)],"size":size*3.6*w,"base":0.22*gain,"peak":0.12,"period":3.2,"color":color}
    if on: h["on"] = on
    return out + [h]
def tug(cx, cy, ts, f=1, size=30, drop=80):
    """bead of light pulled from the lap up to the shoulder band at each time in ts"""
    lap = [cx + f*40, cy + drop]; sh = [cx + f*8, cy - 4]
    p = [[0] + lap]
    for t in ts: p += [[max(0.01, t - 0.3)] + lap, [t] + sh + [{"ease":"out","flutter":1}], [t + 0.5] + lap + [{"ease":"inout"}]]
    p += [[30] + lap]
    return {"size":size,"color":BLUE,"trail":0.5,"flutter":1,"path":p,"gkeys":[[0,0.6]] + [[t,1.5] for t in ts]}
def slide(cx, cy, t0, t1, f=1, size=34):
    """the band slips off the shoulder and falls away"""
    return {"size":size,"color":BLUE,"trail":0.6,"flutter":1,"t_out":t1 + 0.3,
            "path":[[0,cx,cy],[t0,cx,cy],[t1,cx - f*60,cy + 150,{"ease":"in","flutter":2}],[t1 + 0.4,cx - f*70,cy + 160]],"gkeys":[[t0,1.4],[t1,0.6],[t1+0.3,0.0]]}
def dawn(x, y, size=200, on=None, **k):
    d = dict({"world":[x, y],"size":size,"base":0.45,"peak":0.55,"period":2.2,"color":DAWN}, **k)
    if on: d["on"] = on
    return d

# seated Arjuna on the ashram stool (world coords from a --debug still)
SX = 430; ST = ["stool", SX, FA - 58, 74]; SH = (SX + 10, FA - 172)       # shoulder band centre, facing right
SX2 = 650; ST2 = ["stool", SX2, FA - 58, 74]; SH2 = (SX2 - 10, FA - 172)  # same, facing left (other side)
SIT = lambda x=SX, **k: A(x=x, support="stool", pose="sit", speech=False, **k)
BX = 560; BSH = (500, 1356)                                             # lying on the bedchamber couch: shoulder
LIE = lambda **k: A(x=BX, support="couch", pose="lie", speech=False, **k)
SHS = lambda x, floor, f=1: (x + f*6, floor - 212)                      # standing scale-2 shoulder band centre

# ============ HOOK: seated in a blanket of light, pulling it back up; dawn pulses at the edge ============
OPEN_CAST = lambda: [SIT(adjust=dict(SLEEPY, **TUCK), actions=[["pose",0.0,0.3,PULLUP,"soft"],["pose",0.55,0.5,dict(TUCK, nod=18, eye=0.1),"soft"],["pose",1.9,0.4,CROSS,"soft"]])]
OPEN_CAM = [[0,470,SH[1],2.9,900,"lin"],[1,474,SH[1],3.15,900,"inout"]]
OPEN_FX = lambda: {"glints":blanket(*SH, size=96, gain=1.9, flashes=[0.3]) + [dawn(640, 1200, 240)], "spark":tug(*SH, [0.3], size=34)}
shot("snooze", 0, "forest_ashram", OPEN_CAST(), cam=OPEN_CAM, fx=OPEN_FX(), before=[ST], size="medium")
shot("angry", at("l01",2), "forest_ashram",
     [SIT(adjust=dict(CROSS, **TUCK), actions=[["pose",0.3,0.4,{"brow":3.0,"nod":4},"soft"]] + BLINK(0.9) + [["pose",1.3,0.5,{"nod":14,"smile":-1.0},"soft"]])],
     cam=[[0,452,FA-205,4.4,860,"lin"],[1,452,FA-205,4.8,860,"inout"]],
     fx={"glints":blanket(*SH, size=70, gain=1.1) + [dawn(560, 1180, 200)]}, before=[ST], size="medium")
shot("grip wide", at("l01",9), "bedchamber",
     [LIE(adjust={"eye":0.0,"smile":0.0}, actions=[["pose",1.0,0.6,{"brow":1.4},"soft"]])],
     cam=[[0,600,BED,1.5,FEET,"lin"],[1,585,BED-20,1.65,FEET-10,"inout"]],
     fx={"glints":blanket(*BSH, size=80, gain=1.2, w=1.5) + [dawn(900, 1150, 260)]})
shot("wont let go", at("l01",19), "bedchamber",
     [LIE(adjust={"eye":0.0,"smile":0.2}, actions=[["pose",0.3,0.6,{"brow":1.0},"soft"]])],
     cam=[[0,575,BSH[1],3.2,1000,"lin"],[1,565,BSH[1],2.85,1000,"out"]],
     fx={"glints":blanket(*BSH, size=74, gain=1.4, w=1.3, flashes=[0.4])}, size="medium")
# ============ just five more minutes... the blanket back up to the shoulder ============
P2 = [rel("l02",0,"l02",2)]
shot("five more", at("l02",0), "forest_ashram",
     [SIT(x=SX2, face=-1, adjust=dict(SLEEPY, **TUCK), actions=pulls(P2) + [["pose",1.8,0.6,{"nod":18,"eye":0.0},"soft"]])],
     cam=[[0,620,FA,1.55,FEET,"lin"],[1,630,FA-10,1.7,FEET,"inout"]],
     fx={"glints":blanket(*SH2, f=-1, size=84, gain=1.3, flashes=P2) + [dawn(380, 1150, 280)], "spark":tug(*SH2, P2, f=-1, size=40)}, before=[ST2])
P3 = [rel("l02",5,"l02",9)]
shot("every time", at("l02",5), "bedchamber",
     [LIE(adjust={"eye":1.0,"brow":2.0}, actions=BLINK(0.3) + [["pose",P3[0]-0.3,0.3,{"arm_near":[150,40],"hn":4}],["pose",P3[0]+0.5,0.6,{"eye":0.0},"soft"]])],
     cam=[[0,520,BSH[1],2.4,1080,"lin"],[1,525,BSH[1],2.65,1080,"inout"]],
     fx={"glints":blanket(*BSH, size=70, gain=1.2, w=1.3, flashes=P3), "spark":tug(*BSH, P3, size=32, drop=40)}, size="medium")
P4 = [rel("l02",9,"l02",14)]
shot("to shoulder", at("l02",9), "forest_ashram",
     [SIT(adjust=dict(SLEEPY, **TUCK), actions=pulls(P4))],
     cam=[[0,SH[0]+10,SH[1],5.6,900,"lin"],[1,SH[0]+10,SH[1],6.1,900,"inout"]],
     fx={"glints":blanket(*SH, size=60, gain=1.2, flashes=P4), "spark":tug(*SH, P4, size=26, drop=70)}, before=[ST], size="medium")
# ============ honesty line: real exhaustion is different ============
shot("real rest", at("l03",0), "seaside_army",
     [A(x=470, pose="lie", speech=False, adjust={"eye":0.0,"smile":0.5})],
     cam=[[0,520,SEA,1.6,FEET+20,"lin"],[1,525,SEA-10,1.75,FEET+20,"inout"]],
     fx={"glints":blanket(470, SEA - 40, size=70, gain=0.8, color=(0.95, 0.82, 0.62), w=1.6),
         "spark":{"shape":"flame","size":24,"flutter":1.2,"orbit":0,"trail":0.06,"color":DAWN,"path":[[0,330,SEA-20],[30,330,SEA-20]]}})
SS = SHS(520, SEA)
shot("this grip", at("l03",4), "seaside_army",
     [A(x=520, pose="stand", speech=False, adjust=dict(WORRY, eye=1.0, **TUCK), actions=[["pose",0.3,0.5,{"brow":2.4,"nod":4},"soft"]] + BLINK(1.2))],
     cam=[[0,528,SEA-HEAD+4,5.4,820,"lin"],[1,526,SEA-HEAD+4,6.0,820,"inout"]],
     fx={"glints":blanket(*SS, size=58, gain=1.1)}, size="medium")
shot("cant rise", at("l03",8), "forest_ashram",
     [SIT(x=SX2, face=-1, adjust=dict(WORRY, eye=1.0, **TUCK), actions=[["pose",0.1,0.4,{"lean":-6,"nod":-6},"soft"],["pose",0.7,0.5,dict(SLEEPY, lean=5),"soft"]])],
     cam=[[0,560,FA-140,2.2,1000,"lin"],[1,580,FA-150,2.0,1000,"out"]],
     fx={"glints":blanket(*SH2, f=-1, size=78, gain=1.4, flashes=[0.75]) + [dawn(360, 1170, 240)]}, before=[ST2], size="medium")
# ============ Krishna 18.35 ============
shot("partha", at("l04",0), "cosmic",
     [K(x=540, pose="stand", actions=[["open_palms",0.2,0.8,{},"soft"],["pose",1.0,0.5,{"nod":-4,"smile":0.7}]])],
     cam=[[0,540,CO,1.5,FEET+60,"lin"],[1,540,CO,1.7,FEET+60,"inout"]],
     fx={"glints":[crown("krishna", at=[0.5])] + blanket(560, 1150, size=50, gain=0.6, w=1.8)}, after=[["bloom",0.0,1.4,540,1000,520,0.18]])
shot("the foolish", at("l04",5), "forest_ashram",
     [K(x=720, face=-1, pose="stand", actions=[["open_palms",0.15,0.6,{},"soft"]]),
      SIT(adjust=dict(SLEEPY, **TUCK))],
     cam=[[0,560,FA,1.45,FEET,"lin"],[1,565,FA-15,1.6,FEET,"inout"]],
     fx={"glints":blanket(*SH, size=84, gain=1.4) + [crown("krishna", size=100)]}, before=[ST])
P5 = [rel("l04",9,"l04",w) for w in (9,10,11)]
shot("sleep fear grief", at("l04",9), "forest_ashram",
     [SIT(adjust=dict(SLEEPY, **TUCK), actions=pulls(P5, 0.2))],
     cam=[[0,470,SH[1],3.3,960,"lin"],[1,466,SH[1],3.6,960,"inout"]],
     fx={"glints":blanket(*SH, size=68, gain=1.3, flashes=P5), "spark":tug(*SH, P5, size=30)}, before=[ST], size="medium")
P6 = [rel("l04",12,"l04",w) for w in (12,14)]
shot("despair pride", at("l04",12), "bedchamber",
     [LIE(adjust={"eye":1.0,"brow":2.2}, actions=[["pose",P6[0]-0.3,0.3,{"arm_near":[150,40],"hn":4}],["pose",P6[0]+0.3,0.2,{"arm_near":[100,40]}],
                                                 ["pose",P6[1]-0.25,0.25,{"arm_near":[150,40],"hn":4}],["pose",P6[1]+0.4,0.5,{"eye":0.0},"soft"]])],
     cam=[[0,560,BED-60,2.0,1150,"lin"],[1,555,BED-60,2.2,1150,"inout"]],
     fx={"glints":blanket(*BSH, size=74, gain=1.3, w=1.3, flashes=P6), "spark":tug(*BSH, P6, size=32, drop=40)}, size="medium")
shot("never lets go", at("l04",16), "forest_ashram",
     [K(x=600, face=-1, pose="stand", actions=[["pose",0.1,0.5,{"nod":4,"brow":0.6},"soft"]] + BLINK(0.9))],
     cam=[[0,592,FA-HEAD+4,5.2,800,"lin"],[1,592,FA-HEAD+4,5.8,800,"inout"]],
     fx={"glints":[crown("krishna", size=120, base=0.22, at=[0.3])] + [dawn(470, 1220, 160)]}, size="medium")
shot("dark firmness", at("l05",0), "cosmic",
     [SIT(x=540, adjust=dict(SLEEPY, eye=0.0, **TUCK))],
     cam=[[0,540,CO-60,1.6,FEET-40,"lin"],[1,540,CO-70,1.8,FEET-40,"inout"]],
     fx={"glints":blanket(550, CO - 172, size=90, gain=1.5, color=(0.52, 0.62, 0.90))}, before=[["stool", 540, CO - 58, 74]],
     after=[["bloom",0.2,1.2,540,1280,380,0.14]])
# ============ narrator: sleep first, despair too; cursing yourself tightens it ============
def items(who, pops, lit=None, size=40, dy=-44):
    out = []
    for k in range(5):
        g = {"who":who,"joint":"crown","dx":-112+56*k,"dy":dy-(8 if k in (1,2,3) else 0),"size":size,"base":0.55,"peak":0.35,"period":2.4,"phase":k*0.2,"color":BLUE}
        if pops: g["at"] = [pops[k]]; g["flash"] = 0.6; g["on"] = [pops[k], 99]
        if lit is not None and k in lit: g["color"] = (0.92, 0.95, 1.0); g["size"] = size*1.5; g["base"] = 0.9
        out += [g, dict(g, size=g["size"]*2.2, base=0.18, peak=0.1)]
    return out
P7 = [rel("l06",0,"l06",3) + 0.12*k for k in range(5)]
shot("first on list", at("l06",0), "seaside_army",
     [A(x=500, pose="stand", speech=False, adjust=dict(WORRY, **TUCK), actions=[["pose",0.6,0.5,{"nod":-6,"brow":1.4},"soft"]] + BLINK(1.6))],
     cam=[[0,500,SEA-230,3.0,940,"lin"],[1,505,SEA-240,3.2,940,"inout"]], size="medium",
     fx={"glints":items("arjuna", P7, lit=[0], size=42) + blanket(*SHS(500, SEA), size=50, gain=0.9)})
shot("despair too", at("l06",6), "bedchamber",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=dict(SAD, eye=1.0), actions=[["pose",0.3,0.5,{"brow":2.4,"nod":16},"soft"]] + BLINK(1.0))],
     cam=[[0,594,BED-HEAD+4,5.6,820,"lin"],[1,594,BED-HEAD+4,6.2,820,"inout"]],
     fx={"glints":blanket(*SHS(600, BED, -1), f=-1, size=58, gain=1.2) + [dawn(470, 1150, 150)]}, size="medium")
TT = rel("l06",11,"l06",14)
shot("tightens", at("l06",11), "forest_ashram",
     [SIT(adjust=dict(CROSS, **TUCK), actions=[["pose",0.2,0.5,{"nod":-4,"brow":3.0},"soft"],["pose",TT-0.2,0.6,dict(SAD, nod=20, lean=6, **TUCK),"soft"]])],
     cam=[[0,500,FA,1.75,FEET,"lin"],[1,490,FA-15,1.95,FEET,"inout"]],
     fx={"glints":blanket(*SH, size=74, gain=1.0, on=[-1, TT]) + blanket(SH[0], SH[1] + 6, size=82, gain=1.8, w=0.7, on=[TT, 99], flashes=[TT]) + [dawn(720, 1170, 220)]},
     before=[ST])
# ============ don't fight it: let it slide off, let the light in ============
shot("dont fight", at("l07",0), "forest_ashram",
     [K(x=560, pose="stand", speech=False, actions=[["open_palms",0.2,0.7,{},"soft"],["pose",1.0,0.5,{"smile":0.9,"nod":4},"soft"]] + BLINK(1.8))],
     cam=[[0,560,FA-200,2.6,900,"lin"],[1,563,FA-212,2.9,900,"inout"]], size="medium",
     fx={"glints":[crown("krishna", at=[0.6]), dawn(700, 1180, 230)],
         "spark":{"size":30,"color":DAWN,"trail":0.1,"flutter":1.2,"path":[[0,{"who":"krishna","joint":"hand","dx":30,"dy":-44}],[3,{"who":"krishna","joint":"hand","dx":30,"dy":-48}]],"gkeys":[[0,0.8],[0.8,1.3]]}})
TS0 = rel("l07",7,"l07",11); TS1 = TS0 + 0.9
shot("slips off", at("l07",7), "forest_ashram",
     [SIT(x=SX2, face=-1, adjust=dict(CALM, **TUCK), actions=[["pose",TS0,0.8,dict(HAPPY, nod=-6, lean=-2),"soft"]] + BLINK(0.4))],
     cam=[[0,620,FA-170,2.4,960,"lin"],[1,610,FA-175,2.65,960,"inout"]],
     fx={"glints":blanket(*SH2, f=-1, size=78, gain=1.3, on=[-1, TS0]) + [dawn(380, 1200, 240, gkeys=[[TS0,1.0],[TS1,1.8]]),
                  dawn(SH2[0], SH2[1] + 20, 200, on=[TS1, 99], color=DAWN, base=0.5, peak=0.3)],
         "spark":slide(*SH2, TS0, TS1, f=-1)}, before=[ST2], size="medium",
     after=[["bloom",TS1,1.2,SH2[0],SH2[1],420,0.2]])
shot("light in", at("l07",15), "seaside_army",
     [A(x=460, pose="stand", speech=False, adjust=dict(CALM, **TUCK), actions=[["walk",0.0,1.0,{"from":460,"to":540}],["pose",0.9,0.6,dict(HAPPY, arm_near=[40,60], hn=1),"soft"]])],
     cam=[[0,500,SEA,1.6,FEET,"lin"],[1,540,SEA-10,1.75,FEET,"inout"]],
     fx={"glints":[dawn(780, 1120, 340), dawn(540, SEA - 210, 160, base=0.4, peak=0.3)]}, after=[["dust",0.2,9,36],["bloom",0.3,1.4,700,1150,520,0.2]])
shot("warm face", at("l07",19), "seaside_army",
     [A(x=540, pose="stand", speech=False, adjust=HAPPY, actions=BLINK(0.4) + [["pose",0.8,0.6,{"smile":1.0,"nod":-6},"soft"]])],
     cam=[[0,548,SEA-HEAD+4,5.0,800,"lin"],[1,548,SEA-HEAD+4,5.6,800,"inout"]],
     fx={"glints":[dawn(650, SEA - 240, 220), dawn(560, SEA - 205, 120, base=0.35, peak=0.2)]}, size="medium")
# ============ verse card (one dark shot) + loop ============
shot("card", at("l08",0,0.66), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,FEET+170,"lin"],[1,540,CO,1.62,FEET+170,"inout"]], verse_card="l08",
     fx={"spark":{"size":26,"color":DAWN,"flutter":2,"trail":0.2,"path":[[0,560,1150],[7.5,600,900,{"ease":"inout"}]]}}, after=[["bloom",0.0,3.2,540,1100,520,0.16]])
S.append({"name":"loop","at": round((TL["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,474,SH[1],3.15,900,"lin"],[0.9,470,SH[1],2.9,900,"inout"],[1,470,SH[1],2.9,900,"lin"]],
              "glints":blanket(*SH, size=96, gain=1.9) + [dawn(640, 1200, 240)], "spark":tug(*SH, [0.9], size=34)}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
