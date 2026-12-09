#!/usr/bin/env python3
"""Short s027 shot plan: five things started, none finished -> Gita 2.41 (the resolved mind is one; the irresolute mind is many-branched, endless).
Idea-object: a VINE OF LIGHT (chains of small glints) sprouting from Arjuna's hand and forking into thin twigs; tips flare and dim in turn;
at the end the forks draw back into one thick bright stem. No real plant. Sets: dwaraka (opening), forest_clearing, gold_army, cosmic.
Voice recorded first; every cut hangs on a real word time."""
import json, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s027"
FEET = 1425; HEAD = 262
DW, FC, GA, COS = 1470, 1450, 1460, 1460                  # floors: dwaraka forest_clearing gold_army cosmic
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
REACH = {"arm_near":[140,15],"hn":1}                                       # hand up and out, the vine grows from it
BLINK = lambda t: [["pose",t,0.14,{"eye":0.0}],["pose",t+0.16,0.16,{"eye":1.0}]]
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
VINE = (0.70, 1.0, 0.55); TIP = (0.85, 1.0, 0.65); GOLD = (1.0, 0.86, 0.50); COOL = (0.80, 0.93, 1.0)

def _pt(root, px, py):
    if isinstance(root, dict): return {"who":root["who"],"joint":root.get("joint","hand"),"dx":root.get("dx",0)+px,"dy":root.get("dy",0)+py}
    return {"world":[root[0]+px, root[1]+py]}
def vine(root, nf=5, L=90, l2=90, spread=120, sc=1.0, face=1, base=0.8, tips_at=None, grow=None, off=None, sub=True, col=VINE, dim=1.0):
    """branching vine of light: stem up from root, nf forks fanning out, each thinner and dimmer toward its tip.
    tips_at: shot-relative times each tip flares; grow: (t0, speed px/s) sprout; off: time the forks go out."""
    out = []
    def add(px, py, size, b, d, **k):
        g = dict(_pt(root, px*sc*face, py*sc), size=size*sc, base=b*dim, peak=0.18, period=1.9, phase=(px*0.013+py*0.007) % 1, color=col, **k)
        if grow or off is not None:
            a_ = grow[0] + d / grow[1] if grow else 0
            g["on"] = [a_, off if off is not None else 99]
        out.append(g)
    step = 15
    for i in range(int(L/step)+1):                                          # stem: thick, bright
        add(0, -i*step, 44, base, i*step)
    for f in range(nf):
        ang = math.radians(-spread/2 + spread*f/max(1, nf-1)) if nf > 1 else 0
        n = int(l2/step)
        for j in range(1, n+1):
            u = j/n; r = j*step
            bend = 0.25*math.sin(u*math.pi)*(1 if ang >= 0 else -1)          # a slight curl
            px = math.sin(ang+bend*0.3)*r; py = -L - math.cos(ang)*r
            add(px, py, 36 - 18*u, base*(1-0.5*u), L + r)
            if sub and j == int(n*0.6):                                       # a little side twig
                a2 = ang + (0.6 if f % 2 else -0.6)
                for m in (1, 2):
                    add(px + math.sin(a2)*m*13, py - math.cos(a2)*m*13, 18, base*0.4, L + r + m*13)
        tx = math.sin(ang)*l2*1.04; ty = -L - math.cos(ang)*l2*1.04         # the tip bud
        k = {"at":[tips_at[f]], "flash":1.0, "gain":1.4} if tips_at and f < len(tips_at) and tips_at[f] is not None else {}
        g_before = len(out); add(tx, ty, 70, 0.35 if tips_at else base*0.6, L + l2, **k)
        out[g_before]["color"] = TIP; out[g_before]["peak"] = 0.25
    return out
def stem(root, L=200, sc=1.0, base=1.0, col=GOLD, t_on=None, grow=None):
    """the one thick bright stem (one-pointed)"""
    out = []
    for i in range(int(L/12)+1):
        for dx in (-7, 7):
            g = dict(_pt(root, dx*sc, -i*12*sc), size=58*sc, base=base, peak=0.25, period=2.1, phase=i*0.05, color=col)
            if t_on is not None or grow: g["on"] = [(t_on or 0) + (i*12/grow if grow else 0), 99]
            out.append(g)
    tip = dict(_pt(root, 0, -L*sc-16*sc), size=120*sc, base=base, peak=0.4, period=1.6, color=col)
    if t_on is not None or grow: tip["on"] = [(t_on or 0) + (L/grow if grow else 0), 99]
    return out + [tip]
def halo(x, y, size=260, color=VINE, **k): return dict({"world":[x,y],"size":size,"base":0.28,"peak":0.15,"period":2.0,"color":color}, **k)
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6,"color":COOL}, **k)
def ember(path, **k):
    d = {"size":40,"flutter":3,"trail":0.35,"color":GOLD,"path":path}; d.update(k); return d
AH = lambda dx=0, dy=-20: {"who":"arjuna","joint":"hand","dx":dx,"dy":dy}
KH = lambda dx=30, dy=-44: {"who":"krishna","joint":"hand","dx":dx,"dy":dy}
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))

# ============ HOOK (l01): five things started, none finished ============
shot("five", 0, "dwaraka",
     [A(x=430, pose="stand", speech=False, adjust=dict(WORRY, **REACH), actions=[["pose",0.5,0.4,{"nod":2},"soft"],["pose",1.1,0.4,{"nod":12},"soft"]] + BLINK(0.9))],
     cam=[[0,470,DW-260,2.5,960,"lin"],[1,475,DW-265,2.75,960,"inout"]], size="medium",
     fx={"glints":vine(AH(), sc=0.95, base=1.25, tips_at=[0.1,0.4,0.7,1.0,1.3]) + [halo(470, DW-460, 360)]})
shot("none finished", at("l01",7), "dwaraka",
     [A(x=430, pose="stand", speech=False, adjust=dict(SAD, **REACH))],
     cam=[[0,450,DW-390,3.6,960,"lin"],[1,450,DW-390,3.9,960,"out"]],
     fx={"glints":vine(AH(), sc=0.95, base=1.2, tips_at=[0.1,0.35,0.6,0.85,1.1], dim=0.8)})
shot("krishna name", at("l01",9), "gold_army",
     [K(x=600, face=-1, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.2,0.6,{"arm_near":[110,40],"hn":4,"smile":0.9},"soft"]])],
     cam=[[0,590,GA-175,2.4,940,"lin"],[1,585,GA-180,2.65,940,"inout"]], size="medium",
     fx={"glints":[crown("krishna", size=120, base=0.22)], "spark":ember([[0,KH(-10,-40)],[2.0,KH(-10,-44)]], size=50, color=VINE, flutter=1, gkeys=[[0,1.4]])})
shot("that mind", at("l01",14), "gold_army",
     [K(x=560, pose="stand", speech=False, adjust=CALM, actions=[["pose",0.3,0.6,{"smile":1.0,"nod":4},"soft"]] + BLINK(1.2))],
     cam=[[0,566,GA-HEAD+4,5.2,820,"lin"],[1,566,GA-HEAD+4,5.9,820,"inout"]], size="medium",
     fx={"glints":[crown("krishna", size=110, base=0.25, at=[0.5])], "spark":ember([[0,660,1180],[2.0,662,1170]], size=30, color=VINE, flutter=2)})
shot("many branched", at("l01",18), "dwaraka",
     [A(x=380, pose="stand", speech=False, adjust=dict(WORRY, **REACH), actions=[["pose",0.4,0.6,{"nod":-4,"brow":2.0},"soft"]])],
     cam=[[0,500,DW,1.25,FEET+40,"lin"],[1,520,DW,1.35,FEET+40,"inout"]],
     fx={"glints":vine(AH(), nf=7, sc=2.0, L=80, l2=110, spread=150, grow=(0.0, 260)) + [halo(520, DW-470, 640)]})
# ============ l02: course, side business, gym, blog, new idea ... all at 20% ============
shot("course", at("l02",1), "dwaraka",
     [A(x=500, pose="stand", speech=False, adjust=dict(WORRY, eye=1.0), actions=[["pose",0.4,0.5,{"nod":4,"brow":2.0},"soft"]] + BLINK(1.4))],
     cam=[[0,506,DW-HEAD+4,5.6,820,"lin"],[1,504,DW-HEAD+4,6.2,820,"inout"]], size="medium",
     fx={"glints":vine((565, DW-120), nf=3, sc=0.5, base=1.2, spread=80, tips_at=[0.3,1.0,1.7], sub=False)})
shot("gym", at("l02",6), "forest_clearing",
     [A(x=520, pose="stand", speech=False, adjust=dict(WORRY, **REACH), actions=[["walk",0.0,1.4,{"from":420,"to":520}]])],
     cam=[[0,440,FC,1.0,FEET+60,"lin"],[1,520,FC,1.08,FEET+60,"inout"]],
     fx={"glints":vine(AH(), sc=1.8, tips_at=[0.2,0.6,1.0,1.4,1.8]) + [halo(560, FC-460, 520)]})
shot("new idea", at("l02",10), "forest_clearing",
     [A(x=480, face=-1, pose="stand", speech=False, adjust=dict(HAPPY, **REACH), actions=[["pose",0.9,0.6,dict(SAD),"soft"]])],
     cam=[[0,420,FC-200,2.7,960,"lin"],[1,415,FC-205,3.0,960,"inout"]], size="medium",
     fx={"glints":vine(AH(), nf=6, sc=1.2, face=-1, spread=140, tips_at=[None,None,None,None,None,0.3], dim=0.75)})
shot("twenty percent", at("l02",12), "forest_clearing",
     [A(x=500, pose="stand", speech=False, adjust=dict(SAD, arm_near=[60,40], hn=1), actions=[["pose",0.5,0.6,{"nod":16},"soft"]])],
     cam=[[0,500,FC-150,2.0,930,"lin"],[1,500,FC-150,2.15,930,"inout"]], size="medium",
     fx={"glints":vine((600, FC-200), nf=5, sc=1.3, dim=0.45, base=0.7) + [halo(600, FC-380, 380, base=0.18)]})
# ============ l03: right before the battle, Krishna told Arjuna this about the mind ============
shot("before battle", at("l03",0), "gold_army",
     [A(x=420, pose="stand", speech=False, adjust=dict(WORRY, **REACH)),
      K(x=680, face=-1, pose="stand", speech=False, adjust=CALM)],
     cam=[[0,560,GA,1.0,FEET+60,"lin"],[1,540,GA,1.1,FEET+60,"inout"]],
     fx={"glints":vine(AH(), sc=1.5, dim=0.6) + [halo(470, GA-470, 460), crown("krishna", size=120)]}, after=[["dust",0.5,6,30]])
shot("told arjuna", at("l03",4), "gold_army",
     [A(x=480, pose="stand", speech=False, adjust=dict(WORRY, arm_near=[60,40], hn=1), actions=[["pose",0.5,0.5,{"nod":-2,"brow":0.5},"soft"]] + BLINK(1.0))],
     cam=[[0,470,GA-190,2.6,960,"lin"],[1,475,GA-195,2.9,960,"inout"]], size="medium",
     fx={"glints":vine((600, GA-190), nf=5, sc=1.0, dim=0.55)})
shot("about the mind", at("l03",8), "cosmic",
     [K(x=540, pose="stand", speech=False, adjust=CALM, actions=[["open_palms",0.2,0.6,{},"soft"],["pose",0.8,0.4,{"smile":0.9},"soft"]])],
     cam=[[0,540,COS,1.5,FEET,"lin"],[1,540,COS,1.65,FEET,"inout"]],
     fx={"spark":ember([[0,540,1250],[0.9,KH(),{"ease":"out","arc":30}],[2.2,KH(30,-50),{"flutter":1}]], size=50, color=VINE, gkeys=[[0,1.0],[0.9,1.7]])},
     after=[["bloom",0.6,1.4,560,1080,420,0.2]])
# ============ l04: Krishna: the resolved mind is one ============
shot("kurunandan", at("l04",0,0.45), "gold_army",
     [K(x=560, face=-1, pose="stand", adjust=CALM, actions=[["pose",0.1,0.8,{"smile":0.8,"nod":-3},"soft"]] + BLINK(1.2))],
     cam=[[0,556,GA-HEAD+4,5.0,800,"lin"],[1,556,GA-HEAD+4,5.8,800,"out"]], size="medium",
     fx={"glints":[crown("krishna", size=120, base=0.2, at=[0.5])], "spark":ember([[0,460,1180],[3.0,460,1170]], size=26, color=GOLD, flutter=2)})
shot("resolved", at("l04",5), "gold_army",
     [A(x=400, pose="stand", speech=False, adjust=dict(WORRY, arm_near=[60,40], hn=1)),
      K(x=640, face=-1, pose="stand", adjust=dict(CALM, arm_near=[120,30], hn=1), actions=[["pose",0.3,0.5,{"nod":4},"soft"]])],
     cam=[[0,520,GA-160,1.9,930,"lin"],[1,525,GA-165,2.05,930,"inout"]], size="medium",
     fx={"glints":stem(KH(-10,-30), L=150, sc=0.8, grow=400)})
shot("only one", at("l04",9), "forest_clearing",
     [A(x=420, pose="stand", speech=False, adjust=dict(CALM, **REACH), actions=[["pose",0.3,0.6,{"smile":0.6,"nod":-3},"soft"]])],
     cam=[[0,480,FC-330,3.0,960,"lin"],[1,480,FC-340,3.3,960,"inout"]], size="medium",
     fx={"glints":stem(AH(), L=180, grow=500) + [halo(500, FC-520, 360, color=GOLD)]})
# ============ l05: but the irresolute mind is many-branched, endless ============
shot("but those", at("l05",0,0.3), "gold_army",
     [K(x=600, pose="stand", adjust=CALM, actions=[["pose",0.2,0.6,{"smile":1.0,"nod":5},"soft"],["pose",1.0,0.5,{"arm_near":[110,40],"hn":4},"soft"]])],
     cam=[[0,620,GA-170,2.4,930,"lin"],[1,630,GA-175,2.6,930,"inout"]], size="medium",
     fx={"glints":[crown("krishna", size=110)], "spark":ember([[0,KH(10,-40)],[2.5,KH(10,-44)]], size=40, color=VINE, flutter=1, gkeys=[[0,1.4]])})
shot("their thoughts", at("l05",7), "dwaraka",
     [A(x=460, face=-1, pose="stand", speech=False, adjust=dict(TENSE, **REACH), actions=[["pose",0.4,0.5,{"eye":1.0},"soft"]])],
     cam=[[0,380,DW-210,2.6,960,"lin"],[1,375,DW-215,2.9,960,"inout"]], size="medium",
     fx={"glints":vine(AH(), nf=8, face=-1, sc=1.15, spread=160, grow=(0.0, 300), dim=0.8)})
shot("many branches", at("l05",10), "dwaraka",
     [A(x=600, pose="stand", speech=False, adjust=dict(WORRY, **REACH), actions=[["pose",0.4,0.6,{"nod":-6,"brow":2.0},"soft"]])],
     cam=[[0,620,DW,1.0,FEET+60,"lin"],[1,600,DW,1.1,FEET+60,"inout"]],
     fx={"glints":vine(AH(), nf=9, sc=2.4, L=70, l2=120, spread=170, dim=0.7) + [halo(640, DW-520, 700)]})
shot("endless", at("l05",12), "cosmic",
     [A(x=540, pose="stand", speech=False, adjust=dict(SAD, eye=1.0), actions=[["pose",0.4,0.6,{"nod":10},"soft"]])],
     cam=[[0,540,COS-150,1.6,900,"lin"],[1,540,COS-150,1.4,900,"inout"]],
     fx={"glints":vine((540, COS-330), nf=9, sc=2.6, L=40, l2=140, spread=200, dim=0.55, grow=(0.0, 320))})
# ============ l06: more branches, thinner each; let four wait; pick one, finish it ============
shot("more branches", at("l06",0), "forest_clearing",
     [A(x=500, face=-1, pose="stand", speech=False, adjust=dict(CALM, **REACH), actions=[["pose",0.3,0.6,{"nod":4},"soft"]])],
     cam=[[0,430,FC-210,2.5,960,"lin"],[1,425,FC-215,2.75,960,"inout"]], size="medium",
     fx={"glints":vine(AH(), nf=7, face=-1, sc=1.2, spread=150, dim=0.8)})
shot("thinner", at("l06",4), "forest_clearing",
     [A(x=500, face=-1, pose="stand", speech=False, adjust=dict(CALM, **REACH))],
     cam=[[0,410,FC-400,3.8,960,"lin"],[1,410,FC-400,4.2,960,"out"]],
     fx={"glints":vine(AH(), nf=7, face=-1, sc=1.0, spread=150, dim=0.9, tips_at=[None,None,None,0.3])})
shot("other four", at("l06",7), "dwaraka",
     [A(x=440, pose="stand", speech=False, adjust=dict(CALM, **REACH), actions=[["pose",0.4,0.6,{"smile":0.6,"nod":3},"soft"]])],
     cam=[[0,520,DW-215,2.4,960,"lin"],[1,522,DW-220,2.6,960,"inout"]], size="medium",
     fx={"glints":vine(AH(), sc=1.25, tips_at=[None,None,0.2,None,None], dim=0.5) + stem(AH(), L=80, sc=0.9, base=0.8)})
shot("let them wait", at("l06",14), "dwaraka",
     [A(x=500, pose="stand", speech=False, adjust=dict(CALM, eye=1.0), actions=[["pose",0.4,0.6,{"smile":0.9,"nod":4},"soft"]] + BLINK(0.9))],
     cam=[[0,494,DW-HEAD+4,5.6,820,"lin"],[1,496,DW-HEAD+4,6.3,820,"inout"]], size="medium",
     fx={"glints":vine((560, DW-110), nf=4, sc=0.5, base=1.3, spread=100, dim=0.45, sub=False) + [crown("arjuna", color=GOLD, size=100, base=0.2)]})
shot("pick one", at("l06",18), "gold_army",
     [A(x=520, pose="stand", speech=False, adjust=dict(CALM, **REACH), actions=[["pose",0.6,0.6,{"smile":0.8,"nod":-2},"soft"]])],
     cam=[[0,560,GA,1.3,FEET+40,"lin"],[1,550,GA,1.42,FEET+40,"inout"]],
     fx={"glints":vine(AH(), sc=1.8, dim=0.7, off=0.7) + stem(AH(), L=200, sc=1.3, t_on=0.5, grow=450) + [halo(570, GA-560, 520, color=GOLD, on=[0.6,99])],
         "spark":ember([[0,AH(-80,-200)],[0.6,AH(0,-90),{"ease":"inout","arc":-30}],[1.4,AH(0,-260),{"ease":"out"}]], size=70, trail=0.5)},
     after=[["bloom",0.6,1.2,560,1000,480,0.18]])
shot("finish it", at("l06",22), "gold_army",
     [A(x=500, face=-1, pose="stand", speech=False, adjust=dict(HAPPY, eye=1.0), actions=[["pose",0.3,0.5,{"brow":0.0,"nod":-4},"soft"]] + BLINK(0.6))],
     cam=[[0,494,GA-HEAD+4,5.4,820,"lin"],[1,494,GA-HEAD+4,6.0,820,"inout"]], size="medium",
     fx={"glints":stem((440, GA-110), L=160, sc=0.6, base=1.4)})
# ============ verse card (one dark shot) + loop ============
shot("card", at("l07",0), "dwaraka",
     [A(x=500, pose="stand", speech=False, adjust=dict(CALM, smile=0.8), actions=[["walk",0.2,3.0,{"from":440,"to":580}]])],
     cam=[[0,500,DW,1.3,FEET,"lin"],[1,540,DW,1.4,FEET,"inout"]], verse_card="l07",
     fx={"spark":ember([[0,AH(0,-20)],[9,AH(0,-22)]], size=30, flutter=1)})
S.append({"name":"loop","at": round((tl["duration"]-1.3)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,475,DW-265,2.75,960,"lin"],[0.9,470,DW-260,2.5,960,"inout"],[1,470,DW-260,2.5,960,"lin"]],
              "glints":vine(AH(), sc=0.95, base=1.25, tips_at=[0.1,0.4,0.7]) + [halo(470, DW-460, 360)]}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
