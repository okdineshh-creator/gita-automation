# Generates script.json for s019; caps given as (english_chunk, first_hindi_word_of_chunk_or_index)
import json, re, sys
ILL = "modern illustration, not a Mahabharata event (the viewer's old mistake replaying at night)"
def toks(t):
    out=[]
    for w in t.replace("…","… ").split():
        if re.fullmatch(r"[\W_]+", w): continue
        out.append(w)
    return out
L = [
 dict(id="l01", who="N", text="एक पुरानी ग़लती, और हर रात वही रील दिमाग़ में चलती है? कृष्ण ने कहा था: सबसे बड़ा पापी भी पार उतर सकता है।",
  en="One old mistake, and the same reel plays in your head every night? Krishna said: even the worst sinner can cross over.",
  source=ILL+"; promise drawn from Gita 4.36",
  tts="[worried] एक पुरानी ग़लती, और हर रात वही रील दिमाग़ में चलती है? [calm] कृष्ण ने कहा था: सबसे बड़ा पापी भी पार उतर सकता है।",
  cap=[("One old mistake,",0),("and every night",3),("the same reel plays",6),("in your head?",8),("Krishna said:",12),("even the worst sinner",16),("can cross over.",20)]),
 dict(id="l02", who="N", text="आँखें बंद करते ही वही दिन… और लगता है, मैं कभी अच्छा नहीं बन सकता।",
  en="The moment you close your eyes, that day is back… and it feels like: I can never be good.",
  source=ILL,
  tts="[sighs] आँखें बंद करते ही वही दिन… और लगता है, मैं कभी अच्छा नहीं बन सकता।",
  cap=[("Close your eyes,",0),("and that day is back…",4),("and it feels like:",6),("I can never be good.",9)]),
 dict(id="l03", who="N", text="सुनो, कृष्ण ने अर्जुन से क्या कहा।",
  en="Listen to what Krishna told Arjuna.", source="narrator link to Gita 4.36",
  tts="[softly] सुनो, कृष्ण ने अर्जुन से क्या कहा।",
  cap=[("Listen to what Krishna",0),("told Arjuna.",3)]),
 dict(id="l04", who="krishna", text="अगर तुम सारे पापियों में सबसे बड़े पापी भी हो… तब भी ज्ञान की नाव से, सारे पाप के पार उतर जाओगे।",
  en="Even if you are the most sinful of all sinners… you will still cross over all sin on the raft of wisdom.",
  source="Gita 4.36 (paraphrase)",
  tts="[calm] अगर तुम सारे पापियों में सबसे बड़े पापी भी हो… [warmly] तब भी ज्ञान की नाव से, सारे पाप के पार उतर जाओगे।",
  cap=[("Even if you",0),("among all sinners",2),("are the most sinful…",5),("even then,",10),("on the raft of wisdom,",12),("over all sin",16),("you will cross.",20)]),
 dict(id="l05", who="krishna", text="जैसे जलती आग लकड़ी को राख कर देती है, वैसे ही ज्ञान की आग सारे कर्मों को राख कर देती है।",
  en="As a burning fire turns wood to ash, so the fire of wisdom turns all actions to ash.",
  source="Gita 4.37 (paraphrase)",
  tts="[warmly] जैसे जलती आग लकड़ी को राख कर देती है, [reassuring] वैसे ही ज्ञान की आग सारे कर्मों को राख कर देती है।",
  cap=[("As a burning fire",0),("turns wood to ash,",3),("so the fire of wisdom",9),("turns all actions",14),("to ash.",17)]),
 dict(id="l06", who="N", text="ध्यान दो: पार ले जाती है समझ, भूल जाना नहीं।",
  en="Notice: what carries you across is understanding, not forgetting.",
  source="narrator's honest reading of 4.36: jnana (wisdom) is the raft, not forgetting",
  tts="[curious] ध्यान दो: पार ले जाती है समझ, भूल जाना नहीं।",
  cap=[("Notice this:",0),("what carries you across",2),("is understanding,",5),("not forgetting.",7)]),
 dict(id="l07", who="N", text="जिसे दुख दिया, उससे माफ़ी माँगो। जो सुधर सके, सुधारो। फिर रील बंद करो।",
  en="Ask forgiveness of the one you hurt. Fix what can be fixed. Then switch the reel off.",
  source=ILL+"; a wrong still needs repair (narrator)",
  tts="[reassuring] जिसे दुख दिया, उससे माफ़ी माँगो। जो सुधर सके, सुधारो। [determined] फिर रील बंद करो।",
  cap=[("The one you hurt,",0),("ask their forgiveness.",3),("Fix what can be fixed.",6),("Then switch the reel off.",10)]),
 dict(id="l08", who="N", text="वो ग़लती तुम्हारा एक दिन थी… पूरी कहानी नहीं।",
  en="That mistake was one day of yours… not your whole story.", source=ILL,
  tts="[warmly] वो ग़लती तुम्हारा एक दिन थी… पूरी कहानी नहीं।",
  cap=[("That mistake",0),("was one day of yours…",2),("not your whole story.",6)]),
 dict(id="l09", who="N", text="गीता, अध्याय चार, श्लोक छत्तीस। आज रात रील चले, तो नाव याद रखना।",
  en="Gita, chapter four, verse thirty-six. If the reel plays tonight, remember the raft.",
  tts="[calm] गीता, अध्याय चार, श्लोक छत्तीस। [warmly] आज रात रील चले, तो नाव याद रखना।",
  cap=[("​",0),("If the reel plays tonight,",5),("remember the raft.",10)],
  verse_card=dict(ref_en="Bhagavad Gita 4.36", sa="SA_PLACEHOLDER",
   en="Even if thou art the most sinful of all sinners, yet shalt thou cross over all sin by the raft of wisdom.")),
]
for l in L:
    t=toks(l["text"]); idx=[c[1] for c in l["cap"]]
    print(l["id"], len(t), list(enumerate(t)) if "-v" in sys.argv else "", idx)
    assert idx==sorted(idx) and len(set(idx))==len(idx) and idx[-1]<len(t), l["id"]
    l["cap"]=[list(c) for c in l["cap"]]
SA=open("sa.txt").read().strip() if __import__("os").path.exists("sa.txt") else "SA_PLACEHOLDER"
L[-1]["verse_card"]["sa"]=SA
d=dict(id="s019",fps=60,word_aligned_captions=True,title="Can't forgive yourself for one old mistake?",
 caption_keywords=["mistake","reel","sinner","cross","raft","wisdom","ash","forgetting","forgiveness","story"],
 lines=L, sound=dict(cues=[]))
json.dump(d,open("script.json","w"),ensure_ascii=False,indent=1)
