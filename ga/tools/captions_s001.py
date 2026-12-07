#!/usr/bin/env python3
"""Hand-set English captions for s001: each chunk starts on the Hindi word that carries its meaning."""
import json
from pathlib import Path
EP = Path(__file__).resolve().parents[1] / "episodes/s001"
C = {
 "l01": [["2 a.m.",0],["Your mind",4],["won't switch off?",5],["Krishna gave",8],["the cure",10],["in two words.",12]],
 "l02": [["Arjuna made",0],["this exact complaint",2],["to Krishna.",4]],
 "l03": [["Krishna…",0],["this mind",1],["is restless,",3],["stubborn.",6],["Stopping it",8],["is like stopping",10],["the wind.",11]],
 "l04": [["Yes, Arjuna.",0],["The mind is restless.",2],["Stopping it",5],["really is hard.",7]],
 "l05": [["But it can be",0],["brought under control…",2],["by practice,",6],["and by letting go.",8]],
 "l06": [["So when the mind",0],["runs off,",2],["bring it back.",4],["It runs again,",8],["bring it back again.",10]],
 "l07": [["And whatever",0],["your mind",4],["is clinging to,",5],["learn to let it go.",8]],
 "l08": [["And the one",0],["who tries,",2],["and still slips,",4],["Krishna…",7],["what happens to him?",8]],
 "l09": [["​",0],["Krishna's answer…",5],["in the next video.",8]],
}
(EP/"captions.json").write_text(json.dumps(C, ensure_ascii=False, indent=1), encoding="utf-8")
tl = json.loads((EP/"timeline.json").read_text(encoding="utf-8"))
tl["lines"][0]["start"] = 0.08; tl["lines"][0]["words"][0]["start"] = 0.08      # narration starts at once: no dead air
(EP/"timeline.json").write_text(json.dumps(tl, ensure_ascii=False, indent=1), encoding="utf-8")
print("captions", sum(len(v) for v in C.values()))
