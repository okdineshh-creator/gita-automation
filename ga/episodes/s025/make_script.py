# Generates script.json for s025; caps given as (english_chunk, hindi_word_index)
import json, re, sys, os
ILL = "modern illustration, not a Mahabharata event (the viewer's ageing parents; the old man is unnamed, not Arjuna's father)"
def toks(t):
    out=[]
    for w in t.replace("…","… ").split():
        if re.fullmatch(r"[\W_]+", w): continue
        out.append(w)
    return out
L = [
 dict(id="l01", who="N", text="इस बार घर गए तो पापा के हाथ काँपते दिखे? कृष्ण ने बचपन, जवानी और बुढ़ापे को एक ही सफ़र के पड़ाव बताया था।",
  en="Went home this time and saw your father's hands shake? Krishna described childhood, youth and old age as stops on one journey.",
  source=ILL+"; framing drawn from Gita 2.13",
  tts="[softly] इस बार घर गए तो पापा के हाथ काँपते दिखे? [calm] कृष्ण ने बचपन, जवानी और बुढ़ापे को एक ही सफ़र के पड़ाव बताया था।",
  cap=[("Went home this time,",0),("saw Papa's hands trembling?",4),("Krishna called childhood,",10),("youth and old age",13),("stops on one journey.",17)]),
 dict(id="l02", who="N", text="जो कंधे तुम्हें उठाकर घुमाते थे, आज ख़ुद सहारा ढूँढते हैं।",
  en="The shoulders that once carried you around now look for support themselves.",
  source=ILL,
  tts="[sighs] जो कंधे तुम्हें उठाकर घुमाते थे, आज ख़ुद सहारा ढूँढते हैं।",
  cap=[("The shoulders that",0),("once carried you around",2),("now look",6),("for support themselves.",7)]),
 dict(id="l03", who="N", text="कृष्ण ने अर्जुन से कहा था…",
  en="Krishna told Arjuna…", source="narrator link to Gita 2.13",
  tts="[calm] कृष्ण ने अर्जुन से कहा था…",
  cap=[("Krishna told Arjuna…",0)]),
 dict(id="l04", who="krishna", text="जैसे शरीर में रहने वाले को इसी शरीर में बचपन, जवानी और बुढ़ापा मिलता है, वैसे ही उसे दूसरा शरीर मिलता है।",
  en="Just as the one who dwells in the body meets childhood, youth and old age in this body, so he receives another body.",
  source="Gita 2.13 (paraphrase)",
  tts="[calm] जैसे शरीर में रहने वाले को इसी शरीर में बचपन, जवानी और बुढ़ापा मिलता है, [warmly] वैसे ही उसे दूसरा शरीर मिलता है।",
  cap=[("Just as the one",0),("who lives in the body",3),("in this same body",6),("meets childhood,",9),("youth and old age,",10),("in the same way",15),("he receives",17),("another body.",18)]),
 dict(id="l05", who="krishna", text="धीर इंसान इससे विचलित नहीं होता।",
  en="The steady one is not shaken by this.", source="Gita 2.13 (paraphrase)",
  tts="[reassuring] धीर इंसान इससे विचलित नहीं होता।",
  cap=[("The steady one",0),("is not shaken by this.",2)]),
 dict(id="l06", who="N", text="कृष्ण ये नहीं कहते कि दुखी मत हो। वो कहते हैं: अंदर वाला वही है।",
  en="Krishna doesn't say: don't be sad. He says: the one inside is the same.",
  source="narrator's honest reading of 2.13: the steadfast one is not shaken; sadness is not forbidden; the dweller (dehi) is the same through every age",
  tts="[gently] कृष्ण ये नहीं कहते कि दुखी मत हो। [warmly] वो कहते हैं: अंदर वाला वही है।",
  cap=[("Krishna doesn't say",0),("\"don't be sad.\"",5),("He says:",8),("the one inside",11),("is the same.",13)]),
 dict(id="l07", who="N", text="काँपते हाथों के पीछे वही इंसान है, जिसने तुम्हें चलना सिखाया। आज रात फ़ोन करो।",
  en="Behind those shaking hands is the same person who taught you to walk. Call them tonight.",
  source=ILL,
  tts="[warmly] काँपते हाथों के पीछे वही इंसान है, जिसने तुम्हें चलना सिखाया। [softly] आज रात फ़ोन करो।",
  cap=[("Behind those shaking hands",0),("is the same person",4),("who taught you",7),("to walk.",9),("Call them tonight.",11)]),
 dict(id="l08", who="N", text="गीता, अध्याय दो, श्लोक तेरह। और अगली बार घर जाओ, तो वो हाथ थाम लेना।",
  en="Gita, chapter two, verse thirteen. And next time you go home, hold that hand.",
  tts="[calm] गीता, अध्याय दो, श्लोक तेरह। [warmly] और अगली बार घर जाओ, तो वो हाथ थाम लेना।",
  cap=[("​",0),("And next time",5),("you go home,",8),("hold that hand.",11)],
  verse_card=dict(ref_en="Bhagavad Gita 2.13", sa="SA_PLACEHOLDER",
   en="As the dweller in the body experienceth in the body childhood, youth, old age, so passeth he on to another body; the steadfast one grieveth not thereat.")),
]
for l in L:
    t=toks(l["text"]); idx=[c[1] for c in l["cap"]]
    print(l["id"], len(t), list(enumerate(t)) if "-v" in sys.argv else "", idx)
    assert idx==sorted(idx) and len(set(idx))==len(idx) and idx[-1]<len(t), l["id"]
    l["cap"]=[list(c) for c in l["cap"]]
SA=open("sa.txt").read().strip() if os.path.exists("sa.txt") else "SA_PLACEHOLDER"
L[-1]["verse_card"]["sa"]=SA
d=dict(id="s025",fps=60,word_aligned_captions=True,title="Noticed your parents got older this visit?",
 caption_keywords=["hands","Papa","childhood","youth","old age","journey","body","steady","same","walk","tonight","hold"],
 lines=L, sound=dict(cues=[]))
json.dump(d,open("script.json","w"),ensure_ascii=False,indent=1)
