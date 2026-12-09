#!/usr/bin/env python3
"""Short s004 shot plan: got what you wanted, still empty -> Gita 2.70 (rivers flow into the full, unmoved ocean).
Idea-object: DROPS / RIBBONS OF RIVER LIGHT (cool blue-white). Early they fall into Arjuna's open palms and vanish
(each new thing he gets); in Krishna's answer they become streams pouring into a still sea; at the end a drop
lands and stays. Modern objects (phone, job, city) are modern illustration, not a Mahabharata event.
Voice recorded first; every cut hangs on a real word time."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import ga_env
EP = Path(__file__).resolve().parents[1] / "episodes/s004"
HEAD = 262
FP, FD, FS, FC = 1470, 1458, 1460, 1450      # floors: palace_night, dwaraka, seaside_army, cosmic
def at(line, word=0, lead=0.06): return {"line": line, "word": word, "lead": lead}
A = lambda **k: {"character":"arjuna","scale":2.0, **k}
K = lambda **k: {"character":"krishna","scale":2.0, **k}
WORRY = {"brow":1.0,"nod":8}; SAD = {"brow":-1.0,"smile":-1.0,"nod":13,"lean":3}
TENSE = {"brow":3.0,"eye":0.0,"nod":10,"lean":4}; CALM = {"smile":0.7}; HAPPY = {"smile":1.0,"nod":-3,"brow":0.3}
S = []; FX = {}
def shot(name, when, set_, cast, cam, fx=None, **k):
    c0, c1 = cam[0], cam[-1]
    S.append({"name":name,"at":when,"set":set_,"camera":[[c0[1], round(c0[2]-(c0[4]-960)/c0[3],1), c0[3]],[c1[1], round(c1[2]-(c1[4]-960)/c1[3],1), c1[3]]],"cast":cast, **k})
    FX[name] = dict(fx or {}, cam=cam)
RIVER = (0.62, 0.86, 1.0); COOL = (0.80, 0.93, 1.0); SCREEN = (0.50, 0.72, 1.0); WARM = (1.0, 0.72, 0.34)
def J(who="arjuna", joint="hand", dx=0, dy=0): return {"who":who,"joint":joint,"dx":dx,"dy":dy}
def crown(who, **k): return dict({"who":who,"joint":"crown","size":120,"base":0.16,"peak":0.85,"period":2.6}, **k)
def drops(target, starts, fall=0.5, hold=0.3, h=300, stay=False, **k):
    """drops of light falling from h px above target into it; each vanishes after `hold` s (unless stay)."""
    path = []; gk = []
    up = dict(target, dy=target.get("dy", 0) - h) if isinstance(target, dict) else None
    for i, s in enumerate(starts):
        last = stay and i == len(starts) - 1
        top = [s, up] if up else [s, target[0], target[1] - h]
        bot = [s + fall, target, {"ease":"in","flutter":1}] if up else [s + fall, target[0], target[1], {"ease":"in","flutter":1}]
        path += [top, bot]
        gk += [[s, 0.0], [s + 0.08, 1.0], [s + fall, 1.25]]
        if last: gk += [[s + fall + 0.4, 1.0]]
        else:
            hb = [s + fall + hold, target, {"flutter":1}] if up else [s + fall + hold, target[0], target[1], {"flutter":1}]
            path += [hb]; gk += [[s + fall + hold, 0.0]]
    d = {"size":24,"flutter":1,"trail":0.22,"color":RIVER,"path":path,"gkeys":gk}; d.update(k); return d
def flow(path, **k):
    d = {"size":26,"flutter":3,"trail":0.55,"color":RIVER,"path":path}; d.update(k); return d
def sea(x, y, **k): return dict({"world":[x, y],"size":170,"base":0.3,"peak":0.4,"period":2.9,"color":COOL}, **k)
PALMS = dict(pose="open_palms")
# ============ HOOK: got what he wanted, the drops vanish in his palms ============
shot("palms", 0, "palace_night",
     [A(x=400, speech=False, adjust={"smile":0.6,"nod":6}, **PALMS,
        actions=[["pose",0.75,0.5,{"smile":-0.6,"brow":1.4,"nod":10},"soft"],["pose",1.5,0.14,{"eye":0.0}],["pose",1.66,0.16,{"eye":1.0}],["pose",2.0,0.5,dict(SAD),"soft"]])],
     cam=[[0,440,FP-150,3.3,1080,"lin"],[1,440,FP-160,3.7,1080,"inout"]],
     fx={"spark":drops(J(), [-0.3, 1.2], fall=0.6, hold=0.4, size=32, trail=0.3)}, after=[["chamber_fg",-60]], size="medium")
shot("still empty", at("l01",4), "palace_night",
     [A(x=520, speech=False, adjust=dict(SAD, nod=8), **PALMS,
        actions=[["pose",0.3,0.6,{"brow":2.0,"nod":4},"soft"],["pose",1.3,0.14,{"eye":0.0}],["pose",1.46,0.16,{"eye":1.0}],["pose",1.8,0.6,{"nod":14},"soft"]])],
     cam=[[0,528,FP-HEAD+4,5.6,840,"lin"],[1,528,FP-HEAD+4,6.3,840,"inout"]], size="medium",
     fx={"spark":flow([[0,J("arjuna","crown",70,-200)],[2.6,J("arjuna","crown",70,260),{"ease":"in","flutter":1}]],flutter=1,size=20,trail=0.3,gkeys=[[0,0.9],[1.8,0.9],[2.6,0.0]])})
shot("ocean answer", at("l01",10), "seaside_army",
     [K(x=700, face=-1, speech=False, pose="stand", adjust=CALM, actions=[["pose",0.6,0.8,{"nod":-4,"smile":0.9},"soft"]])],
     cam=[[0,620,FS,1.5,1425,"lin"],[1,580,FS,1.2,1425,"out"]],
     fx={"spark":flow([[0,820,900],[1.4,540,1180,{"ease":"inout","arc":60,"flutter":4}],[2.8,300,1300,{"ease":"inout","arc":30,"flutter":2}]],gkeys=[[0,0.0],[0.3,1.0],[2.4,1.2]]),
         "glints":[sea(300,1300,at=[2.3])]}, after=[["bloom",1.8,1.2,300,1250,420,0.18]])
# ============ new phone, new job, new city... then the same emptiness (modern illustration) ============
shot("new phone", at("l02",0), "dwaraka",
     [A(x=480, speech=False, pose="stand", adjust=dict(HAPPY, arm_near=[60,110], hn=2), actions=[["pose",0.4,0.4,{"nod":4},"soft"]])],
     cam=[[0,500,FD-150,2.4,1000,"lin"],[0.3,500,FD-160,2.9,1000,"whip_in"],[1,500,FD-165,3.0,1000,"inout"]],
     fx={"shutter":1.5,"glints":[{"shape":"phone","who":"arjuna","joint":"hand","dx":10,"dy":-14,"size":60,"base":0.7,"peak":0.7,"period":99,"at":[0.15],"flash":0.45,"color":SCREEN}],
         "spark":drops(J(dx=10,dy=-14), [-0.35], fall=0.45, hold=0.1, size=20)}, size="medium")
shot("new job", at("l02",2), "dwaraka",
     [A(x=600, face=-1, speech=False, pose="stand", adjust=CALM, actions=[["open_palms",0.0,0.4,{},"soft"],["pose",0.5,0.4,{"smile":1.0,"nod":-4}]])],
     cam=[[0,560,FD,1.6,1425,"lin"],[1,600,FD,1.7,1425,"inout"]],
     fx={"spark":drops(J(), [0.15], fall=0.4, hold=0.5)})
shot("new city", at("l02",4), "dwaraka",
     [A(x=300, speech=False, pose="stand", adjust=HAPPY, actions=[["walk",0.0,1.8,{"from":260,"to":560}],["pose",1.9,0.5,{"nod":-4,"smile":1.0},"soft"]])],
     cam=[[0,400,FD,1.15,1440,"lin"],[1,520,FD,1.25,1440,"inout"]],
     fx={"spark":flow([[0,J("arjuna","crown",30,-50)],[2.4,J("arjuna","crown",30,-50)]],flutter=3,size=22,trail=0.2)},
     after=[["dust",1.3,9,36]])
shot("joy", at("l02",6), "dwaraka",
     [A(x=520, speech=False, adjust=dict(HAPPY, smile=1.0, nod=4), **PALMS, actions=[["pose",0.5,0.4,{"nod":-2},"soft"],["pose",1.0,0.14,{"eye":0.0}],["pose",1.16,0.16,{"eye":1.0}]])],
     cam=[[0,545,FD-190,3.5,920,"lin"],[1,545,FD-185,3.8,920,"inout"]], size="medium",
     fx={"spark":flow([[0,J()],[2,J()]],flutter=1,size=26,trail=0.1,gkeys=[[0,1.3],[1.4,1.0]])})
shot("emptiness", at("l02",11), "palace_night",
     [A(x=520, speech=False, adjust=dict(CALM, nod=12), **PALMS, actions=[["pose",0.5,0.8,dict(SAD, brow=1.6),"soft"]])],
     cam=[[0,560,FP-150,4.6,1060,"lin"],[1,560,FP-150,5.0,1060,"inout"]], size="medium",
     fx={"spark":flow([[0,J()],[2,J()]],flutter=0.6,size=24,trail=0.1,gkeys=[[0,1.0],[0.3,1.0],[1.1,0.0]]),
         "glints":[{"who":"arjuna","joint":"hand","size":60,"base":0.12,"peak":0.25,"period":1.7,"color":RIVER}]}, after=[["chamber_fg",-60]])
# ============ "just one more thing" ============
shot("we think", at("l03",0), "palace_night",
     [A(x=640, face=-1, speech=False, pose="stand", adjust=TENSE, actions=[["walk",0.0,1.3,{"from":660,"to":460}],["pose",1.2,0.4,{"nod":4,"eye":1.0},"soft"]])],
     cam=[[0,600,FP,1.55,1425,"lin"],[1,500,FP,1.6,1425,"inout"]],
     fx={"spark":flow([[0,260,1120],[1.5,280,1110]],flutter=5,size=20,gkeys=[[0,0.5]])}, after=[["chamber_fg",-60]])
shot("one more", at("l03",3), "palace_night",
     [A(x=460, face=-1, speech=False, pose="stand", adjust=dict(WORRY, nod=-6), actions=[["pose",0.4,0.5,{"smile":0.4,"brow":0.6,"nod":-10},"soft"],["pose",1.2,0.14,{"eye":0.0}],["pose",1.36,0.16,{"eye":1.0}]])],
     cam=[[0,450,FP-HEAD-20,5.0,860,"lin"],[1,452,FP-HEAD-20,5.4,860,"out"]], size="medium",
     fx={"spark":flow([[0,J("arjuna","crown",-70,-130)],[2,J("arjuna","crown",-66,-120)]],flutter=4,size=20,trail=0.2,gkeys=[[0,0.0],[0.4,1.2]])})
shot("fill up", at("l03",7), "palace_night",
     [A(x=460, face=-1, speech=False, pose="stand", adjust=WORRY, actions=[["right_hand",0.0,0.6,{},"big"],["pose",0.9,0.5,dict(SAD),"soft"]])],
     cam=[[0,470,FP-120,2.3,1060,"lin"],[0.25,470,FP-120,2.6,1060,"whip_in"],[1,460,FP-120,2.5,1060,"inout"]],
     fx={"spark":flow([[0,J(dy=-40)],[0.45,J(dy=-40)],[1.4,260,900,{"ease":"inout","arc":40,"flutter":5}]],flutter=2,size=22,gkeys=[[0,1.0],[0.5,1.1],[1.4,0.0]])}, after=[["chamber_fg",-60]], size="medium")
# ============ Krishna and the ocean ============
shot("krishna ocean", at("l04",0), "seaside_army",
     [A(x=380, speech=False, pose="stand", adjust=WORRY, actions=[["pose",0.8,0.6,{"nod":2,"brow":0.4},"soft"]]),
      K(x=620, face=-1, speech=False, pose="stand", adjust=CALM, actions=[["open_palms",0.2,0.7,{},"soft"]])],
     cam=[[0,520,FS,1.15,1425,"lin"],[0.3,500,FS,1.35,1425,"whip_in"],[1,500,FS,1.4,1425,"inout"]],
     fx={"blur_q":1,"spark":flow([[0,J("krishna","hand",-20,-30)],[0.5,J("krishna","hand",-20,-30)],[1.6,200,1150,{"ease":"inout","arc":80,"flutter":3}]],gkeys=[[0,0.4],[0.5,1.2]]),
         "glints":[crown("krishna", color=COOL, phase=0.2)]}, after=[["bloom",1.2,0.6,200,1150,360,0.14]])
shot("the ocean", at("l04",6), "seaside_army",
     [K(x=600, face=-1, speech=False, **PALMS, adjust=CALM, actions=[["pose",0.6,0.8,{"nod":-4,"smile":0.9},"soft"]])],
     cam=[[0,560,FS-150,2.4,1060,"lin"],[1,620,FS-150,2.6,1060,"inout"]], size="medium",
     fx={"spark":flow([[0,300,1100],[1.5,J("krishna","hand"),{"ease":"inout","arc":60,"flutter":2}],[2.2,J("krishna","hand"),{"flutter":1}]],gkeys=[[0,0.6],[1.5,1.2]]),
         "glints":[crown("krishna", color=COOL, phase=0.5)]})
# ============ Krishna: rivers into the full, unmoved ocean ============
shot("rivers", at("l05",0), "cosmic",
     [K(x=540, **PALMS, actions=[["pose",0.4,0.6,{"smile":0.8,"nod":4},"soft"]])],
     cam=[[0,540,FC,1.3,FC+60,"lin"],[1,540,FC,1.45,FC+60,"inout"]],
     fx={"spark":flow([[0,820,700],[0.7,380,900,{"ease":"inout","arc":-40,"flutter":3}],[1.6,J("krishna","hand"),{"ease":"inout","arc":40,"flutter":2}]],trail=0.7)},
     after=[["bloom",0.0,1.6,540,1000,520,0.18]])
shot("full ocean", at("l05",6), "seaside_army",
     [K(x=320, pose="stand", adjust=CALM, actions=[["open_palms",0.4,0.8,{},"soft"]])],
     cam=[[0,520,FS,1.05,1440,"lin"],[1,520,FS,1.18,1440,"inout"]],
     fx={"spark":flow([[0,J("krishna","hand",20,-30)],[1.2,700,1240,{"ease":"inout","arc":90,"flutter":3}],[2.4,820,1290,{"ease":"out","flutter":1}]],trail=0.7,gkeys=[[0,1.0],[2.0,1.2],[2.5,0.6]]),
         "glints":[sea(820,1290,at=[1.4],base=0.35)]}, after=[["bloom",1.2,1.3,800,1260,400,0.2]])
# ============ so too: desires flow in, peace ============
shot("so too", at("l06",0), "seaside_army",
     [K(x=620, face=-1, pose="stand", adjust={"arm_near":[40,120],"hn":1,"smile":0.7}, actions=[["pose",0.2,0.5,{"nod":4},"soft"]])],
     cam=[[0,610,FS-200,3.4,940,"lin"],[1,610,FS-205,3.7,940,"inout"]], size="medium",
     fx={"spark":flow([[0,J("krishna","heart",-60,-90)],[0.8,J("krishna","heart"),{"ease":"inout","arc":20,"flutter":1}]],flutter=1,gkeys=[[0,0.8],[0.8,1.3]])})
shot("all desires", at("l06",4), "seaside_army",
     [A(x=420, speech=False, pose="stand", adjust=dict(CALM, smile=0.2), actions=[["pose",0.6,0.6,{"brow":0.8,"nod":-2},"soft"],["pose",1.6,0.6,{"smile":0.7,"nod":4},"soft"]])],
     cam=[[0,380,FS-160,2.6,1040,"lin"],[1,440,FS-160,2.7,1040,"inout"]], size="medium",
     fx={"spark":flow([[0,820,980],[0.8,J("arjuna","heart"),{"ease":"in","arc":40,"flutter":3}],[1.2,700,1000,{"ease":"out","arc":30,"flutter":3}],[1.8,J("arjuna","heart"),{"ease":"in","arc":30,"flutter":2}],[2.3,J("arjuna","heart"),{"flutter":0.6}]],trail=0.4,gkeys=[[0,0.9],[1.8,1.3],[2.3,1.0]])})
shot("peace", at("l06",10), "seaside_army",
     [K(x=620, face=-1, pose="stand", adjust=CALM, actions=[["pose",0.2,0.8,{"smile":1.0,"nod":-3},"soft"],["pose",1.2,0.14,{"eye":0.0}],["pose",1.36,0.16,{"eye":1.0}],["pose",2.0,0.6,{"nod":5},"soft"]])],
     cam=[[0,612,FS-HEAD+4,5.4,820,"lin"],[1,612,FS-HEAD+4,6.2,820,"inout"]], size="medium",
     fx={"glints":[crown("krishna", color=COOL, size=120, base=0.2, at=[0.5,2.0])],
         "spark":flow([[0,J("krishna","neck",-120,20)],[3,J("krishna","neck",-110,10)]],flutter=4,size=18,trail=0.2,gkeys=[[0,0.7]])})
shot("chaser", at("l06",11), "palace_night",
     [A(x=300, speech=False, pose="stand", adjust=dict(TENSE, eye=1.0), actions=[["walk",0.0,2.2,{"from":260,"to":640}],["pose",2.2,0.4,{"nod":12,"brow":2.0},"soft"]])],
     cam=[[0,420,FP,1.3,1425,"lin"],[1,600,FP,1.3,1425,"inout"]],
     fx={"spark":flow([[0,J("arjuna","crown",120,-20)],[1.6,J("arjuna","crown",160,-40),{"flutter":4}],[2.6,900,1000,{"ease":"in","arc":40,"flutter":5}]],gkeys=[[0,1.1],[1.8,1.0],[2.6,0.0]])},
     after=[["chamber_fg",-60]])
# ============ the sea does not move ============
shot("rivers every day", at("l07",0), "seaside_army",
     [A(x=330, speech=False, pose="stand", adjust=CALM, actions=[["pose",1.0,0.8,{"nod":-3,"smile":0.6},"soft"]])],
     cam=[[0,560,FS,1.02,1450,"lin"],[1,560,FS,1.1,1450,"inout"]],
     fx={"spark":flow([[0,980,760],[0.9,780,1270,{"ease":"in","arc":40,"flutter":3}],[1.0,980,760],[1.9,760,1270,{"ease":"in","arc":40,"flutter":3}],[2.7,760,1270]],trail=0.5,gkeys=[[0,0.9],[0.85,1.2],[0.92,0.0],[1.15,0.0],[1.25,1.0],[1.9,1.2],[2.7,0.8]]),
         "glints":[sea(770,1280,at=[0.9,1.9],base=0.35)]})
shot("does not move", at("l07",7), "seaside_army",
     [A(x=430, speech=False, pose="stand", adjust=dict(CALM, smile=0.3), actions=[["pose",0.4,0.8,{"smile":0.9,"nod":4},"soft"],["pose",1.8,0.14,{"eye":0.0}],["pose",1.96,0.16,{"eye":1.0}]])],
     cam=[[0,460,FS-HEAD+30,3.6,900,"lin"],[1,452,FS-HEAD+30,3.9,900,"inout"]], size="medium",
     fx={"glints":[sea(700,1200,base=0.4,size=150)],
         "spark":flow([[0,J("arjuna","heart")],[3,J("arjuna","heart")]],flutter=0.6,size=20,trail=0.1,gkeys=[[0,0.9]])})
# ============ let things come; don't rest your peace on them ============
shot("let come", at("l08",0), "dwaraka",
     [A(x=500, speech=False, adjust=dict(CALM, nod=6), **PALMS, actions=[["pose",0.9,0.6,{"smile":1.0,"nod":2},"soft"]])],
     cam=[[0,520,FD-140,2.4,1060,"lin"],[1,500,FD-140,2.6,1060,"inout"]], size="medium",
     fx={"spark":drops(J(), [0.1], fall=0.55, stay=True)})
shot("dont rest", at("l08",5), "dwaraka",
     [A(x=500, speech=False, adjust=dict(CALM, nod=-2), **PALMS, actions=[["pose",0.4,0.7,{"smile":1.0,"nod":-4},"soft"],["pose",1.4,0.14,{"eye":0.0}],["pose",1.56,0.16,{"eye":1.0}]])],
     cam=[[0,508,FD-HEAD+4,5.6,820,"lin"],[1,508,FD-HEAD+4,5.0,820,"out"]], size="medium",
     fx={"spark":flow([[0,J("arjuna","neck",0,120)],[2.5,J("arjuna","neck",0,120)]],flutter=0.6,size=22,trail=0.1,gkeys=[[0,1.0]]),
         "glints":[crown("arjuna", color=COOL, size=90, base=0.1, at=[1.0])]})
# ============ stop chasing -> stillness ============
shot("stop chasing", at("l09",0), "palace_night",
     [A(x=380, speech=False, pose="stand", adjust=TENSE, actions=[["walk",0.0,0.6,{"from":320,"to":440}],["pose",0.7,0.6,dict(CALM, eye=1.0, nod=-2, brow=0.0, lean=0),"soft"]])],
     cam=[[0,420,FP,1.7,1425,"lin"],[1,440,FP,1.8,1425,"inout"]],
     fx={"spark":flow([[0,760,1000],[0.6,760,1000],[1.6,J("arjuna","heart"),{"ease":"inout","arc":50,"flutter":2}]],trail=0.4,gkeys=[[0,0.8],[1.6,1.2]])},
     after=[["chamber_fg",-60]])
shot("stillness", at("l09",2), "seaside_army",
     [A(x=520, speech=False, pose="stand", adjust=CALM, actions=[["pose",0.5,0.9,{"eye":0.0,"smile":0.9,"nod":4},"soft"]])],
     cam=[[0,520,FS,1.35,1425,"lin"],[1,520,FS,1.12,1425,"out"]],
     fx={"spark":flow([[0,J("arjuna","heart")],[2.4,J("arjuna","heart")]],flutter=0.5,size=22,trail=0.1,gkeys=[[0,1.0],[1.4,1.3]]),
         "glints":[sea(800,1270,base=0.4)]}, after=[["bloom",0.6,1.6,520,1150,500,0.16]])
# ============ verse card + loop ============
shot("card a", at("l10",0), "cosmic",
     [K(x=540, speech=False, pose="stand", actions=[["namaste",0.4,1.0,{},"soft"]])],
     cam=[[0,540,FC,1.5,FC+170,"lin"],[1,540,FC,1.62,FC+170,"inout"]], verse_card="l10",
     fx={"spark":flow([[0,300,800],[1.8,780,900,{"ease":"inout","arc":40,"flutter":3}],[3.6,540,1180,{"ease":"inout","arc":30,"flutter":2}]],trail=0.7)},
     after=[["bloom",0.0,3.2,540,1100,520,0.2]])
shot("card b", at("l10",5), "palace_night",
     [A(x=400, speech=False, adjust={"smile":0.6,"nod":6}, **PALMS)],
     cam=[[0,440,FP-150,2.9,1080,"lin"],[1,440,FP-150,3.2,1080,"inout"]], verse_card="l10",
     fx={"spark":drops(J(), [0.9], fall=0.6, hold=0.4, size=32, trail=0.3)}, after=[["chamber_fg",-60]], size="medium")
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
S.append({"name":"loop","at": round((tl["duration"]-1.4)*60)/60, "loop": True})
FX["loop"] = {"cam":[[0,440,FP-150,3.1,1080,"lin"],[0.9,440,FP-150,3.3,1080,"inout"],[1,440,FP-150,3.3,1080,"lin"]],
              "spark":drops(J(), [0.5], fall=0.6, hold=0.3, size=32, trail=0.3)}
(EP/"shots.json").write_text(json.dumps({"shots":S}, ensure_ascii=False, indent=1), encoding="utf-8")
(EP/"fx.json").write_text(json.dumps(FX, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(S), "shots")
