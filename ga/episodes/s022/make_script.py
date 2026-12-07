# Generates script.json for s022; caps given as (english_chunk, hindi_token_index)
import json, re, sys
from pathlib import Path
ILL = "modern illustration, not a Mahabharata event (the viewer checking likes; the onlookers are unnamed)"
def toks(t):
    return [w for w in t.replace("…","… ").split() if not re.fullmatch(r"[\W_]+", w)]
L = [
 dict(id="l01", who="N", text="फ़ोटो डाली, और दस मिनट में बीस बार लाइक्स चेक किए? अर्जुन ने पूछा था: टिके हुए मन वाला इंसान कैसा होता है।",
  en="Posted a photo and checked the likes twenty times in ten minutes? Arjuna once asked what a person with a steady mind is like.",
  source=ILL+"; Arjuna's question from Gita 2.54",
  tts="[curious] फ़ोटो डाली, और दस मिनट में बीस बार लाइक्स चेक किए? [warmly] अर्जुन ने पूछा था: टिके हुए मन वाला इंसान कैसा होता है।",
  cap=[("Posted a photo,",0),("and in ten minutes",2),("twenty times",6),("checked the likes?",8),("Arjuna once asked:",11),("a person with a steady mind,",15),("what is he like?",20)]),
 dict(id="l02", who="N", text="कोई देखे तो अंदर कुछ चमक उठता है। नज़र हटी, और बुझ गया।",
  en="When someone looks, something inside lights up. They look away, and it goes out.",
  source=ILL,
  tts="[softly] कोई देखे तो अंदर कुछ चमक उठता है। [sighs] नज़र हटी, और बुझ गया।",
  cap=[("When someone looks,",0),("something inside lights up.",3),("They look away,",8),("and it goes out.",10)]),
 dict(id="l03", who="arjuna", text="केशव, जिसकी बुद्धि स्थिर है, जो समाधि में टिका है, उसकी पहचान क्या है? वो कैसे बोलता है, कैसे बैठता है, कैसे चलता है?",
  en="Keshava, one whose mind is steady, who is settled in contemplation: what is his mark? How does he speak, how does he sit, how does he walk?",
  source="Gita 2.54 (paraphrase)",
  tts="[curious] केशव, जिसकी बुद्धि स्थिर है, जो समाधि में टिका है, उसकी पहचान क्या है? [thoughtful] वो कैसे बोलता है, कैसे बैठता है, कैसे चलता है?",
  cap=[("Keshava, the one",0),("whose mind is steady,",1),("settled in contemplation:",5),("what is his mark?",10),("How does he speak,",14),("how does he sit,",18),("how does he walk?",21)]),
 dict(id="l04", who="N", text="अर्जुन ने ये नहीं पूछा कि लोग उसे कैसे देखते हैं। पूछा, वो ख़ुद कैसा है।",
  en="Arjuna did not ask how people see him. He asked what that person himself is like.",
  source="narrator's reading of Arjuna's question (Gita 2.54)",
  tts="[calm] अर्जुन ने ये नहीं पूछा कि लोग उसे कैसे देखते हैं। पूछा, वो ख़ुद कैसा है।",
  cap=[("Arjuna did not ask",0),("how people see him.",6),("He asked what",11),("he himself is like.",13)]),
 dict(id="l05", who="krishna", text="पार्थ, जब इंसान मन की सारी कामनाएँ छोड़ देता है, और अपने आप में, अपने आप से ही संतुष्ट रहता है… तब उसे स्थिर बुद्धि वाला कहते हैं।",
  en="Partha, when a person gives up all the desires of the mind, and is content in the Self, by the Self alone… then he is called steady in mind.",
  source="Gita 2.55 (paraphrase)",
  tts="[calm] पार्थ, जब इंसान मन की सारी कामनाएँ छोड़ देता है, [warmly] और अपने आप में, अपने आप से ही संतुष्ट रहता है… तब उसे स्थिर बुद्धि वाला कहते हैं।",
  cap=[("Partha, when a person",0),("gives up all",3),("the mind's desires,",5),("and in the Self,",10),("by the Self alone,",14),("is content…",18),("then he is called",21),("steady in mind.",23)]),
 dict(id="l06", who="N", text="मतलब ये लौ तालियों से नहीं जलती। ये अंदर जलती है, कोई देखे या न देखे।",
  en="So this flame is not lit by applause. It burns inside, whether anyone looks or not.",
  source="narrator's plain reading of 'content in the Self by the Self' (Gita 2.55)",
  tts="[reassuring] मतलब ये लौ तालियों से नहीं जलती। ये अंदर जलती है, कोई देखे या न देखे।",
  cap=[("So this flame",0),("isn't lit by applause.",3),("It burns inside,",7),("whether anyone looks",11),("or not.",13)]),
 dict(id="l08", who="N", text="गीता, अध्याय दो, श्लोक पचपन। तो… आज कितनी बार चेक किया?",
  en="Gita, chapter two, verse fifty-five. So… how many times did you check today?",
  source="verse card",
  tts="[calm] गीता, अध्याय दो, श्लोक पचपन। [playful] तो… आज कितनी बार चेक किया?",
  cap=[("​",0),("So… how many times",5),("did you check today?",8)],
  verse_card={"ref_en":"Bhagavad Gita 2.55",
   "sa":"प्रजहाति यदा कामान्सर्वान्पार्थ मनोगतान् ।\nआत्मन्येवात्मना तुष्टः स्थितप्रज्ञस्तदोच्यते ॥",
   "en":"When a man abandoneth, O Partha, all the desires of the heart, and is satisfied in the Self by the Self, then is he called stable in mind."}),
]
for l in L:
    t = toks(l["text"])
    idx = [c[1] for c in l["cap"]]
    for i,(a,b) in enumerate(zip(idx, idx[1:])):
        if b <= a: print("NONINC", l["id"], idx)
    if idx[-1] >= len(t): print("RANGE", l["id"])
    if "-v" in sys.argv: print(l["id"], list(enumerate(t)))
    l["cap"] = [list(c) for c in l["cap"]]
D = {"id":"s022","fps":60,"word_aligned_captions":True,"title":"Posted it. Checked the likes 20 times?",
     "caption_keywords":["likes","steady","look","flame","content","Self","desires","applause","twenty","phone"],
     "lines":L,"sound":{"cues":[]}}
Path(__file__).with_name("script.json").write_text(json.dumps(D, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok")
