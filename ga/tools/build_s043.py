#!/usr/bin/env python3
"""Short s043 (ENGLISH): in bed at eleven, still answering your boss? -> Gita 2.58 (when, like a tortoise drawing in its
limbs from every side, one withdraws the senses from the objects of sense, then his understanding is steady).
Idea-object: THREADS OF LIGHT: five thick dotted lines of warm light running out from his chest to five small pinging
lights in the dark, like limbs stretched too far. Each ping tugs his head. With each phrase of the verse one thread draws
back into him (far end first) and its ping goes quiet; on "steady" all five are in and one calm round glow flares where
they met. No tortoise is drawn (the verse's word only); no phone in the hand. Office messages are the narrator's example
(said in l08/l09); not a Mahabharata event. Structure from build_s039.py (helpers) and build_s031.py (seated bed geometry).
Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s043"
FEET = 1425; HEAD = 262
BED, PAL, SA, CO = 1470, 1470, 1460, 1450          # floors: bedchamber palace_night seaside_army cosmic
TL = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
W = {l["id"]: [w["start"] for w in l["words"]] for l in TL["lines"]}
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
def t0(line, word=0, lead=0.06): return W[line][word] - lead
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
KPALM = {"arm_near":[80,16],"hn":1}
def TUG(ts):                                        # each ping tugs his head toward it
    out = []
    for i, t in enumerate(ts):
        out.append(["pose", t, 0.16, {"nod": (-6 if i % 2 else 14), "lean": (-3 if i % 2 else 5)}, "soft"])
    return out
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
GOLD = (1.0, 0.80, 0.42); PING = (1.0, 0.93, 0.78); COOL = (0.78, 0.92, 1.0); CALMC = (1.0, 0.88, 0.60)
# five limbs, "from every side" (offsets from the chest, standing scale-2 units; seated uses 0.8x)
OFF = [(-210, -190), (-245, -20), (-180, 140), (165, -200), (185, 70)]
# absolute times each thread starts drawing back: "drawing", "side", "senses", "objects", "understanding"
R = [W["l05"][4], W["l05"][10], W["l06"][3], W["l06"][6], W["l07"][2]]
STEADY = W["l07"][4]
# seated: limbs fan out over the dark window side (the wall right of x~800 is lit orange)
OFFS = [(-250, -190), (-280, -50), (-230, 100), (-120, -270), (20, -300)]
def threads(c, start, ret=None, k=1.0, n=8, size=15, color=GOLD, dur=0.55, who=None, keep=(0, 1, 2, 3, 4), ping=24):
    """c = chest world (x,y) or None with who= (joint heart). ret = absolute retract times per thread (None = all stay out).
    Far dots go out first; the ping at the far end goes quiet when the retraction starts."""
    out = []; size = round(size * 1.7); ping = round(ping * 1.4)
    for i in keep:
        dx, dy = (OFF if who else OFFS)[i][0] * k, (OFF if who else OFFS)[i][1] * k
        r = None if ret is None else ret[i] - start
        if r is not None and r + dur < 0: continue
        for j in range(1, n + 1):
            u = j / n
            g = {"size":size,"base":0.95,"peak":0.0,"period":1e4,"color":color,"gain":2.0}
            if who: g.update({"who":who,"joint":"heart","dx":round(dx * u),"dy":round(dy * u)})
            else: g["world"] = [round(c[0] + dx * u), round(c[1] + dy * u)]
            if r is not None: g["on"] = [-1, round(r + dur * (1 - u) + 0.05, 3)]
            out.append(g)
            if j % 2 == 0:
                h = dict(g, size=size * 4, base=0.16, gain=1.0); out.append(h)
        # ping light (pulsing) + halo at the far end
        for sz, base, peak in ((ping, 0.95, 0.9), (ping * 4, 0.22, 0.3)):
            g = {"size":sz,"base":base,"peak":peak,"period":0.55 + 0.09 * i,"color":PING,"gain":2.2 if sz == ping else 1.0}
            if who: g.update({"who":who,"joint":"heart","dx":round(dx * 1.08),"dy":round(dy * 1.08)})
            else: g["world"] = [round(c[0] + dx * 1.08), round(c[1] + dy * 1.08)]
            if r is not None: g["on"] = [-1, round(r, 3)]
            out.append(g)
    return out
def glow(c=None, who=None, size=70, on=None, flash=(), base=0.95):
    out = []
    for sz, b in ((size, base), (size * 3, 0.24)):
        g = {"size":sz,"base":b,"peak":0.25,"period":3.0,"color":CALMC,"gain":1.8 if sz == size else 1.0}
        if who: g.update({"who":who,"joint":"heart","dx":0,"dy":4})
        else: g["world"] = list(c)
        if on: g["on"] = list(on)
        if flash: g["at"] = list(flash); g["flash"] = 0.9
        out.append(g)
    return out
def crown(who, **k): return dict({"who":who,"joint":"crown","size":110,"base":0.16,"peak":0.6,"period":2.6,"color":COOL}, **k)
def fxs(gl, sp=None, **k):
    d = {"glints":gl, **k}
    if sp: d["spark"] = sp
    return d
# seated on the bed's edge (s031 geometry)
BX = 820; BST = ["stool", BX, 1412, 74]
ASIT = lambda **k: A(x=BX, support="stool", pose="sit", face=-1, speech=False, **k)
SC = (812, 1315)                                   # seated chest, world (from a --debug still)
# ============ HOOK (bedchamber, 11 p.m.): five threads out to five pings; each ping tugs his head ============
OPEN_CAM = [[0,760,1220,2.9,900,"lin"],[1,760,1220,3.05,900,"inout"]]
shot("pings", 0, "bedchamber", [ASIT(adjust=dict(WORRY), actions=TUG([0.3, 0.9, 1.5, 2.1, 2.7]) + BLINK(3.0))],
     cam=OPEN_CAM, before=[BST], size="medium", fx=fxs(threads(SC, 0, k=0.85, size=16)))
shot("boss", at("l01",5), "bedchamber", [ASIT(adjust=dict(TENSE), actions=TUG([0.2, 0.7]))],
     cam=[[0,760,1300,5.0,960,"lin"],[1,760,1300,5.4,960,"inout"]], before=[BST], size="insert",
     fx=fxs(threads(SC, 0, k=0.85, size=12, keep=(0, 1, 3))))
# ============ lights off, five chats keep pinging ============
shot("lights off", at("l02",0), "bedchamber", [ASIT(adjust=dict(SAD), actions=TUG([1.2, 1.9]) + BLINK(0.6))],
     cam=[[0,780,BED,2.2,FEET+20,"lin"],[1,770,BED-6,2.3,FEET+20,"inout"]], before=[BST], size="wide",
     fx=fxs(threads(SC, 0, k=1.0, size=22, ping=34)))
shot("five chats", at("l02",3), "bedchamber", [ASIT(adjust=dict(WORRY), actions=TUG([0.15, 0.55, 0.95, 1.35, 1.75]))],
     cam=[[0,800,1265,4.6,880,"lin"],[1,800,1265,4.9,880,"inout"]], before=[BST], size="medium",
     fx=fxs(threads(SC, 0, k=0.85, size=12)))
# ============ every ping pulls your head back to work (palace_night, standing) ============
shot("every ping", at("l03",0), "bedchamber",
     [A(x=560, pose="stand", speech=False, adjust=dict(WORRY), actions=[["walk",0.0,1.0,{"from":540,"to":600}]] + TUG([0.5, 0.9]))],
     cam=[[0,560,BED-200,3.0,1000,"lin"],[1,570,BED-200,3.2,1000,"inout"]], size="medium",
     fx=fxs(threads(None, 0, who="arjuna", size=16, ping=28)))
shot("pulls head", at("l03",2), "palace_night",
     [A(x=540, face=-1, pose="stand", speech=False, adjust=dict(TENSE), actions=TUG([0.25, 0.7, 1.2]) + BLINK(1.6))],
     cam=[[0,540,PAL-HEAD+6,6.0,820,"lin"],[1,540,PAL-HEAD+6,6.5,820,"inout"]], size="closeup",
     fx=fxs(threads(None, 0, who="arjuna", size=10, ping=18, keep=(0, 3))))
# ============ Krishna's picture for switching off (seaside, blue-white) ============
shot("krishna picture", at("l04",0), "seaside_army",
     [K(x=600, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["walk",0.0,0.9,{"from":660,"to":600}],["open_palms",1.0,0.6,{},"soft"]] + BLINK(1.8))],
     cam=[[0,590,SA-205,2.9,940,"lin"],[1,585,SA-210,3.1,940,"inout"]], size="medium",
     fx=fxs([crown("krishna")] + glow(who="krishna", size=50, base=0.6)))
shot("tortoise", at("l04",5), "seaside_army",
     [K(x=560, face=-1, pose="stand", speech=False, adjust=dict(CALM, **KPALM), actions=BLINK(0.9))],
     cam=[[0,520,SA-HEAD+20,5.2,820,"lin"],[1,520,SA-HEAD+20,5.6,820,"inout"]], size="closeup",
     fx=fxs([{"who":"krishna","joint":"hand","dx":0,"dy":-26,"size":64,"base":0.95,"peak":0.3,"period":2.4,"color":COOL,"gain":2.0},
             {"who":"krishna","joint":"hand","dx":0,"dy":-26,"size":190,"base":0.25,"peak":0.2,"period":2.4,"color":COOL}]))
# ============ Krishna 2.58: one thread draws back with each phrase ============
s = t0("l05",0)
shot("like tortoise", at("l05",0), "seaside_army",
     [A(x=380, pose="stand", speech=False, adjust=dict(WORRY), actions=TUG([0.4, 1.2]) + BLINK(1.6)),
      K(x=680, face=-1, pose="stand", adjust=CALM, actions=[["open_palms",0.2,0.8,{},"soft"]])],
     cam=[[0,530,SA,2.2,FEET+30,"lin"],[1,530,SA-8,2.3,FEET+30,"inout"]], size="wide",
     fx=fxs(threads(None, s, R, who="arjuna", size=20, ping=30, color=COOL, keep=(0, 1, 2, 3)) + [crown("krishna")]))
s = t0("l05",4)
shot("drawing in", at("l05",4), "seaside_army",
     [A(x=480, face=1, pose="stand", speech=False, adjust=dict(WORRY), actions=[["pose",0.3,0.5,{"nod":4,"brow":0.4},"soft"]] + BLINK(1.2))],
     cam=[[0,500,SA-200,3.4,1000,"lin"],[1,500,SA-200,3.7,1000,"inout"]], size="medium",
     fx=fxs(threads(None, s, R, who="arjuna", size=16, ping=26, color=COOL)))
s = t0("l05",9)
shot("every side", at("l05",9), "seaside_army",
     [A(x=500, face=-1, pose="stand", speech=False, adjust=dict(CALM), actions=BLINK(0.5))],
     cam=[[0,520,SA-170,6.4,960,"lin"],[1,520,SA-170,6.0,960,"out"]], size="insert",
     fx=fxs(threads(None, s, R, who="arjuna", k=0.5, size=11, ping=18, color=COOL)))
s = t0("l06",0)
shot("withdraws", at("l06",0), "palace_night",
     [K(x=600, face=-1, pose="stand", adjust=dict(CALM, **KPALM), actions=BLINK(1.0))],
     cam=[[0,590,PAL-HEAD+8,5.4,820,"lin"],[1,590,PAL-HEAD+8,5.9,820,"inout"]], size="closeup",
     fx=fxs([crown("krishna", size=90, base=0.2),
             {"who":"krishna","joint":"hand","dx":0,"dy":-26,"size":54,"base":0.95,"peak":0.3,"period":2.4,"color":CALMC,"gain":2.0},
             {"who":"krishna","joint":"hand","dx":0,"dy":-26,"size":160,"base":0.25,"peak":0.2,"period":2.4,"color":CALMC}]))
s = t0("l06",3)
shot("senses", at("l06",3), "bedchamber",
     [A(x=600, pose="stand", speech=False, adjust=dict(WORRY), actions=[["pose",0.4,0.6,{"nod":2,"brow":0.2,"lean":0},"soft"]])],
     cam=[[0,560,BED-215,4.0,980,"lin"],[1,560,BED-215,4.3,980,"inout"]], size="medium",
     fx=fxs(threads(None, s, R, who="arjuna", size=14, ping=24)))
s = t0("l06",6)
shot("objects", at("l06",6), "bedchamber",
     [A(x=560, pose="stand", speech=False, adjust=dict(CALM), actions=BLINK(0.9)),
      K(x=860, face=-1, pose="stand", speech=False, adjust=CALM)],
     cam=[[0,700,BED,2.2,FEET+30,"lin"],[1,700,BED-8,2.3,FEET+30,"inout"]], size="wide",
     fx=fxs(threads(None, s, R, who="arjuna", size=20, ping=30) + [crown("krishna")]))
# ============ cosmic: still breath, then BIG MOMENT "steady": all in, one calm round glow ============
s = t0("l07",0)
shot("then his", at("l07",0), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=dict(CALM, eye=1.0))],
     cam=[[0,540,CO-200,3.0,960,"lin"],[1,540,CO-200,3.1,960,"inout"]], size="medium",
     fx=fxs(threads(None, s, R, who="arjuna", size=18, ping=28, dur=1.0)))
s = t0("l07",4)
shot("steady", at("l07",4), "cosmic",
     [A(x=540, face=-1, pose="stand", speech=False, adjust=dict(CALM), actions=[["pose",0.3,0.6,{"smile":1.0,"nod":-3},"soft"]] + BLINK(1.4))],
     cam=[[0,540,CO-HEAD+30,4.4,880,"lin"],[1,540,CO-HEAD+30,4.8,880,"inout"]], size="medium",
     fx={"glints":glow(who="arjuna", size=80, flash=[0.08]),
         "spark":{"size":30,"color":CALMC,"trail":0.1,"flutter":0,"t_in":0.01,
                  "path":[[0,{"who":"arjuna","joint":"heart","dy":4}],[9,{"who":"arjuna","joint":"heart","dy":4}]],
                  "gkeys":[[0.0,0.0],[0.35,2.6],[1.2,1.2]]}},
     after=[["bloom",0.05,1.6,540,1000,520,0.28]])
# ============ honesty: the verse is about a steady mind; office is my example; nobody says ignore your job ============
shot("verse about", at("l08",0), "cosmic",
     [K(x=600, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["open_palms",0.3,0.8,{},"soft"]] + BLINK(1.6)),
      A(x=380, pose="stand", speech=False, adjust=CALM)],
     cam=[[0,500,CO,2.25,FEET+30,"lin"],[1,505,CO-8,2.35,FEET+30,"inout"]], size="wide",
     fx=fxs([crown("krishna")] + glow(who="arjuna", size=60)))
shot("my example", at("l08",7), "bedchamber",
     [ASIT(adjust=dict(CALM), actions=[["pose",0.3,0.6,{"nod":4,"smile":0.4},"soft"]] + BLINK(1.4))],
     cam=[[0,760,1250,3.3,940,"lin"],[1,762,1250,3.5,940,"inout"]], before=[BST], size="medium",
     fx=fxs(threads(SC, 0, k=0.85, size=9, keep=(0, 3), ping=16) + glow(SC, size=44)))
shot("nobody", at("l09",0), "seaside_army",
     [A(x=380, pose="stand", speech=False, adjust=dict(CALM), actions=[["walk",0.0,2.0,{"from":370,"to":480}]] + BLINK(1.5))],
     cam=[[0,470,SA,2.2,FEET,"lin"],[1,500,SA-8,2.3,FEET,"inout"]], size="wide",
     fx=fxs(glow(who="arjuna", size=50)))
shot("your job", at("l09",5), "seaside_army",
     [A(x=480, face=-1, pose="stand", speech=False, adjust=dict(HAPPY), actions=[["pose",0.3,0.5,{"nod":6},"soft"],["pose",0.8,0.4,{"nod":-2},"soft"]])],
     cam=[[0,490,SA-HEAD+8,6.2,820,"lin"],[1,490,SA-HEAD+8,5.8,820,"out"]], size="closeup",
     fx=fxs(glow(who="arjuna", size=40)))
# ============ when work is done: draw your limbs in, one by one (palace_night) ============
shot("work done", at("l10",0), "bedchamber",
     [A(x=520, pose="stand", speech=False, adjust=dict(WORRY), actions=[["walk",0.0,1.4,{"from":500,"to":620}]])],
     cam=[[0,600,BED,2.2,FEET+20,"lin"],[1,630,BED-8,2.3,FEET+20,"inout"]], size="full",
     fx=fxs(threads(None, 0, who="arjuna", size=20, ping=30)))
s = t0("l10",5)
L10 = [W["l10"][5], W["l10"][7], W["l10"][9], W["l10"][10], W["l10"][11]]
shot("limbs in", at("l10",5), "palace_night",
     [A(x=540, face=-1, pose="stand", speech=False, adjust=dict(CALM), actions=[["pose",1.4,0.6,{"smile":0.9,"nod":-2},"soft"]] + BLINK(0.6))],
     cam=[[0,560,PAL-200,3.3,1000,"lin"],[1,560,PAL-200,3.5,1000,"inout"]], size="medium",
     fx=fxs(threads(None, s, L10, who="arjuna", size=16, ping=26, dur=0.35) + glow(who="arjuna", size=56, on=[L10[-1] - s + 0.3, 99])))
# ============ bedchamber again: mute the group, mind comes home ============
shot("mute", at("l11",0), "bedchamber",
     [ASIT(adjust=dict(CALM), actions=BLINK(0.9))],
     cam=[[0,780,1300,4.0,960,"lin"],[1,780,1300,4.3,960,"inout"]], before=[BST], size="insert",
     fx=fxs(threads(SC, t0("l11",0), [W["l11"][1]] * 5, k=0.85, size=12, keep=(0,), dur=0.4) + glow(SC, size=40)))
shot("come home", at("l11",3), "bedchamber",
     [ASIT(adjust=dict(CALM, eye=1.0), actions=[["pose",0.6,1.0,{"nod":6,"smile":0.8},"soft"]] + BLINK(1.8))],
     cam=[[0,780,BED,2.2,FEET+20,"lin"],[1,780,BED-6,2.3,FEET+20,"inout"]], before=[BST], size="wide",
     fx=fxs(glow(SC, size=70)))
# ============ verse card (plain dark) + loop ============
shot("card", at("l11",11,0.3), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=CALM, actions=[["namaste",0.6,1.0,{},"soft"]])],
     cam=[[0,540,CO,1.5,FEET+170,"lin"],[1,540,CO,1.62,FEET+170,"inout"]], verse_card="l12",
     fx={"spark":{"size":22,"color":CALMC,"flutter":0,"trail":0.5,"gain":0.8,"path":[[0,470,1150,{"ease":"lin"}],[7.5,610,1150,{"ease":"inout"}]]}},
     after=[["bloom",0.0,3.2,540,1100,520,0.14]])
S.append({"name":"loop","at": round((TL["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,760,1220,3.05,900,"lin"],[0.9,760,1220,2.9,900,"inout"],[1,760,1220,2.9,900,"lin"]],
              "glints":threads(SC, 0, k=0.85, size=16)}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
