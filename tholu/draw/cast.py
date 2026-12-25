"""CAST: jointed leather puppets. Local space: origin at the hips, y down, facing right, about 1150 units tall with crown."""
from tholu import *
K_BODY,K_HEAD=2.0,3.0
# ================================================================== faces
def head_path(nose=1.,chin=1.,jaw=1.):
    return sp([(-32,14,1),(34,14,1),(38,-16),(62*jaw,-18),(94*chin,-26),(107*chin,-42),(103*chin,-57),(95,-65),(106,-73),(95,-81,1),(108,-90),(98,-103),(106,-108),(133*nose,-115),(131*nose,-127),(108,-154),(98,-166),(104,-196),(90,-236),(24,-252),(-52,-232),(-86,-176),(-80,-112),(-52,-52)])
def eye(c,x,y,s,op=1.,look=(0.,0.),col='#2a1207',lid=None,tilt=0.,glow=None):
    """the big ringed puppet eye; op 0..1.1, look -1..1"""
    c.save(); c.translate(x,y); c.rotate(tilt); c.scale(s,s); W,H=40,25; o=clamp(op,0,1.15)
    top=-H*o*1.05+H*.10*(1-o); bot=H*.62*min(1,o*1.1+.12)
    a=S.Path(); a.moveTo(-W*1.05,2); a.cubicTo(-W*.5,top*1.35,W*.42,top*1.35,W*.98,5); a.cubicTo(W*.4,bot*1.3,-W*.45,bot*1.3,-W*1.05,2); a.close()
    if o>.06:
        c.drawPath(a,P('#fff6dc' if not glow else glow)); c.save(); c.clipPath(a,S.ClipOp.kIntersect,True); ix,iy=look[0]*13+3,look[1]*8-1
        if glow: c.drawCircle(ix,iy,19,P(glow)); c.drawCircle(ix,iy,11,P('#ffffff'))
        else: c.drawCircle(ix,iy,18.5,P(mix(col,'#c4672b',.45))); c.drawCircle(ix,iy,18.5,P(INK,1,3)); c.drawCircle(ix,iy,10.5,P('#0d0503')); c.drawCircle(ix-5.5,iy-6,4.2,P('#ffffff')); c.drawCircle(ix+5,iy+5,2.2,P('#ffffff',.7))
        c.drawPath(a,P(INK,.35,10,blur=4)); c.restore()
    t=S.Path(); t.moveTo(-W*1.55,7); t.quadTo(-W*1.15,3,-W*1.02,1); t.cubicTo(-W*.5,top*1.35,W*.42,top*1.35,W*1.02,6); c.drawPath(t,P(INK,1,7.5))
    b=S.Path(); b.moveTo(-W*1.02,2); b.cubicTo(-W*.45,bot*1.3,W*.4,bot*1.3,W*.98,6); c.drawPath(b,P(INK,1,3.6))
    if o<.35:
        for i in range(4): c.drawLine(-W*.55+i*W*.36,bot*.8,-W*.62+i*W*.38,bot*.8+9,P(INK,1,2.8))
    if lid and o<.95: c.save(); c.clipPath(a,S.ClipOp.kDifference,True); q=S.Path(); q.moveTo(-W*1.0,-1); q.cubicTo(-W*.5,-H*1.6,W*.42,-H*1.6,W*.98,4); q.cubicTo(W*.42,top*1.35-3,-W*.5,top*1.35-3,-W*1.0,-1); q.close(); c.drawPath(q,P(lid)); c.drawPath(q,P(INK,1,2.6)); c.restore()
    c.restore()
def brow(c,x,y,s,ang=0.,w=1.,col=INK):
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(s,s); c.drawPath(sp([(-52,10,1),(-22,-9),(14,-12),(44,-1,1),(12,-1),(-20,3)]),P(col));
    if w>1: c.drawPath(sp([(-52,10,1),(-22,-9),(14,-12),(44,-1,1)],False),P(col,1,(w-1)*9))
    c.restore()
def mouth(c,x,y,s,op=0.,mood=0.,col='#a3281f'):
    c.save(); c.translate(x,y); c.scale(s,s); m=mood*7; d=op*17
    if op>.06: q=sp([(-30,-2-m*.6,1),(-8,-5),(9,-6,1),(7,d),(-10,d+2)]); c.drawPath(q,P('#3a0906')); c.save(); c.clipPath(q,S.ClipOp.kIntersect,True); c.drawRect(S.Rect.MakeLTRB(-30,-8,12,-1),P('#fbeecb')); c.restore(); c.drawPath(q,P(INK,1,3.4))
    u=sp([(-31,-2-m,1),(-10,-8),(4,-11),(12,-6,1),(-6,-1)]); l=sp([(-29,-1-m,1),(-6,1+d),(9,-2+d,1),(6,8+d),(-9,9+d)])
    for q in(l,u): c.drawPath(q,P(col)); c.drawPath(q,P(INK,1,2.6))
    c.restore()
def tache(c,x,y,s,curl=1.,thick=1.,col='#120806',droop=0.):
    c.save(); c.translate(x,y); c.scale(s,s); c.rotate(droop*14)
    q=sp([(26,-3,1),(8,-13*thick),(-14,-11*thick),(-38,3),(-58,8),(-72,-3*curl),(-70,-17*curl),(-58,-20*curl,1),(-62,-9*curl),(-56,-3*curl),(-50,18*thick),(-30,21*thick),(-6,9*thick)]); c.drawPath(q,P(col)); c.drawPath(q,P(INK,1,2.5)); c.drawPath(sp([(14,-5),(-14,-2),(-40,11),(-54,12)],False),P('#8a6040',.75,2.4)); c.restore()
def earring(c,x,y,r,cols=(GOLD,RED,GOLD)): rosette(c,x,y,r,cols,12)
# ================================================================== body pieces (sprites are cached per colour set)
@functools.lru_cache(None)
def sp_upper(skin,cuff,cuff2):
    def f(c):
        leather(c,sp([(-35,-22),(0,-34),(35,-20),(33,70),(27,166),(0,186),(-27,166),(-33,70)]),skin,dot=(9,17,2.6)); band(c,(-34,74),(34,74),32,cuff,GOLD,'tri'); band(c,(-33,104),(33,104),13,cuff2,GOLD,'dots'); rosette(c,0,74,20,(GOLD,cuff2,GOLD),9); rosette(c,0,164,12,(GOLD,RED),8)
    return make(-60,-60,60,210,K_BODY,f)
@functools.lru_cache(None)
def sp_fore(skin,cuff,cuff2):
    def f(c):
        leather(c,sp([(-26,-20),(0,-28),(26,-20),(24,70),(17,140),(0,152),(-17,140),(-24,70)]),skin,dot=(8,17,2.4)); band(c,(-20,112),(20,112),28,cuff,GOLD,'chev'); band(c,(-18,134),(18,134),12,cuff2,GOLD,'dots'); band(c,(-22,92),(22,92),10,cuff2,GOLD,'dots')
    return make(-50,-50,50,180,K_BODY,f)
@functools.lru_cache(None)
def sp_hand(skin,kind,ring=GOLD):
    def fing(c,pts,w):
        q=sp(pts,False); c.drawPath(q,P(INK,1,w+6)); c.drawPath(q,P(skin,1,w))
    def f(c):
        if kind=='open':
            for a,l in((-34,52),(-14,64),(6,64),(26,56)): r=math.radians(90+a); fing(c,[(math.cos(r)*20,math.sin(r)*20+6),(math.cos(r)*(20+l*.6),math.sin(r)*(20+l*.6)+6),(math.cos(r+.10)*(20+l),math.sin(r+.10)*(20+l)+6)],12)
            fing(c,[(14,8),(34,18),(44,34)],12); leather(c,sp([(-20,-12),(18,-12),(24,20),(12,40),(-14,40),(-24,18)]),skin,3.4,tex=0)
        elif kind=='fist':
            leather(c,sp([(-22,-12),(20,-12),(31,14),(24,42),(-6,48),(-27,34),(-28,8)]),skin,4,tex=0)
            for i in range(3): c.drawLine(24-i*13,18,22-i*13,42,P(INK,1,3.2))
            fing(c,[(22,6),(8,22),(-8,24)],13)
        elif kind=='point':
            fing(c,[(2,22),(5,56),(7,86)],13); leather(c,sp([(-21,-12),(19,-12),(28,14),(20,40),(-8,44),(-26,32),(-26,8)]),skin,4,tex=0)
            for i in range(2): c.drawLine(-2-i*11,20,-4-i*11,41,P(INK,1,3))
            fing(c,[(18,4),(22,20),(8,28)],12)
        elif kind=='palm':
            for i,(x,l) in enumerate(((-18,58),(-6,68),(7,68),(19,58))): fing(c,[(x,20),(x*1.05,20+l*.55),(x*1.02,20+l)],12)
            fing(c,[(-20,8),(-38,24),(-40,44)],12); leather(c,sp([(-22,-12),(22,-12),(27,22),(18,44),(-18,44),(-27,22)]),skin,3.4,tex=0); c.drawCircle(0,20,9,P('#c23a24')); c.drawCircle(0,20,9,P(INK,1,2)); c.drawCircle(0,20,3.4,P(HOLE))
        c.drawCircle(0,-6,8,P(ring)); c.drawCircle(0,-6,8,P(INK,1,2.4))
    return make(-70,-40,70,120,K_BODY,f)
@functools.lru_cache(None)
def sp_shin(skin,cloth,edge,bare=True):
    def f(c):
        leather(c,sp([(-38,-24),(0,-36),(37,-24),(36,60),(28,150),(21,208),(-21,208),(-30,150),(-42,60)]),skin,dot=(9,19,2.4))
        if cloth:
            q=sp([(-50,-34),(0,-48),(50,-34),(55,40),(52,118,1),(26,132),(0,121),(-28,134),(-54,118,1),(-58,40)]); leather(c,q,cloth,deco=lambda c:[c.drawLine(x,-40,x*1.14,136,P(INK,.5,2.4)) for x in range(-44,54,13)]); band(c,(-56,106),(54,106),19,edge,GOLD,'dots')
        band(c,(-28,172),(28,172),14,GOLD,RED,'dots'); band(c,(-25,190),(25,190),10,edge,GOLD,'dots')
    return make(-70,-60,70,230,K_BODY,f)
@functools.lru_cache(None)
def sp_foot(skin,shoe=None):
    def f(c):
        q=sp([(-20,-14),(18,-14),(34,8),(82,20),(104,30,1),(98,42),(20,44),(-28,42),(-34,22)]) if not shoe else sp([(-24,-20),(20,-20),(38,6),(88,10),(118,-14),(112,20),(98,44,1),(-30,44,1),(-36,18)])
        leather(c,q,shoe or skin,tex=0,dot=(8,15,2.2));
        if not shoe: [c.drawLine(74+i*8,24+i*2,72+i*8,36,P(INK,1,2.4)) for i in range(3)]
        rosette(c,2,-4,11,(GOLD,RED),8)
    return make(-60,-40,140,70,K_BODY,f)
@functools.lru_cache(None)
def sp_thigh(cloth,edge,stripe):
    def f(c):
        q=sp([(-60,-40),(0,-58),(60,-40),(66,50),(52,150),(38,214),(0,226),(-40,214),(-58,150),(-68,50)])
        def d(c):
            for i,y in enumerate(range(-40,230,26)): c.drawPath(sp([(-80,y+16),(0,y-6),(80,y+16)],False),P(stripe,1,8)); [hole(c,x,y+4+abs(x)*.16,2.1,False) for x in range(-54,60,18)]
        leather(c,q,cloth,deco=d)
    return make(-90,-80,90,250,K_BODY,f)
@functools.lru_cache(None)
def sp_torso(skin,build,neck1,neck2,cloth,style):
    w=dict(lean=1.,hero=1.1,brute=1.34,woman=.84,child=.8)[build]
    def f(c):
        belly=1.12 if build=='brute' else 1.; wa=66 if build=='woman' else 84
        q=sp([(-34,-352),(34,-352),(62*w,-334),(118*w,-316),(130*w,-280),(108*w,-206),(wa*w,-120),(78*w*belly,-40),(84*w,30),(-84*w,30),(-78*w*belly,-40),(-wa*w,-120),(-108*w,-206),(-130*w,-280),(-118*w,-316),(-62*w,-334)])
        def d(c):
            if style=='armor':
                for j,y in enumerate(range(-320,40,25)):
                    for i in range(-9,10): x=i*27+(j%2)*13; c.drawPath(sp([(x-13,y),(x+13,y),(x+11,y+18),(x,y+27,1),(x-11,y+18)]),P(cloth if (i+j)%3 else mix(cloth,'#000000',.35))); c.drawPath(sp([(x-13,y),(x+13,y),(x+11,y+18),(x,y+27,1),(x-11,y+18)]),P(INK,1,2.2)); hole(c,x,y+12,2.4,False)
            elif style=='blouse':
                c.drawRect(S.Rect.MakeLTRB(-200,-360,200,-196),P(cloth)); [hole(c,x+(y//22%2)*11,y,2.4,False) for y in range(-340,-200,22) for x in range(-130,140,22)]; band(c,(-140,-196),(140,-196),16,neck2,GOLD,'dots')
            else:
                c.drawPath(sp([(-60*w,-214),(-20,-196),(0,-206),(20,-196),(60*w,-214)],False),P(INK,.55,3)); c.drawPath(sp([(0,-200),(-3,-120),(0,-60)],False),P(INK,.4,2.6)); c.drawCircle(0,-52,5,P(INK,.7))
                if style=='sash': c.drawPath(sp([(-104*w,-330),(-20,-190),(70*w,-40),(90*w,0)],False),P(INK,1,34)); c.drawPath(sp([(-104*w,-330),(-20,-190),(70*w,-40),(90*w,0)],False),P(cloth,1,28)); [hole(c,x,y,2.6,False) for x,y,_ in along(sp([(-104*w,-330),(-20,-190),(70*w,-40),(90*w,0)],False),17)]
        leather(c,q,skin,deco=d,dot=(11,20,2.8),rim=None)
        beads(c,[(-66*w,-338),(-30,-296),(0,-286),(30,-296),(66*w,-338)],8.5,17,GOLD); beads(c,[(-88*w,-330),(-44,-258),(0,-238),(44,-258),(88*w,-330)],7,15,neck1)
        b=sp([(-78*w,-336),(-38,-278),(0,-264),(38,-278),(78*w,-336)],False); c.drawPath(b,P(INK,1,20)); c.drawPath(b,P(neck2,1,15)); [hole(c,x,y,2.8,False) for x,y,_ in along(b,15)]
        rosette(c,0,-226,25,(GOLD,neck1,GOLD),11)
    return make(-200,-380,200,60,K_BODY,f)
@functools.lru_cache(None)
def sp_skirt(cloth,edge,stripe,kind='dhoti',belt=GOLD):
    """hip wrap with the hanging pleat"""
    def f(c):
        q=sp([(-92,-44),(0,-56),(92,-44),(110,40),(112,120,1),(70,146),(34,126),(0,150),(-34,126),(-70,146),(-112,120,1),(-110,40)]) if kind=='dhoti' else sp([(-80,-44),(0,-54),(80,-44),(112,120),(142,330),(150,446,1),(76,462),(0,452),(-76,462),(-150,446,1),(-142,330),(-112,120)])
        B=q.getBounds().bottom()
        def d(c):
            for i in range(-9,10): c.drawPath(sp([(i*10,-60),(i*13,B*.5),(i*17,B+20)],False),P(INK,.45,2.4))
            st=30 if kind=='dhoti' else 46
            for j,y in enumerate(range(0,int(B)-30,st)):
                for i in range(-8,9): x=(i+.5*(j%2))*32; c.drawPath(sp([(x-7,y),(x,y-9),(x+7,y),(x,y+9)]),P(stripe)); hole(c,x,y,2.1,False)
        leather(c,q,cloth,deco=d)
        e=inset(q,11); c.save(); c.clipRect(S.Rect.MakeLTRB(-220,B-(78 if kind=='dhoti' else 96),220,B+30)); c.drawPath(e,P(edge,1,20)); [hole(c,x,y,3,False) for x,y,_ in along(e,16)]; c.drawPath(q,P(INK,1,4.5)); c.restore()
    return make(-190,-90,190,490,K_BODY,f)
@functools.lru_cache(None)
def sp_pleat(cloth,edge,stripe,L=230):
    def f(c):
        q=sp([(-30,-10),(30,-10),(40,L*.5),(54,L-8,1),(28,L+10),(0,L-4),(-28,L+10),(-54,L-8,1),(-40,L*.5)])
        leather(c,q,cloth,deco=lambda c:[c.drawPath(sp([(i*7,-10),(i*9,L*.5),(i*12,L+12)],False),P(stripe if i%2 else INK,.8,3)) for i in range(-4,5)]); band(c,(-50,L-26),(50,L-26),24,edge,GOLD,'tri'); band(c,(-46,L-50),(46,L-50),10,GOLD,RED,'dots')
    return make(-80,-30,80,L+30,K_BODY,f)
@functools.lru_cache(None)
def sp_belt(a,b):
    def f(c):
        band(c,(-90,0),(90,0),34,a,GOLD,'chev'); beads(c,[(-88,24),(-44,44),(0,50),(44,44),(88,24)],7,16,b); rosette(c,0,0,32,(GOLD,b,GOLD),12)
        for x in(-52,52): rosette(c,x,4,18,(GOLD,a),9)
    return make(-120,-50,120,80,K_BODY,f)
# ================================================================== crowns and heads
def crown_tall(c,a=RED,b=GREEN,g=GOLD,h=1.):
    """tiered temple crown"""
    c.save(); c.translate(8,-218); c.scale(1.02,h)
    q=sp([(-104,24),(-112,-14),(-78,-66),(-58,-128),(-34,-184),(-8,-226),(4,-252,1),(16,-226),(38,-184),(62,-128),(84,-66),(102,-10),(92,26),(0,14)]); leather(c,q,g,dot=(8,14,2.8),deco=lambda c:[c.drawPath(sp([(-130,y+20),(0,y-14),(130,y+20)],False),P(col,1,w)) for y,col,w in((-40,a,26),(-96,b,20),(-142,a,16),(-184,b,12))])
    for x,y,r in((0,-58,28),(-48,-44,17),(48,-44,17),(0,-116,20),(-26,-110,11),(26,-110,11),(0,-160,14),(0,-198,10)): rosette(c,x,y,r,(HOLE,a,g),10)
    band(c,(-108,8),(96,8),30,a,g,'tri'); beads(c,[(-108,28),(-6,20),(96,26)],8,17,HOLE); c.drawCircle(4,-258,12,P(a)); c.drawCircle(4,-258,12,P(INK,1,3)); c.drawCircle(4,-258,4.5,P(HOLE))
    leather(c,sp([(-104,10),(-150,-6),(-168,-58),(-150,-104,1),(-134,-62),(-110,-36)]),b,dot=(7,12,2.2)); c.restore()
def crown_krishna(c):
    c.save(); c.translate(8,-218)
    for i,(a,s) in enumerate(((-24,1.),(2,1.12),(27,.95))):
        with at(c,2+i*6-6,-58,a,s):
            c.drawPath(sp([(0,0),(-3,-60),(0,-128)],False),P(INK,1,8)); c.drawPath(sp([(0,0),(-3,-60),(0,-128)],False),P('#caa23c',1,4))
            leather(c,sp([(0,-206,1),(32,-168),(35,-124),(0,-82,1),(-35,-124),(-32,-168)]),'#2f8f4e',3.6,tex=0,deco=lambda c:[c.drawLine(0,-88,x,y,P('#174d2a',.8,2)) for x,y in((-34,-168),(-24,-190),(24,-190),(34,-168),(-34,-132),(34,-132))])
            for col,rx,ry in(('#d9a52c',23,30),('#1fa39a',17,23),('#1c3f9a',11,15)): c.drawPath(oval(0,-142,rx,ry),P(col)); c.drawPath(oval(0,-142,rx,ry),P(INK,1,2))
            c.drawCircle(0,-142,4.5,P(HOLE))
    q=sp([(-104,26),(-110,-12),(-70,-54),(-30,-82),(2,-112,1),(34,-82),(72,-54),(100,-8),(92,28),(0,14)]); leather(c,q,GOLD,dot=(8,14,2.8),deco=lambda c:c.drawPath(sp([(-120,-14),(0,-46),(120,-10)],False),P(RED,1,26)))
    for x,y,r in((0,-48,27),(-46,-30,16),(46,-30,16)): rosette(c,x,y,r,(HOLE,PEACOCK,GOLD),10)
    band(c,(-106,10),(96,10),28,PEACOCK,GOLD,'tri'); beads(c,[(-106,28),(-6,20),(96,26)],7.5,16,HOLE); c.restore()
def helm(c,a='#3b2140',b='#b0352a',g='#c98f2c'):
    """war helmet with sweeping horns"""
    c.save(); c.translate(6,-216)
    for s,x in((-1,-70),(1,66)):
        q=sp([(x,-18),(x+s*66,-30),(x+s*118,-92),(x+s*112,-176),(x+s*78,-222,1),(x+s*82,-160),(x+s*66,-104),(x+s*18,-66)]); leather(c,q,'#e9d3a0',dot=(9,17,2.4),tex=1); [c.drawPath(sp([(x+s*(20+i*20),-24-i*20),(x+s*(26+i*17),-62-i*22)],False),P(INK,.8,3.4)) for i in range(4)]
    q=sp([(-108,34),(-114,-24),(-76,-96),(0,-136),(76,-96),(106,-20),(96,34),(0,20)]); leather(c,q,a,dot=(9,16,2.8),deco=lambda c:[c.drawPath(sp([(-130,y+26),(0,y-12),(130,y+26)],False),P(col,1,w)) for y,col,w in((-26,b,24),(-72,g,14))])
    leather(c,sp([(-14,-128),(14,-128),(20,-170),(0,-226,1),(-20,-170)]),b,dot=(6,11,2)); rosette(c,0,-62,32,(g,b,HOLE),12); band(c,(-112,12),(100,12),32,g,a,'tri'); beads(c,[(-110,32),(-6,24),(100,30)],8,17,b); c.restore()
def hair(c,col='#160b09',L=1.,curl=True):
    q=sp([(70,-226),(20,-258),(-60,-240),(-104,-180),(-112,-100),(-104,-20),(-92,60*L,1),(-60,30*L),(-44,-30),(-50,-100),(-34,-180),(30,-214)]); leather(c,q,col,3.6,deco=lambda c:[c.drawPath(sp([(40-i*14,-240+i*5),(-40-i*9,-190),(-70-i*7,-90),(-66-i*7,40*L)],False),P('#5b3a28',.9,2.6)) for i in range(5)],tex=0)
    if curl: [rosette(c,-94+i*4,-20+i*26*L,13-i,('#160b09','#7a4a2c'),7) for i in range(3)]
@functools.lru_cache(None)
def sp_head(kind):
    H=HEADS[kind]
    def f(c):
        if H.get('hair',1): hair(c,H.get('hc','#160b09'),H.get('hl',1.),H.get('curl',True))
        def d(c):
            c.drawPath(sp([(66,-58),(40,-44),(10,-50)],False),P(INK,.25,3)); c.drawPath(sp([(108,-108),(92,-104),(86,-96)],False),P(INK,.8,3)); c.drawPath(sp([(82,-116),(74,-100),(84,-88)],False),P(INK,.35,2.6))
            if H.get('blush'): c.drawCircle(52,-86,20,P(H['blush'],.35,blur=8))
        leather(c,head_path(H.get('nose',1),H.get('chin',1),H.get('jaw',1)),H['skin'],5,deco=d,dot=None,shade=.4); dots(c,sp([(-24,2),(4,8),(30,2)],False),0,14,2.4)
        if H.get('cap'):
            q=sp([(99,-206),(86,-242),(20,-258),(-56,-238),(-90,-176),(-84,-110),(-44,-104),(-30,-160),(10,-196),(58,-206)]); leather(c,q,H.get('hc','#160b09'),4,deco=lambda c:[c.drawPath(sp([(96-i*16,-250),(40-i*18,-214),(-40-i*8,-120)],False),P('#5b3a28',.8,2.4)) for i in range(7)],tex=0)
        ear=sp([(-34,-140),(-14,-152),(2,-132),(-6,-104),(-22,-92),(-34,-112)]); c.drawPath(ear,P(H['skin'])); c.drawPath(ear,P(INK,1,4)); c.drawPath(sp([(-24,-136),(-10,-134),(-16,-112)],False),P(INK,.8,3))
        if H.get('ear',1): earring(c,-18,-74,27,H.get('ear',(GOLD,RED,GOLD)))
        if H.get('beard'):
            q=sp([(-40,-112),(-26,-70),(20,-52),(64,-66),(96,-62,1),(100,-34),(84,10),(58,56,1),(40,22),(18,40,1),(2,8),(-24,14,1),(-44,-40)]); leather(c,q,H['beard'],3.8,deco=lambda c:[c.drawPath(sp([(-20+i*18,-70),(-4+i*15,-24),(4+i*12,34)],False),P('#ffffff',.22,2.6)) for i in range(7)],tex=0)
        t=H.get('tilak');
        if t=='u': c.drawPath(sp([(66,-226),(70,-192),(82,-186),(90,-196),(88,-222)],False),P('#fff3cf',1,5)); c.drawLine(79,-222,81,-198,P(RED,1,5))
        elif t=='dot': c.drawCircle(80,-190,8,P(RED)); c.drawCircle(80,-190,8,P(INK,1,2))
        elif t=='bar': [c.drawPath(sp([(56,-196-i*11),(76,-200-i*11),(92,-196-i*11)],False),P('#fff3cf',1,4.5)) for i in range(3)]
        H['crown'](c) if H.get('crown') else None
    return make(-200,-640,240,120,K_HEAD,f)
def topknot(c):
    leather(c,sp([(-60,-236),(-20,-290),(30,-300),(56,-262),(40,-236)]),'#160b09',3.6,tex=0); band(c,(-40,-244),(46,-250),14,GOLD,RED,'dots')
def buds(c):  # wired earphones for the modern man
    c.drawCircle(-14,-118,12,P('#f3f0e6')); c.drawCircle(-14,-118,12,P(INK,1,3)); c.drawPath(sp([(-14,-106),(-6,-60),(10,20),(4,90)],False),P(INK,1,8)); c.drawPath(sp([(-14,-106),(-6,-60),(10,20),(4,90)],False),P('#f3f0e6',1,4))
def bunhair(c):
    leather(c,circ(-104,-190,46),'#160b09',3.6,tex=0); rosette(c,-104,-190,26,(HOLE,VERM,GOLD),9); band(c,(-30,-196),(92,-214),13,GOLD,RED,'dots'); rosette(c,96,-206,14,(GOLD,RED),8)
def turban(c,a='#c9572c',b='#f0c25a'):
    leather(c,sp([(-96,-150),(-110,-200),(-70,-262),(0,-292),(72,-272),(112,-222),(100,-186),(20,-208),(-50,-176)]),a,4,dot=(9,17,2.4),deco=lambda c:[c.drawPath(sp([(-110+i*30,-150),(-40+i*26,-230),(60+i*20,-290)],False),P(INK,.5,4)) for i in range(6)]); rosette(c,84,-226,17,(b,a,b),9)
HEADS=dict(
 man=dict(cap=1,skin='#a9713f',crown=turban,curl=False,hl=.3),
 man2=dict(cap=1,skin='#bb8450',crown=lambda c:turban(c,'#2f7a5a','#f0c25a'),curl=False,hl=.3,nose=.95),
 friend=dict(skin='#b87a45',crown=lambda c:crown_tall(c,'#2f6f73','#8d3a2a','#d8a23a',.72),tilak='bar'),
 asura=dict(skin='#4c6b46',crown=lambda c:helm(c,'#2b2b1c','#8c2a24','#b9862c'),ear=('#c98f2c','#3b2140','#c98f2c'),hc='#0d0a06',nose=1.18,chin=1.12,jaw=1.12),
 asura2=dict(skin='#7a3f52',crown=lambda c:helm(c,'#23202e','#b0502a','#b9862c'),ear=('#c98f2c','#3b2140','#c98f2c'),hc='#0d0a06',nose=1.16,chin=1.10,jaw=1.10),
 krishna=dict(skin='#2c5fa8',crown=crown_krishna,tilak='u',ear=(GOLD,VERM,GOLD),hl=1.25,blush='#7fa8e6',nose=.94,chin=.93,jaw=.94),
 king=dict(skin='#c98a4e',crown=lambda c:crown_tall(c,'#b3341f','#2f6f73',GOLD),tilak='bar',beard=None,blush='#c2542f'),
 kingold=dict(skin='#c08a52',crown=lambda c:crown_tall(c,'#b3341f','#2f6f73',GOLD),tilak='bar',beard='#ece4d4',hc='#d6ccba',blush='#a5532f',hl=1.5),
 kaal=dict(skin='#6d2f3b',crown=helm,ear=('#c98f2c','#3b2140','#c98f2c'),hc='#120708',nose=1.10,chin=1.06,jaw=1.08,hl=1.1),
 indra=dict(skin='#e0a55e',crown=lambda c:crown_tall(c,'#7b2f87','#c43f2c',GOLD,1.05),tilak='u'),
 deva=dict(skin='#d99a63',crown=lambda c:crown_tall(c,'#2f7a4d','#b3341f',GOLD,.92),tilak='u'),
 queen=dict(cap=1,skin='#d39a62',crown=bunhair,tilak='dot',curl=False,nose=.9,chin=.9,jaw=.9,blush='#cc5a3a'),
 child=dict(cap=1,skin='#d6a068',crown=topknot,tilak='dot',curl=False,hl=.3,nose=.86,chin=.86,jaw=.9,blush='#cc5a3a'),
 modern=dict(ear=None,cap=1,skin='#b77a4a',crown=buds,hair=0,curl=False,hl=.12,nose=.98))
# ================================================================== whole puppets
class Actor:
    """one jointed puppet. draw(c,pose) with angles in degrees (0 = limb hangs down, + = swings forward)"""
    def __init__(s,head,skin,cloth,edge,stripe,build='hero',cuff=(RED,GREEN),neck=(RED,GREEN),torso='bare',tcloth=OCHRE,skirt='dhoti',shoe=None,sash=None,tash=None,scale=1.,shincloth=True,browc=INK,garland=False):
        s.__dict__.update(locals()); del s.__dict__['s']
    BASE=dict(lean=0,head=0,look=(0,0),eye=1.,brow=0.,browy=0.,mouth=0.,mood=0.,ua1=14,fa1=16,ha1=0,ua2=-10,fa2=14,ha2=0,hand1='open',hand2='open',th1=16,sh1=-6,ft1=0,th2=-16,sh2=-4,ft2=0,sway=0.,wind=0.,t=0.,flip=1.,glow=None,tilt=0,legs=True,garl=0.,hf=1.,bags=0.)
    def arm(s,c,x,y,u,f,h,kind,far=False,prop=None):
        with at(c,x,y,-u):
            put(c,sp_upper(s.skin,*s.cuff),s._far if far else None)
            with at(c,0,150,-f):
                with at(c,0,136,-h):
                    if prop: prop(c)
                    put(c,sp_hand(s.skin,kind),s._far if far else None)
                put(c,sp_fore(s.skin,*s.cuff),s._far if far else None)
    def leg(s,c,x,y,th,sh,ft,far=False):
        q=s._far if far else None
        with at(c,x,y,-th):
            with at(c,0,192,-sh):
                with at(c,0,206,-ft): put(c,sp_foot(s.skin,s.shoe),q)
                put(c,sp_shin(s.skin,s.cloth if s.shincloth else None,s.edge),q)
            put(c,sp_thigh(s.cloth,s.edge,s.stripe),q)
    def face(s,c,p):
        """live features on the head"""
        H=HEADS[s.head]; g=p['glow']; L=mix(H['skin'],'#000000',.18)
        eye(c,48,-138,1.06,p['eye'],p['look'],lid=L,tilt=-3,glow=g); brow(c,50,-180-p['browy']*8+(1-clamp(p['eye']))*5,1.0,-p['brow']*17,1.35 if s.build=='brute' else 1.,s.browc)
        mouth(c,88,-78,.98,p['mouth'],p['mood'],'#7d1f1d' if s.build=='brute' else '#a8321f')
        if p['bags']:
            for i in range(3): c.drawPath(sp([(16+i*4,-112+i*7),(46,-100+i*8),(78-i*4,-108+i*7)],False),P(INK,.55*p['bags'],3.2-i*.6))
            c.drawCircle(46,-108,30,P('#3a1430',.30*p['bags'],blur=9))
        if s.tash: tache(c,86,-97,*s.tash)
    def draw(s,c,x=0,y=0,rot=0,sc=1.,**kw):
        p={**s.BASE,**kw}; s._far=haze('#150807',.30); w=dict(lean=1.,hero=1.1,brute=1.34,woman=.84,child=.8)[s.build]; z=sc*s.scale
        with at(c,x,y,rot,z*p['flip'],z):
            if s.sash: s.shawl(c,p,w,back=True)
            with at(c,0,0,p['lean']): s.arm(c,-104*w+8,-292,p['ua2'],p['fa2'],p['ha2'],p['hand2'],True,p.get('prop2'))
            if p['legs']:
                if s.skirt!='saree': s.leg(c,-34,20,p['th2'],p['sh2'],p['ft2'],True); s.leg(c,34,20,p['th1'],p['sh1'],p['ft1'])
                else:
                    for q,a in((-34,p['ft2']),(30,p['ft1'])):
                        with at(c,q,440,-a): put(c,sp_foot(s.skin,s.shoe))
            with at(c,0,0,p['lean']*.35+p['sway']*2): put(c,sp_skirt(s.cloth,s.edge,s.stripe,s.skirt))
            if s.skirt=='dhoti':
                with at(c,8,30,p['sway']*6+p['wind']*10+p['lean']*.3): put(c,sp_pleat(s.edge,s.cloth,s.stripe))
            with at(c,0,0,p['lean']):
                put(c,sp_torso(s.skin,s.build,*s.neck,s.tcloth,s.torso));
                with at(c,2,-330,p['head'],p['hf'],1): put(c,sp_head(s.head)); s.face(c,p)
                put(c,sp_belt(s.cuff[0],s.cuff[1]))
                if s.garland: s.vana(c,p,w)
                s.arm(c,104*w-8,-292,p['ua1'],p['fa1'],p['ha1'],p['hand1'],False,p.get('prop1'))
            if s.sash: s.shawl(c,p,w,back=False)
    def vana(s,c,p,w):
        """the long garland of lotuses"""
        g=p['garl']+p['sway']*10; q=sp([(-62*w,-336),(-70+g*.4,-200),(-46+g*.8,-60),(0+g,14),(46+g*.8,-60),(70+g*.4,-200),(62*w,-336)],False); c.drawPath(q,P('#1d5a30',1,9))
        for i,(x,y,a) in enumerate(along(q,31)):
            col=('#f3a7b5','#fff0d6','#e2557b')[i%3]
            for k in range(6): r=math.radians(a+k*60); c.drawCircle(x+math.cos(r)*8,y+math.sin(r)*8,7.2,P(col)); c.drawCircle(x+math.cos(r)*8,y+math.sin(r)*8,7.2,P(INK,.9,1.8))
            c.drawCircle(x,y,5.2,P(GOLD)); c.drawCircle(x,y,2,P(HOLE))
    def shawl(s,c,p,w,back):
        """cape: broad cloth hung behind the shoulders, streams out with speed (wind -1..1, negative = blown backwards)"""
        if not back: return
        a,b=s.sash; t=p['t']; v=clamp(p['wind'],-1.2,1.2); n=9; L=470; A=[];B=[];M=[]
        for i in range(n):
            u=i/(n-1); flow=v*(.25+.75*u); wob=math.sin(t*(2.2+4.5*abs(v))-u*3.6)*(7+26*abs(v))*u; ang=math.radians(flow*78*min(1,u*1.5)); half=(96*w+(58-34*abs(v))*u)*(1-.42*abs(v)*u)
            if i==0: X,Y=0,-322
            else: X+=math.sin(ang)*L/(n-1); Y+=math.cos(ang)*L/(n-1)
            nx,ny=math.cos(ang),-math.sin(ang); A.append((X-nx*half+wob*.6,Y-ny*half)); B.append((X+nx*half+wob,Y+ny*half)); M.append((X,Y))
        q=sp([(A[0][0],A[0][1],1)]+A[1:-1]+[(A[-1][0],A[-1][1],1),((A[-1][0]*2+B[-1][0])/3,(A[-1][1]*2+B[-1][1])/3+16),((A[-1][0]+B[-1][0]*2)/3,(A[-1][1]+B[-1][1]*2)/3-12),(B[-1][0],B[-1][1],1)]+B[1:-1][::-1]+[(B[0][0],B[0][1],1)])
        c.drawPath(q,P(a)); c.save(); c.clipPath(q,S.ClipOp.kIntersect,True)
        for k in range(1,8):
            f=k/8; ln=[(x*(1-f)+x2*f,y*(1-f)+y2*f) for (x,y),(x2,y2) in zip(A,B)]; c.drawPath(sp(ln,False),P(INK,.30,5 if k%2 else 9))
            if k%2==0: [hole(c,x,y,2.8,False) for x,y,_ in along(sp(ln,False),30)]
        for f,wd,cl in((.90,34,b),(.80,9,GOLD)):
            i=f*(n-1); i0=min(n-2,int(i)); r=i-i0; l=(lerp(A[i0][0],A[i0+1][0],r),lerp(A[i0][1],A[i0+1][1],r)); g=(lerp(B[i0][0],B[i0+1][0],r),lerp(B[i0][1],B[i0+1][1],r)); c.drawLine(*l,*g,P(cl,1,wd,cap=False)); c.drawLine(*l,*g,P(INK,.0)); [hole(c,lerp(l[0],g[0],z/9),lerp(l[1],g[1],z/9),4 if wd>20 else 2,wd>20) for z in range(1,9)]
        c.drawPath(q,P(INK,.45,26,blur=9)); c.restore(); c.drawPath(q,P(INK,1,4.5))
@functools.lru_cache(None)
def sp_sword(col='#e9e2cf'):
    def f(c): leather(c,sp([(-13,20,1),(13,20,1),(24,190),(20,330),(-14,440,1),(-26,330),(-18,190)]),col,4,dot=None,tex=.6); c.drawLine(0,36,-2,380,P(INK,.5,3)); band(c,(-46,18),(46,18),18,GOLD,RED,'dots'); leather(c,rrect(-9,-34,9,14,5),'#7a2c1e',3,tex=0); c.drawCircle(0,-40,12,P(GOLD)); c.drawCircle(0,-40,12,P(INK,1,3))
    return make(-60,-60,60,450,2.,f)
@functools.lru_cache(None)
def sp_stick():
    def f(c): leather(c,rrect(-10,-60,10,170,5),'#6a4024',4,dot=(5,20,2)); leather(c,sp([(-22,150),(22,150),(30,200),(-30,200)]),'#8a5a2c',4); band(c,(-26,168),(26,168),12,GOLD,RED,'dots')
    return make(-40,-70,40,210,2.,f)
@functools.lru_cache(None)
def sp_shield(a='#2f6f73',b=GOLD):
    def f(c): leather(c,circ(0,0,120),a,5,dot=(12,20,3.4)); rosette(c,0,0,74,(b,a,b),16); [rosette(c,math.cos(tau*i/6)*94,math.sin(tau*i/6)*94,14,(b,RED),8) for i in range(6)]
    return make(-130,-130,130,130,1.6,f)
def run(t,f=2.5,A=1.):
    """run cycle: angles for one moment"""
    a=tau*f*t; s,c_=math.sin(a),math.cos(a); kn=lambda q:-(12+62*max(0.,math.sin(q+2.15))**1.2)*A
    return dict(th1=(44*s+10)*A,sh1=kn(a),ft1=(-18*max(0,-s))*A,th2=(-44*s+10)*A,sh2=kn(a+math.pi),ft2=(-18*max(0,s))*A,ua1=-46*s*A,fa1=74+14*c_,ua2=46*s*A,fa2=74-14*c_,lean=15*A,sway=.5*math.sin(2*a),hand1='fist',hand2='fist'),-abs(math.sin(a+.5))*26*A
KRISHNA=Actor('krishna','#2c5fa8','#eeb02c','#c9341f','#c9341f',build='lean',cuff=('#b3201f','#1c6f8d'),neck=('#b3201f','#1c6f8d'),sash=('#e8842a','#ffe08a'),garland=True)
KING=Actor('king','#c98a4e','#a92c22','#e0a02e','#e8b44a',build='hero',cuff=('#2f6f73','#b3341f'),neck=('#2f6f73','#b3341f'),torso='sash',tcloth='#2f6f73',sash=('#2f6f73','#f2c65a'),tash=(1.,1.,1.))
KINGOLD=Actor('kingold','#c08a52','#a92c22','#e0a02e','#e8b44a',build='hero',cuff=('#2f6f73','#b3341f'),neck=('#2f6f73','#b3341f'),torso='sash',tcloth='#2f6f73',sash=('#2f6f73','#f2c65a'),tash=(.95,.35,1.35,'#f4eee0',-1.5),browc='#d9d0c0')
KAAL=Actor('kaal','#6d2f3b','#2b1a33','#b0352a','#7c2f3c',build='brute',cuff=('#3b2140','#b0352a'),neck=('#b0352a','#3b2140'),torso='armor',tcloth='#4a2a4e',shoe='#2b1a33',sash=('#8c1f22','#e08a3a'),tash=(1.,1.35,1.45),scale=1.10)
INDRA=Actor('indra','#e0a55e','#7b2f87','#e8b030','#e8b030',cuff=('#c43f2c','#7b2f87'),neck=('#c43f2c','#7b2f87'),sash=('#f3d58c','#c43f2c'))
DEVA=Actor('deva','#d99a63','#2f7a4d','#e8b030','#e8b030',cuff=('#b3341f','#2f7a4d'),neck=('#b3341f','#2f7a4d'),sash=('#f0b55c','#2f7a4d'))
QUEEN=Actor('queen','#d39a62','#b52a4a','#e8b030','#f0c054',build='woman',cuff=('#2f7a4d','#b52a4a'),neck=('#2f7a4d','#b52a4a'),torso='blouse',tcloth='#2f7a4d',skirt='saree',scale=.92)
CHILD=Actor('child','#d6a068','#e08a2a','#2f6f73','#b3341f',build='child',cuff=('#b3341f','#2f6f73'),neck=('#b3341f','#2f6f73'),scale=.56)

MAN=Actor('man','#a9713f','#d9cba8','#c9572c','#b9a06a',build='lean',cuff=('#8a5a2c','#c9572c'),neck=('#8a5a2c','#c9572c'),torso='sash',tcloth='#c9572c')
MAN2=Actor('man2','#bb8450','#e6dcc0','#2f7a5a','#c9b27a',build='lean',cuff=('#8a5a2c','#2f7a5a'),neck=('#8a5a2c','#2f7a5a'),torso='sash',tcloth='#2f7a5a')
FRIEND=Actor('friend','#b87a45','#2f5f8a','#e0a02e','#e8b44a',build='hero',cuff=('#2f6f73','#8d3a2a'),neck=('#2f6f73','#8d3a2a'),torso='sash',tcloth='#8d3a2a',tash=(.9,.9,.9))
FRIEND2=Actor('friend','#b87a45','#5a2f6a','#e0a02e','#e8b44a',build='hero',cuff=('#2f6f73','#8d3a2a'),neck=('#2f6f73','#8d3a2a'),torso='armor',tcloth='#6a4a2a',tash=(.9,.9,.9))
ASURA=Actor('asura','#4c6b46','#3a1f16','#8c2a24','#7a4a1c',build='brute',cuff=('#2b2b1c','#8c2a24'),neck=('#8c2a24','#2b2b1c'),torso='armor',tcloth='#5a3a1c',shoe='#23160c',tash=(.9,1.3,1.4),scale=1.02)
ASURA2=Actor('asura2','#7a3f52','#1f2434','#b0502a','#40486a',build='brute',cuff=('#23202e','#b0502a'),neck=('#b0502a','#23202e'),torso='armor',tcloth='#3a4058',shoe='#16141c',tash=(.9,1.3,1.3),scale=1.0)
# ------------------------------------------------------------------ the man of today
@functools.lru_cache(None)
def sp_tee(col='#3f6f86',b='#f0c25a'):
    def f(c):
        q=sp([(-34,-352),(34,-352),(66,-336),(124,-314),(134,-270),(106,-206),(90,-120),(88,-40),(92,34),(-92,34),(-88,-40),(-90,-120),(-106,-206),(-134,-270),(-124,-314),(-66,-336)])
        leather(c,q,col,dot=(11,21,2.6),deco=lambda c:[c.drawRect(S.Rect.MakeLTRB(-200,y,200,y+16),P(b,.8)) for y in(-196,-160)]); c.drawPath(sp([(-52,-344),(0,-312),(52,-344)],False),P(INK,1,16)); c.drawPath(sp([(-52,-344),(0,-312),(52,-344)],False),P(b,1,10))
    return make(-200,-380,200,60,K_BODY,f)
@functools.lru_cache(None)
def sp_arm2(skin,sleeve):
    def f(c):
        leather(c,sp([(-33,-22),(0,-32),(33,-20),(29,70),(25,166),(0,184),(-25,166),(-30,70)]),skin,dot=(9,19,2.2)); leather(c,sp([(-44,-30),(0,-44),(44,-28),(46,40),(40,92,1),(0,100),(-40,92,1),(-46,40)]),sleeve,dot=(8,15,2.2)); band(c,(-40,82),(40,82),13,'#f0c25a',sleeve,'dots')
    return make(-60,-60,60,210,K_BODY,f)
@functools.lru_cache(None)
def sp_fore2(skin):
    def f(c): leather(c,sp([(-24,-20),(0,-26),(24,-20),(22,70),(15,140),(0,152),(-15,140),(-22,70)]),skin,dot=(8,19,2.2)); band(c,(-16,128),(16,128),14,'#22272e','#5fd0c0','bar')
    return make(-50,-50,50,180,K_BODY,f)
@functools.lru_cache(None)
def sp_shorts():
    def f(c): leather(c,sp([(-92,-20),(0,-30),(92,-20),(100,60),(96,112,1),(8,104),(0,70),(-8,104),(-96,112,1),(-100,60)]),'#4a4f86',4.5,dot=(10,19,2.4)); band(c,(-92,-10),(92,-10),20,'#f0c25a','#2f6b86','dots')
    return make(-120,-50,120,130,K_BODY,f)
class Modern(Actor):
    def arm(s,c,x,y,u,f,h,kind,far=False,prop=None):
        q=s._far if far else None
        with at(c,x,y,-u):
            put(c,sp_arm2(s.skin,s.tcloth),q)
            with at(c,0,150,-f):
                with at(c,0,136,-h):
                    if prop: prop(c)
                    put(c,sp_hand(s.skin,kind,s.skin),q)
                put(c,sp_fore2(s.skin),q)
    def draw(s,c,x=0,y=0,rot=0,sc=1.,**kw):
        p={**s.BASE,**kw}; s._far=haze('#150807',.30); z=sc*s.scale
        with at(c,x,y,rot,z*p['flip'],z):
            if p['legs']: s.leg(c,-34,20,p['th2'],p['sh2'],p['ft2'],True); s.leg(c,34,20,p['th1'],p['sh1'],p['ft1']); put(c,sp_shorts())
            with at(c,0,0,p['lean']):
                s.arm(c,-92,-292,p['ua2'],p['fa2'],p['ha2'],p['hand2'],True,p.get('prop2')); put(c,sp_tee(s.tcloth))
                with at(c,2,-330,p['head'],p['hf'],1): put(c,sp_head(s.head)); s.face(c,p)
                s.arm(c,92,-292,p['ua1'],p['fa1'],p['ha1'],p['hand1'],False,p.get('prop1'))
MODERN=Modern('modern','#b77a4a','#4a4f86','#f0c25a','#6a70ac',build='lean',tcloth='#2f6b86')
# ------------------------------------------------------------------ poses
def pose(t,keys,ease='io'):
    """keys [(time,dict[,ease])]: numbers glide, words switch"""
    if t<=keys[0][0]: return {**Actor.BASE,**keys[0][1]}
    cur={**Actor.BASE,**keys[0][1]}
    for a,b in zip(keys,keys[1:]):
        nxt={**cur,**b[1]}
        if t<b[0]:
            u=EASE[b[2] if len(b)>2 else ease]((t-a[0])/max(1e-6,b[0]-a[0])); o={}
            for k,v in nxt.items():
                w=cur.get(k,v)
                if isinstance(v,(int,float)) and not isinstance(v,bool) and isinstance(w,(int,float)): o[k]=lerp(w,v,u)
                elif isinstance(v,tuple) and isinstance(w,tuple): o[k]=tuple(lerp(x,y,u) for x,y in zip(w,v))
                else: o[k]=v if u>.5 else w
            return o
        cur=nxt
    return cur
def alive(p,t,seed=0,a=1.):
    """breathing, tiny sway and blinks so nobody ever stands still"""
    q=dict(p); q['lean']=p['lean']+fbm(t*.7,seed)*1.3*a; q['head']=p['head']+fbm(t*.9,seed+7)*2.2*a; q['ua1']=p['ua1']+fbm(t*.6,seed+3)*3*a; q['ua2']=p['ua2']+fbm(t*.55,seed+4)*3*a; q['sway']=p['sway']+fbm(t*.8,seed+5)*.35*a; q['t']=t
    b=(t+seed*1.37)%3.1; k=1-max(0,1-abs(b-.09)/.085); q['eye']=p['eye']*(k if p['eye']>.45 else 1); return q
