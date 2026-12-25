"""MORE PUPPETS for the next episodes: Ram, Lakshman, Sita, Hanuman, Ravana, Shiva, Arjuna, Karna, Bhishma, Draupadi, a rishi,
little Krishna and a modern woman, with their props. Same joints and poses as cast.py, so any shot can take any of them."""
import sys, cast as C
from cast import *
_old=C.sp_head; CUSTOM={}
@functools.lru_cache(None)
def sp_head(kind): return CUSTOM[kind]() if kind in CUSTOM else _old(kind)
C.sp_head=sp_head
def jata(c):
    """matted hair, crescent moon, snake, third eye"""
    c.save(); c.translate(8,-218); H='#4a3226'; h='#9a7048'
    leather(c,sp([(-104,30),(-116,-30),(-84,-96),(-60,-150),(0,-176),(56,-146),(80,-84),(100,-20),(92,28),(0,14)]),H,4.5,tex=0,deco=lambda c:[c.drawPath(sp([(-96+i*24,34),(-66+i*16,-80),(-34+i*8,-170)],False),P(h,.85,3.6)) for i in range(9)])
    leather(c,sp([(-36,-150),(-70,-196),(-44,-252),(4,-272,1),(48,-250),(68,-196),(36,-150)]),H,4.2,tex=0,deco=lambda c:[c.drawPath(sp([(-56+i*18,-156),(-34+i*12,-262)],False),P(h,.85,3.2)) for i in range(7)]); band(c,(-46,-152),(46,-152),18,'#7a2c1e',GOLD,'dots')
    q=sp([(-112,-14),(-62,-42),(-10,-26),(48,-50),(98,-22)],False); c.drawPath(q,P(INK,1,24)); c.drawPath(q,P('#4f7d4a',1,17)); [hole(c,x,y,2.8,False) for x,y,_ in along(q,14)]
    leather(c,sp([(92,-24),(80,-84),(110,-116),(144,-90),(130,-38),(112,-14)]),'#4f7d4a',3.8); [(c.drawCircle(x,-86,5.5,P(HOLE)),c.drawCircle(x,-86,2.4,P(INK))) for x in(103,121)]
    m=cut(circ(58,-150,52),circ(82,-168,46)); leather(c,m,'#f6f1da',3.8,tex=.4); band(c,(-106,16),(96,16),24,'#7a4a2c','#c98f2c','dots'); c.restore()
    with at(c,84,-190,0): c.drawPath(sp([(0,-20,1),(9,0),(0,20,1),(-9,0)]),P('#fff3cf')); c.drawPath(sp([(0,-20,1),(9,0),(0,20,1),(-9,0)]),P(INK,1,3)); c.drawCircle(0,0,6,P(RED))
def whiteknot(c): leather(c,sp([(-60,-236),(-24,-300),(26,-312),(58,-270),(40,-236)]),'#e8e0d0',3.6,tex=0,deco=lambda c:[c.drawPath(sp([(-40+i*16,-240),(-14+i*9,-304)],False),P(INK,.35,2.6)) for i in range(6)]); band(c,(-44,-244),(48,-250),13,'#7a4a2c',GOLD,'dots')
def ladycrown(c):
    leather(c,circ(-104,-186,44),'#160b09',3.6,tex=0); [rosette(c,-104+math.cos(a)*40,-186+math.sin(a)*40,11,(HOLE,VERM),7) for a in(.6,1.6,2.6,3.6,4.6)]; c.save(); c.translate(6,-214); leather(c,sp([(-66,14),(-70,-20),(-34,-44),(-8,-84),(4,-104,1),(20,-82),(48,-44),(88,-24),(96,10),(10,4)]),GOLD,4,dot=(7,12,2.4)); [rosette(c,x,y,r,(HOLE,RED,GOLD),9) for x,y,r in((6,-46,20),(-34,-18,12),(48,-20,12))]; c.restore()
def pony(c): leather(c,sp([(-80,-206),(-138,-196),(-176,-110),(-160,16,1),(-122,-56),(-98,-130)]),'#160b09',4,tex=0,deco=lambda c:[c.drawPath(sp([(-100-i*9,-190),(-140-i*5,-110),(-146-i*3,0)],False),P('#5b3a28',.8,2.4)) for i in range(5)]); rosette(c,-92,-190,16,('#e2557b','#fff0d6'),8)
def hanu():
    def f(c):
        leather(c,sp([(-40,40),(-104,-10),(-128,-130),(-90,-236),(20,-268),(104,-226),(90,-60),(20,40)]),'#8a4218',4,tex=0,deco=lambda c:[c.drawPath(sp([(-20-i*14,-200+i*24),(-80-i*6,-180+i*30),(-110,-150+i*32)],False),P('#e09a50',.7,3)) for i in range(6)])
        leather(c,head_path(.62,.92,1.06),'#d2691e',5,dot=None,shade=.4); leather(c,sp([(30,-112),(66,-140),(112,-136),(142,-112),(144,-82),(122,-52),(80,-38),(44,-50),(26,-80)]),'#f2bd80',4.5,dot=None,tex=.6)
        c.drawCircle(136,-108,5,P(INK)); c.drawPath(sp([(118,-134),(128,-118),(140,-110)],False),P(INK,.7,3)); e=sp([(-46,-150),(-20,-168),(4,-140),(-6,-104),(-26,-90),(-46,-112)]); leather(c,e,'#f2bd80',4,tex=0); earring(c,-20,-76,26); c.drawPath(sp([(64,-226),(68,-194),(80,-186),(88,-198),(86,-224)],False),P('#fff3cf',1,5)); c.drawLine(77,-222,78,-198,P(RED,1,5)); crown_tall(c,'#b3341f','#2f7a4d',GOLD,.82)
    return make(-200,-640,240,120,K_HEAD,f)
def tenheads():
    def side(c,x,y,s,fl):
        with at(c,x,y,0,s*fl,s): hair(c,'#0d0a06',.6,False); leather(c,head_path(1.06,1.06,1.05),'#38566a',5,dot=None,shade=.5); eye(c,48,-138,1.0,.95,(.5,.1)); brow(c,50,-178,1.,-16,1.35); mouth(c,88,-78,.95,.05,-1.,'#7d1f1d'); tache(c,86,-97,1.2,1.3); crown_tall(c,'#8c1f22','#5a2f6a',GOLD,.86)
    def f(c):
        for i in(4,3,2,1): side(c,-96*i-26,-10-7*i,.80-.045*i,-1)
        for i in(5,4,3,2,1): side(c,88*i+34,-10-7*i,.80-.045*i,1)
        s=_old('ravana'); put(c,s)
    return make(-640,-680,700,130,2.0,f)
CUSTOM.update(hanuman=hanu,ravana=tenheads)
HEADS.update(
 ram=dict(skin='#3f7d92',crown=lambda c:crown_tall(c,'#c43f2c','#2f7a4d',GOLD,.98),tilak='u',ear=(GOLD,VERM,GOLD),hl=1.35,blush='#8fc0cf',nose=.95,chin=.94,jaw=.95),
 lakshman=dict(skin='#dba468',crown=lambda c:crown_tall(c,'#2f5f9a','#b3341f',GOLD,.86),tilak='u',hl=1.25,blush='#cc6a42',nose=.96),
 sita=dict(cap=1,skin='#dca670',crown=ladycrown,tilak='dot',curl=False,nose=.9,chin=.9,jaw=.9,blush='#cc5a3a'), draupadi=dict(cap=1,skin='#8f5a38',crown=ladycrown,tilak='dot',curl=False,nose=.92,chin=.9,jaw=.9,blush='#b8452f',hl=1.7),
 hanuman=dict(skin='#d2691e'), ravana=dict(skin='#3f6076',crown=lambda c:crown_tall(c,'#8c1f22','#5a2f6a',GOLD,1.05),tilak='bar',ear=('#ffd25e','#8c1f22','#ffd25e'),hc='#0d0a06',nose=1.10,chin=1.06,jaw=1.08),
 shiva=dict(skin='#93a9c4',crown=jata,ear=('#e9dcc0','#2f3a5a','#e9dcc0'),hc='#4a3226',hl=1.6,nose=.96,chin=.95,jaw=.96,blush='#6f86a8'),
 arjuna=dict(skin='#a8703f',crown=lambda c:crown_tall(c,'#2f5f9a','#e6dcc0',GOLD,.96),tilak='u',hl=1.2,blush='#b8552f'), karna=dict(skin='#b9763f',crown=lambda c:crown_tall(c,'#d9822a','#8c2a24','#ffd25e',.92),tilak='dot',ear=('#ffd25e','#d9431f','#ffd25e'),hl=1.2),
 bhishma=dict(skin='#c49260',crown=lambda c:crown_tall(c,'#7a8aa8','#e8e4d8','#d9dbe2',.96),tilak='u',beard='#f4f0e6',hc='#ece8dc',hl=1.6), rishi=dict(skin='#c48f58',crown=whiteknot,tilak='u',beard='#f2ece0',hc='#e8e0d0',hl=1.4,ear=None),
 balkrishna=dict(skin='#2c5fa8',crown=crown_krishna,tilak='u',ear=(GOLD,VERM,GOLD),hl=.7,blush='#7fa8e6',nose=.84,chin=.86,jaw=.92), modernw=dict(cap=1,skin='#c48a58',crown=pony,hair=0,curl=False,hl=.12,nose=.88,chin=.9,jaw=.9,blush='#cc5a3a'))
class Vanara(Actor):
    def draw(s,c,x=0,y=0,rot=0,sc=1.,**kw):
        p={**s.BASE,**kw}; z=sc*s.scale; w=math.sin(p['t']*1.7)*26; v=clamp(p['wind'],-1,1)
        with at(c,x,y,rot,z*p['flip'],z): q=sp([(-40,20),(-170,70),(-290,-20),(-330+w+v*80,-210),(-250+w*1.4+v*120,-380),(-160+w*1.6+v*120,-340),(-190+w*1.6+v*120,-270)],False); c.drawPath(q,P(INK,1,46)); c.drawPath(q,P('#d2691e',1,37)); [c.drawCircle(a,b,4.5,P(HOLE)) for a,b,_ in along(q,34)]
        super().draw(c,x,y,rot,sc,**kw)
B2=('#7a4a2c','#c98f2c')
RAM=Actor('ram','#3f7d92','#f0b02c','#c43f2c','#c43f2c',build='hero',cuff=('#c43f2c','#2f7a4d'),neck=('#c43f2c','#2f7a4d'),torso='sash',tcloth='#e8842a',sash=('#e8842a','#ffe08a'))
LAKSHMAN=Actor('lakshman','#dba468','#2f5f9a','#f0c25a','#f0c25a',build='hero',cuff=('#2f5f9a','#b3341f'),neck=('#2f5f9a','#b3341f'),torso='sash',tcloth='#b3341f',sash=('#2f5f9a','#f0c25a'),scale=.98)
SITA=Actor('sita','#dca670','#d9431f','#f2b233','#ffe08a',build='woman',cuff=('#2f7a4d','#d9431f'),neck=('#2f7a4d','#d9431f'),torso='blouse',tcloth='#2f7a4d',skirt='saree',scale=.92); DRAUPADI=Actor('draupadi','#8f5a38','#7a2f87','#f2b233','#f0c054',build='woman',cuff=('#b3201f','#7a2f87'),neck=('#b3201f','#7a2f87'),torso='blouse',tcloth='#b3201f',skirt='saree',scale=.94)
HANUMAN=Vanara('hanuman','#d2691e','#c4281f','#f0c25a','#f0c25a',build='brute',cuff=('#c4281f','#2f7a4d'),neck=('#c4281f','#2f7a4d'),sash=('#e8842a','#ffe08a'),scale=1.0)
RAVANA=Actor('ravana','#3f6076','#5a1f4a','#e0a02e','#e8b44a',build='brute',cuff=('#8c1f22','#5a2f6a'),neck=('#8c1f22','#5a2f6a'),torso='armor',tcloth='#7a2a3a',shoe='#2b1a33',sash=('#5a1f4a','#e0a02e'),tash=(1.1,1.35,1.4),scale=1.08)
SHIVA=Actor('shiva','#93a9c4','#d98a2e','#3a2416','#3a2416',build='hero',cuff=B2,neck=('#7a4a2c','#4f7d4a'),scale=1.03); ARJUNA=Actor('arjuna','#a8703f','#f0e2c0','#2f5f9a','#c9a24a',build='hero',cuff=('#2f5f9a','#c98f2c'),neck=('#2f5f9a','#c98f2c'),torso='sash',tcloth='#2f5f9a',sash=('#2f5f9a','#f0e2c0'),tash=(.9,.8,.9))
KARNA=Actor('karna','#b9763f','#c9572c','#f0c25a','#f0c25a',build='hero',cuff=(GOLD,'#c9572c'),neck=(GOLD,'#c9572c'),torso='armor',tcloth='#d9a02e',sash=('#c9572c','#f0c25a'),tash=(.95,.85,1.)); BHISHMA=Actor('bhishma','#c49260','#ece8dc','#7a8aa8','#a8b0c4',build='hero',cuff=('#7a8aa8','#c9ccd6'),neck=('#7a8aa8','#c9ccd6'),torso='armor',tcloth='#aeb4c6',sash=('#ece8dc','#7a8aa8'),tash=(.95,.3,1.2,'#f4f0e6',-1.4),browc='#ded8c8')
RISHI=Actor('rishi','#c48f58','#d9742a','#f0b04a','#f0b04a',build='lean',cuff=B2,neck=B2,torso='sash',tcloth='#d9742a',tash=(.9,.3,1.1,'#f2ece0',-1.3),browc='#e0d8c8'); BALKRISHNA=Actor('balkrishna','#2c5fa8','#eeb02c','#c9341f','#c9341f',build='child',cuff=('#b3201f','#1c6f8d'),neck=('#b3201f','#1c6f8d'),scale=.58); MODERNW=Modern('modernw','#c48a58','#6a3f7a','#f0c25a','#8a5aa0',build='lean',tcloth='#b5476a',scale=.94)
# ---------------------------------------------------------------- props (hand at 0,0)
@functools.lru_cache(None)
def sp_trishul():
    def f(c): leather(c,rrect(-9,-430,9,430,4),'#c98f2c',4,dot=(4,26,2)); leather(c,sp([(-9,-420),(-74,-474),(-88,-566),(-76,-650,1),(-52,-566),(-34,-506),(-11,-486),(-15,-606),(0,-706,1),(15,-606),(11,-486),(34,-506),(52,-566),(76,-650,1),(88,-566),(74,-474),(9,-420)]),'#ece6d4',4.5,tex=.5); leather(c,sp([(-36,-392,1),(36,-392,1),(7,-352),(36,-312,1),(-36,-312,1),(-7,-352)]),'#b3341f',3.8)
    return make(-110,-720,110,450,1.6,f)
@functools.lru_cache(None)
def sp_bow(col='#8a3a1c'):
    def f(c):
        q=sp([(-40,-330,1),(-58,-292),(6,-206),(26,-90),(0,0),(26,90),(6,206),(-58,292),(-40,330,1)],False); c.drawLine(-40,-330,-40,330,P(INK,1,7)); c.drawLine(-40,-330,-40,330,P('#fff3cf',1,3.4)); c.drawPath(q,P(INK,1,29)); c.drawPath(q,P(col,1,21)); [hole(c,x,y,3,False) for x,y,_ in along(q,20)]; band(c,(4,-34),(4,34),26,GOLD,RED,'dots'); [rosette(c,x,y,14,(GOLD,RED),8) for x,y in((24,-104),(24,104))]
    return make(-90,-350,70,350,1.8,f)
@functools.lru_cache(None)
def sp_arrow():
    def f(c): c.drawLine(-190,0,170,0,P(INK,1,12)); c.drawLine(-190,0,170,0,P('#e0b060',1,6)); leather(c,sp([(160,-20,1),(222,0,1),(160,20,1),(172,0)]),'#ece6d4',3.6,tex=0); [leather(c,sp([(-196,0,1),(-226,s*24,1),(-164,s*24,1),(-136,0,1)]),VERM,3.2,tex=0) for s in(-1,1)]
    return make(-240,-36,236,36,1.8,f)
@functools.lru_cache(None)
def sp_gada():
    def f(c): leather(c,rrect(-11,-40,11,330,5),'#c98f2c',4,dot=(5,22,2.4)); leather(c,circ(0,-120,96),GOLD,5,dot=(11,19,3.2),deco=lambda c:[c.drawPath(sp([(-90+i*36,-212),(-122+i*49,-120),(-90+i*36,-28)],False),P(INK,.6,4)) for i in range(6)]); rosette(c,0,-120,34,(RED,GOLD,HOLE),12); leather(c,sp([(-16,-208),(16,-208),(0,-262,1)]),RED,3.6); band(c,(-30,-22),(30,-22),18,RED,GOLD,'dots')
    return make(-110,-275,110,345,1.8,f)
def hold(p,k,spr,sc=1.,tilt=0.,dy=14):
    """put a prop in hand 1 or 2 and keep it upright whatever the arm does"""
    p[f'prop{k}']=lambda c,p=dict(p): (lambda: [put(c,spr) for _ in [0]])() if False else _hold(c,spr,p[f'ua{k}']+p[f'fa{k}']+p[f'ha{k}']-p['lean']+tilt,sc,dy); p[f'hand{k}']='fist'; return p
def _hold(c,spr,r,sc,dy):
    with at(c,0,dy,r,sc): put(c,spr)
NEW=dict(RAM=RAM,LAKSHMAN=LAKSHMAN,SITA=SITA,HANUMAN=HANUMAN,RAVANA=RAVANA,SHIVA=SHIVA,ARJUNA=ARJUNA,KARNA=KARNA,BHISHMA=BHISHMA,DRAUPADI=DRAUPADI,RISHI=RISHI,BALKRISHNA=BALKRISHNA,MODERNW=MODERNW)
if __name__=='__main__':   # python cast2.py PUPPETS.jpg : every puppet with its name
    import cv2; ALL=[(k,v) for k,v in {**{k:v for k,v in vars(C).items() if isinstance(v,Actor)},**NEW}.items()]; cw,ch,co=400,860,10; W,H=cw*co,ch*-(-len(ALL)//co); su=S.Surface.MakeRasterN32Premul(W,H); c=su.getCanvas(); c.clear(rgb('#e9b765')); pr=dict(SHIVA=('trishul',.86,90,40),RAM=('bow',1.,60,60),ARJUNA=('bow',1.,60,60),LAKSHMAN=('bow',1.,60,60),HANUMAN=('gada',1.,30,110),KARNA=('bow',1.,60,60))
    for i,(n,a) in enumerate(ALL):
        p=dict(Actor.BASE); p.update(mood=.6,t=1.)
        if n in pr: k,s,u,f=pr[n]; p.update(ua1=u*.6,fa1=f*.7); hold(p,1,globals()['sp_'+k](),s)
        x,y=cw*(i%co)+cw*.47,ch*(i//co)+500; a.draw(c,x,y,0,.36 if n=='RAVANA' else .50,**p); text(c,n,cw*(i%co)+cw/2,ch*(i//co)+ch-26,'Baloo2-XB.ttf',46,'#3a1208')
    im=np.array(su.makeImageSnapshot().toarray(colorType=S.ColorType.kBGRA_8888_ColorType))[...,:3]; cv2.imwrite(sys.argv[1],cv2.resize(im,(2000,2000*H//W),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,90]); print(len(ALL),'puppets')
