#!/usr/bin/env python3
"""Short s028 shot plan: impulse buy -> Gita 2.67 (the sense the mind follows carries off the understanding, as a gale a ship).
Idea-object: GUSTS OF LIGHT: long horizontal streaks sweeping in from the side, each with a bright lure-glint at its tip
(the spark with a long trail); every gust swings Arjuna off his straight line. At the end a gust passes right through and he
keeps walking straight. No boat is drawn (the ship is a word only). No props (glints/spark/wind only). Voice recorded first.
Sets: seaside_army (opening), dwaraka, palace_night, cosmic."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s028"
FEET = 1425; HEAD = 262; HS = 180
SEA, DWA, PAL, COS = 1460, 1458, 1470, 1450          # floors: seaside_army, dwaraka, palace_night, cosmic
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
LURED = {"brow":1.8,"eye":1.0,"nod":2,"lean":6,"smile":0.4}            # eyes wide, leaning toward the lure
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
GOLD = (1.0, 0.80, 0.42); WHITE = (1.0, 0.97, 0.92); COOL = (0.80, 0.93, 1.0)
def gust(x0, x1, y, t0=0.0, dur=1.0, size=28, trail=0.75, **k):
    """one gust of light: a lure-glint sweeping horizontally with a long streak behind it."""
    d = {"size":size*1.9,"flutter":1.2,"trail":trail,"color":GOLD,"pulse":0.4,"gain":2.2,
         "path":[[t0, x0, y],[t0 + dur, x1, y + 10, {"ease":"inout","arc":16}]]}
    d.update(k); return d
def hover(x, y, size=22, **k):
    d = {"size":size*1.6,"flutter":3.0,"trail":0.4,"color":GOLD,"pulse":0.5,"orbit":6,"gain":2.0,"path":[[0, x, y],[3.0, x + 30, y - 10, {"ease":"inout"}]]}
    d.update(k); return d
def wind(gain=0.12, **k): return dict({"n":14,"speed":1700,"gain":gain,"y0":0.22,"y1":0.62,"color":(1.0, 0.92, 0.75)}, **k)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":100,"base":0.16,"peak":0.85,"period":2.6,"color":COOL}, **k)
def phone(t_on=0.3, **k): return dict({"who":"arjuna","joint":"hand","shape":"phone","size":44,"base":0.7,"peak":0.5,"period":1.2,"color":WHITE,"on":[t_on, 99]}, **k)
def senses(cx, y, n=5, t0=0.3, **k):
    return [dict({"world":[cx - 260 + 130*i, y - 50*(i % 2)],"size":44,"base":0.25,"peak":0.6,"period":1.1 + 0.2*i,"phase":0.17*i,"color":GOLD,"on":[t0 + 0.2*i, 99]}, **k) for i in range(n)]

# ============ HOOK: walking straight on the shore; a gust with a lure sweeps in; he swings after it ============
OPEN_CAM = [[0,440,SEA-190,2.4,960,"lin"],[1,560,SEA-190,2.55,960,"inout"]]
OPEN_CAST = lambda: [A(x=420, pose="stand", speech=False, adjust=CALM,
                       actions=[["walk",0.0,1.0,{"from":380,"to":440}],["pose",0.6,0.4,dict(LURED),"soft"],
                                ["walk",1.0,1.9,{"from":440,"to":600}],["pose",1.1,0.6,{"lean":12,"nod":4,"brow":1.8},"soft"]])]
OPEN_FX = lambda: {"spark":gust(330, 780, SEA-120, t0=0.0, dur=2.6, size=32, trail=1.0), "wind":wind(0.10)}
shot("gust hook", 0, "seaside_army", OPEN_CAST(), cam=OPEN_CAM, fx=OPEN_FX(), size="medium")
shot("five thousand", at("l01",5), "dwaraka",
     [A(x=540, pose="stand", speech=False, adjust=dict(WORRY, eye=1.0),
        actions=[["pose",0.1,0.3,{"arm_near":[40,70],"hn":1}],["pose",0.8,0.5,{"brow":2.4,"nod":12,"smile":-0.6},"soft"]] + BLINK(1.4))],
     cam=[[0,560,DWA-200,3.6,960,"lin"],[1,560,DWA-200,3.9,960,"inout"]], size="medium",
     fx={"glints":[phone(0.0, at=[0.4, 0.9, 1.4], flash=0.3)]})
shot("krishna compared", at("l01",12), "cosmic",
     [K(x=540, pose="stand", speech=False, actions=[["pose",0.1,0.6,{"smile":0.8,"nod":4},"soft"]] + BLINK(0.7))],
     cam=[[0,540,COS-200,2.4,900,"lin"],[1,540,COS-215,2.7,900,"inout"]], size="medium",
     fx={"glints":[crown("krishna", at=[0.3])], "spark":gust(160, 920, COS-120, t0=0.1, dur=0.9, size=20)},
     after=[["bloom",0.2,0.8,540,1000,460,0.14]])
shot("gale", at("l01",15), "seaside_army",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=TENSE, actions=[["walk",0.0,2.4,{"from":640,"to":540}],["pose",0.2,0.8,{"lean":12,"nod":14},"soft"]])],
     cam=[[0,580,SEA,1.35,FEET+60,"lin"],[1,550,SEA,1.45,FEET+60,"out"]],
     fx={"spark":gust(1000, 120, SEA-70, t0=0.2, dur=1.6, size=44, trail=1.0), "wind":wind(0.18)})
# ============ sale, last chance, today only ============
shot("sale", at("l02",0), "dwaraka",
     [A(x=540, pose="stand", speech=False, adjust=dict(LURED, lean=2), actions=[["pose",0.4,0.6,{"nod":-4,"smile":0.7,"brow":2.0},"soft"]])],
     cam=[[0,540,DWA,2.0,FEET+40,"lin"],[1,540,DWA,2.15,FEET+40,"inout"]],
     fx={"glints":[{"world":[370,DWA-250],"size":110,"base":0.35,"peak":0.7,"period":1.0,"color":GOLD,"on":[0.1,99]},
                   {"world":[720,DWA-170],"size":110,"base":0.35,"peak":0.7,"period":1.1,"phase":0.3,"color":GOLD,"on":[0.9,99]}]})
shot("today only", at("l02",3), "palace_night",
     [A(x=520, pose="stand", speech=False, adjust=dict(LURED, lean=0),
        actions=[["pose",0.2,0.4,{"brow":2.6,"smile":0.9,"nod":-4},"soft"]] + BLINK(1.2))],
     cam=[[0,526,PAL-HEAD+4,5.4,820,"lin"],[1,526,PAL-HEAD+4,6.0,820,"inout"]], size="medium",
     fx={"glints":[{"world":[560,PAL-HEAD+150],"size":60,"base":0.4,"peak":0.8,"period":0.9,"color":GOLD,"on":[0.0,99]}]})
shot("one glimpse", at("l02",5), "seaside_army",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=CALM,
        actions=[["walk",0.0,0.6,{"from":620,"to":580}],["pose",0.3,0.4,dict(LURED),"soft"]])],
     cam=[[0,560,SEA-200,3.0,960,"lin"],[1,540,SEA-200,3.2,960,"whip_in"]], size="medium",
     fx={"spark":gust(140, 900, SEA-120, t0=0.15, dur=0.9, size=24, trail=0.8)})
shot("mind runs", at("l02",8), "dwaraka",
     [A(x=300, pose="stand", speech=False, adjust=dict(LURED, lean=8), actions=[["walk",0.0,2.2,{"from":300,"to":700}]])],
     cam=[[0,420,DWA,1.45,FEET+50,"lin"],[1,640,DWA,1.45,FEET+50,"inout"]],
     fx={"spark":gust(560, 980, DWA-90, t0=0.0, dur=2.2, size=34, trail=0.7), "wind":wind(0.08)})
# ============ Krishna told Arjuna ============
shot("told arjuna", at("l03",0), "seaside_army",
     [A(x=380, pose="stand", speech=False, adjust=dict(WORRY, eye=1.0), actions=BLINK(1.0)),
      K(x=660, face=-1, pose="stand", speech=False, actions=[["pose",0.3,0.6,{"smile":0.8,"nod":4},"soft"]])],
     cam=[[0,520,SEA,1.15,FEET+40,"lin"],[1,510,SEA,1.25,FEET+40,"inout"]],
     fx={"glints":[crown("krishna", at=[0.5])], "spark":hover(520, SEA-90, size=30)})
# ============ Krishna 2.67 ============
shot("roving senses", at("l04",0), "seaside_army",
     [K(x=580, face=-1, pose="stand", actions=[["open_palms",0.2,0.8,{},"soft"],["pose",1.2,0.5,{"smile":0.6,"nod":3}]])],
     cam=[[0,560,SEA-190,2.4,960,"lin"],[1,560,SEA-195,2.6,960,"inout"]], size="medium",
     fx={"glints":senses(560, SEA-110, t0=0.2)})
shot("mind follows", at("l04",4), "dwaraka",
     [A(x=440, pose="stand", speech=False, adjust=dict(CALM, eye=1.0),
        actions=[["pose",0.3,0.5,dict(LURED),"soft"],["walk",0.8,1.2,{"from":440,"to":540}]])],
     cam=[[0,480,DWA-190,2.7,960,"lin"],[1,520,DWA-190,2.7,960,"out"]], size="medium",
     fx={"spark":gust(220, 960, DWA-120, t0=0.2, dur=1.6, size=28, trail=0.8)})
shot("carries away", at("l04",12), "seaside_army",
     [K(x=520, face=-1, pose="stand", actions=[["pose",0.1,0.5,{"smile":0.5,"nod":-2},"soft"]] + BLINK(1.2))],
     cam=[[0,514,SEA-HEAD+4,5.6,820,"lin"],[1,514,SEA-HEAD+4,6.2,820,"inout"]], size="medium",
     fx={"glints":[crown("krishna", size=80, at=[0.4])], "spark":gust(250, 900, SEA-170, t0=0.1, dur=0.8, size=14, trail=0.6)})
shot("understanding", at("l04",15), "dwaraka",
     [A(x=760, face=-1, pose="stand", speech=False, adjust=TENSE, actions=[["walk",0.0,1.8,{"from":800,"to":380}],["pose",0.2,0.6,{"lean":14},"soft"]])],
     cam=[[0,620,DWA,1.05,FEET+80,"lin"],[1,460,DWA,1.05,FEET+80,"inout"]],
     fx={"spark":gust(560, 80, DWA-100, t0=0.0, dur=1.8, size=44, trail=0.8), "wind":wind(0.16, speed=-1700)})
shot("like gale", at("l05",0), "cosmic",
     [A(x=600, pose="stand", speech=False, adjust=dict(TENSE, eye=1.0), actions=[["pose",0.1,0.7,{"lean":14,"nod":16},"soft"]])],
     cam=[[0,560,COS,1.15,FEET+120,"lin"],[1,560,COS,1.3,FEET+120,"inout"]],
     fx={"spark":gust(60, 1060, COS-250, t0=0.1, dur=1.2, size=46, trail=1.0), "wind":wind(0.22)},
     after=[["bloom",0.0,1.2,540,1100,520,0.12]])
shot("boat water", at("l05",3), "seaside_army",
     [K(x=420, pose="stand", actions=[["open_palms",0.1,0.7,{},"soft"],["pose",0.9,0.5,{"smile":0.8,"nod":4},"soft"]])],
     cam=[[0,440,SEA-150,2.0,1040,"lin"],[1,450,SEA-160,2.2,1040,"inout"]], size="medium",
     fx={"glints":[crown("krishna", at=[0.3])], "spark":gust(980, 300, SEA-100, t0=0.0, dur=1.0, size=26, trail=0.7)})
# ============ honesty line ============
shot("honest", at("l06",0), "dwaraka",
     [A(x=520, pose="stand", speech=False, adjust=dict(CALM, eye=1.0), actions=[["pose",0.4,0.6,{"nod":-4,"smile":0.6},"soft"]] + BLINK(1.3))],
     cam=[[0,520,DWA-190,2.6,960,"lin"],[1,520,DWA-190,2.85,960,"inout"]], size="medium",
     fx={"spark":hover(640, DWA-120, size=26)})
shot("senses", at("l06",4), "palace_night",
     [A(x=560, face=-1, pose="stand", speech=False, adjust=dict(CALM, eye=1.0), actions=[["pose",0.2,0.5,{"brow":0.8,"nod":-2},"soft"]] + BLINK(0.9))],
     cam=[[0,554,PAL-HEAD+4,5.8,820,"lin"],[1,554,PAL-HEAD+4,6.4,820,"inout"]], size="medium",
     fx={"glints":[{"world":[560,PAL-HEAD+150],"size":55,"base":0.35,"peak":0.7,"period":1.2,"color":GOLD}]})
shot("my example", at("l06",9), "dwaraka",
     [A(x=620, face=-1, pose="stand", speech=False, adjust=dict(HAPPY, eye=1.0),
        actions=[["pose",0.1,0.3,{"arm_near":[40,70],"hn":1}],["pose",1.2,0.5,{"smile":0.9,"nod":-4},"soft"]])],
     cam=[[0,600,DWA-170,2.2,1000,"lin"],[1,590,DWA-170,2.35,1000,"inout"]], size="medium",
     fx={"glints":[phone(0.0, at=[0.5])]})
shot("wind same", at("l06",14), "seaside_army",
     [A(x=500, pose="stand", speech=False, adjust=dict(CALM, smile=0.3), actions=[["pose",0.4,0.6,{"lean":6,"nod":6},"soft"]])],
     cam=[[0,520,SEA,1.3,FEET+60,"lin"],[1,520,SEA,1.4,FEET+60,"inout"]],
     fx={"spark":gust(1000, 80, SEA-80, t0=0.1, dur=1.3, size=44, trail=1.0), "wind":wind(0.18)})
# ============ stop, one breath, leave the cart ============
shot("tempted", at("l07",0), "palace_night",
     [A(x=480, pose="stand", speech=False, adjust=dict(LURED), actions=[["pose",0.2,0.6,{"lean":8,"smile":0.8,"brow":2.0},"soft"]])],
     cam=[[0,520,PAL-180,2.4,980,"lin"],[1,540,PAL-180,2.6,980,"inout"]], size="medium",
     fx={"spark":{"size":28,"flutter":3.0,"trail":0.5,"color":GOLD,"pulse":0.6,"path":[[0,900,PAL-260],[1.8,640,PAL-230,{"ease":"out","arc":20}]]}})
shot("stop breath", at("l07",5), "palace_night",
     [A(x=540, pose="stand", speech=False, adjust=dict(CALM, eye=1.0),
        actions=[["pose",0.1,0.5,{"eye":0.0,"nod":-4,"smile":0.3},"soft"],["pose",1.4,0.5,{"eye":1.0,"smile":0.7},"soft"]])],
     cam=[[0,546,PAL-HEAD+4,5.2,820,"lin"],[1,546,PAL-HEAD+4,5.8,820,"inout"]], size="medium",
     fx={"spark":hover(650, PAL-HEAD-10, size=14, gkeys=[[0.0,1.0],[1.6,0.35]])})
shot("leave cart", at("l07",9), "dwaraka",
     [A(x=600, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["walk",0.2,1.6,{"from":600,"to":400}]])],
     cam=[[0,560,DWA,1.6,FEET+40,"lin"],[1,480,DWA,1.6,FEET+40,"inout"]],
     fx={"spark":hover(820, DWA-260, size=30, gkeys=[[0.0,1.0],[1.6,0.25]])})
# ============ the wind will come; walk straight ============
shot("wind comes", at("l08",0), "seaside_army",
     [A(x=300, pose="stand", speech=False, adjust=dict(CALM, smile=0.6), actions=[["walk",0.0,1.6,{"from":300,"to":540}]])],
     cam=[[0,400,SEA,1.4,FEET+60,"lin"],[1,520,SEA,1.4,FEET+60,"inout"]],
     fx={"spark":gust(980, 60, SEA-150, t0=0.1, dur=1.2, size=44, trail=1.0), "wind":wind(0.14)})
shot("straight", at("l08",2), "seaside_army",
     [A(x=440, pose="stand", speech=False, adjust=dict(HAPPY, eye=1.0), actions=[["walk",0.0,2.0,{"from":440,"to":620}]] + BLINK(1.0))],
     cam=[[0,480,SEA-HEAD+60,4.2,860,"lin"],[1,600,SEA-HEAD+60,4.4,860,"inout"]], size="medium",
     fx={"spark":gust(980, 200, SEA-HEAD+120, t0=0.3, dur=1.1, size=16, trail=0.8)})
# ============ verse card (one dark shot) + loop ============
shot("card", at("l09",0,0.86), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,COS,1.5,FEET+170,"lin"],[1,540,COS,1.62,FEET+170,"inout"]], verse_card="l09",
     fx={"spark":hover(540, COS-400, size=16, gain=0.6)},
     after=[["bloom",0.0,3.2,540,1100,520,0.14]])
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = dict(OPEN_FX(), cam=[[0,560,SEA-190,2.7,960,"lin"],[0.9,440,SEA-190,2.4,960,"inout"],[1,440,SEA-190,2.4,960,"lin"]])
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
