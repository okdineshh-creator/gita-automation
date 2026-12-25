"""EXTRA cast and props (25 Dec): war elephant, chariot, spear, throne, and the people of two new Shorts. from extra import *"""
from kit import *
H_=cast.HEADS if 'cast' in globals() else __import__('cast').HEADS
from cast import turban,crown_tall,HEADS
import cast2 as _c2
HEADS.update(
 sanjay=dict(cap=1,skin='#a86c3c',crown=lambda c:turban(c,'#f0e6cc','#1f8a8c'),curl=False,hl=.8,tilak='u'),
 dhrit=dict(skin='#b98352',crown=lambda c:crown_tall(c,'#5a2f86','#c43f6a','#f0c04a',.86),tilak='bar',beard='#d9d6d2',hc='#c9c4bc',hl=1.5,ear=('#ffd25e','#5a2f86','#ffd25e')),
 duryo=dict(skin='#a5653a',crown=lambda c:crown_tall(c,'#141414','#c4281f','#f0a83a',1.),tilak='bar',hl=1.2,nose=1.04,chin=1.04),
 drona=dict(cap=1,skin='#b98a58',crown=_c2.whiteknot,tilak='u',beard='#e9e4d8',hc='#d8d2c4',hl=1.2,ear=None),
 vyas=dict(cap=1,skin='#6b452c',crown=_c2.whiteknot,tilak='u',beard='#8d8478',hc='#5a4c40',hl=1.6,ear=None))
ACTORS.update(
 SANJAY=Actor('sanjay','#a86c3c','#1f8a8c','#f0c25a','#f0c25a',build='lean',cuff=('#1f8a8c','#c9572c'),neck=('#1f8a8c','#c9572c'),torso='sash',tcloth='#e8842a',tash=(.85,.8,.85)),
 DHRIT=Actor('dhrit','#b98352','#5a2f86','#f0c04a','#c43f6a',build='hero',cuff=('#c43f6a','#5a2f86'),neck=('#c43f6a','#5a2f86'),torso='sash',tcloth='#c43f6a',sash=('#5a2f86','#f0c04a'),tash=(.95,.35,1.3,'#d9d6d2',-1.5),browc='#c9c4bc'),
 DURYO=Actor('duryo','#a5653a','#8c1420','#f0a83a','#1c1c1c',build='hero',cuff=('#1c1c1c','#c4281f'),neck=('#1c1c1c','#c4281f'),torso='armor',tcloth='#5a1018',sash=('#1c1c1c','#c4281f'),tash=(1.,1.1,1.1)),
 DRONA=Actor('drona','#b98a58','#e9e4d8','#2f7a5a','#2f7a5a',build='lean',cuff=('#7a4a2c','#2f7a5a'),neck=('#7a4a2c','#2f7a5a'),torso='armor',tcloth='#8a9a7a',tash=(.9,.3,1.1,'#e9e4d8',-1.3),browc='#d8d2c4'),
 VYAS=Actor('vyas','#6b452c','#e0962c','#7a2c1e','#7a2c1e',build='lean',cuff=('#7a4a2c','#c98f2c'),neck=('#7a4a2c','#c98f2c'),torso='sash',tcloth='#c9572c',tash=(.9,.3,1.1,'#8d8478',-1.3),browc='#8d8478'))
@L_
def sp_spear():
    def f(c): c.drawLine(0,-470,0,430,P(INK,1,20)); c.drawLine(0,-470,0,430,P('#8a5a2c',1,12)); [band(c,(-11,y),(11,y),16,RED,GOLD,'bar') for y in(-430,-120,-90,300)]; leather(c,sp([(0,-640,1),(36,-540),(12,-462),(-12,-462),(-36,-540)]),'#e6dfc8',4.5,tex=.5); c.drawLine(0,-620,0,-480,P(INK,.5,3))
    return make(-60,-660,60,450,1.6,f)
PROP['spear']=lambda:(sp_spear(),1.,0)
@L_
def elephant(v=0):
    """war elephant, faces right, feet at y=0, about 760 wide and 700 high"""
    sk,rug,edge=(('#6f7488','#b3201f',GOLD),('#7d7486','#1f6a6c','#ffd25e'),('#665f78','#7a2f87','#f2b233'))[v%3]; dk=mix(sk,'#000000',.22)
    def f(c):
        def foot(x,col): leather(c,sp([(x-56,-300),(x+58,-300),(x+50,-90),(x+60,-4,1),(x-60,-4,1),(x-48,-90)]),col,5,dot=(12,24,3)); [c.drawPath(oval(x-34+i*34,-12,14,11),P('#f0e6cc')) or c.drawPath(oval(x-34+i*34,-12,14,11),P(INK,1,3)) for i in range(3)]; band(c,(x-56,-74),(x+58,-74),20,GOLD,rug,'dots')
        foot(-170,dk); foot(150,dk)
        c.drawPath(sp([(-330,-430),(-372,-330),(-356,-220)],False),P(INK,1,17)); c.drawPath(sp([(-330,-430),(-372,-330),(-356,-220)],False),P(sk,1,10))
        leather(c,sp([(-330,-420),(-240,-570),(-40,-610),(140,-590),(230,-480),(220,-300),(80,-210),(-160,-206),(-310,-270)]),sk,6,dot=(14,26,3.6))
        foot(-244,sk); foot(76,sk)
        q=sp([(-214,-604),(-30,-630),(110,-606),(132,-300,1),(-30,-262),(-232,-304,1)]); leather(c,q,rug,6,dot=(12,20,3.6),deco=lambda c:[c.drawPath(sp([(-260,y),(-40,y+26),(170,y)],False),P(edge,1,12)) for y in(-400,-350)]); rosette(c,-44,-490,70,(edge,rug,HOLE),14); [rosette(c,x,-380,22,(edge,RED),9) for x in(-160,60)]
        for i in range(8): x=-214+i*48; c.drawLine(x,-300+10*math.sin(i),x,-262,P(INK,1,6)); c.drawCircle(x,-252,11,P(edge)); c.drawCircle(x,-252,11,P(INK,1,3))
        leather(c,sp([(318,-470),(392,-440),(430,-330),(420,-190),(452,-108),(502,-116),(500,-70),(436,-52),(376,-104),(362,-230),(330,-318),(276,-330)]),sk,5.5,dot=(11,20,3)); [c.drawPath(sp([(344+i*7,-330+i*34),(384+i*4,-322+i*32),(414+i*2,-340+i*32)],False),P(INK,.45,3)) for i in range(7)]
        leather(c,sp([(170,-590),(250,-650),(340,-610),(386,-500),(364,-390),(296,-300),(200,-320),(150,-440)]),sk,6,dot=(13,24,3.2))
        leather(c,sp([(318,-352),(350,-330),(430,-300),(520,-330,1),(440,-262),(340,-286)]),'#fff3d6',4.5,tex=0); band(c,(356,-326),(366,-282),18,GOLD,RED,'dots')
        leather(c,sp([(196,-560),(120,-600),(30,-520),(44,-380),(120,-300),(190,-360),(214,-470)]),mix(sk,'#ffffff',.12),5.5,dot=(12,20,3)); c.drawPath(sp([(170,-530),(100,-520),(80,-430),(120,-350)],False),P(INK,.35,4))
        leather(c,sp([(236,-652),(330,-618),(376,-520),(318,-470),(262,-540)]),edge,4,dot=(8,14,2.4)); rosette(c,306,-566,30,(RED,edge,HOLE),10); eye(c,318,-438,.95,.95,(.4,0))
    return make(-400,-700,560,20,1.25,f)
@L_
def wheel(r=120):
    def f(c):
        c.drawCircle(0,0,r-9,P(INK,1,30)); c.drawCircle(0,0,r-9,P('#a8642a',1,20)); [hole(c,(r-9)*math.cos(tau*i/20),(r-9)*math.sin(tau*i/20),3.4,False) for i in range(20)]
        for i in range(10): a=tau*i/10; c.drawLine(0,0,(r-20)*math.cos(a),(r-20)*math.sin(a),P(INK,1,13)); c.drawLine(0,0,(r-20)*math.cos(a),(r-20)*math.sin(a),P(GOLD,1,7))
        rosette(c,0,0,34,(RED,GOLD,HOLE),10)
    return make(-r-10,-r-10,r+10,r+10,1.6,f)
@L_
def car():
    """chariot body, faces right, ground at y=0"""
    def f(c):
        c.drawLine(-120,-250,-120,-980,P(INK,1,20)); c.drawLine(-120,-250,-120,-980,P('#a8642a',1,12))
        leather(c,sp([(-120,-980,1),(-330,-940),(-300,-880),(-380,-820,1),(-120,-790,1)]),'#e8842a',5,dot=(11,18,3.2)); rosette(c,-196,-880,30,(GOLD,RED,HOLE),10)
        leather(c,sp([(-230,-250),(-250,-430),(-190,-440),(-150,-330),(120,-330),(210,-470),(262,-440),(250,-280),(190,-170),(-190,-170)]),'#c4281f',6,dot=(13,22,3.6),deco=lambda c:c.drawPath(sp([(-260,-250),(0,-230),(260,-260)],False),P(GOLD,1,22))); [rosette(c,x,-236,28,(GOLD,'#1f6a6c',HOLE),10) for x in(-130,0,130)]
        c.drawLine(200,-200,470,-240,P(INK,1,22)); c.drawLine(200,-200,470,-240,P('#a8642a',1,14))
    return make(-400,-1000,490,-120,1.2,f)
def chariot(c,cm,t,x,y=None,z=0,sc=1.,spin=0.,flip=1):
    y=G0+20 if y is None else y; plane(c,cm,z,x,y,car(),sc*flip,sy=sc)
    for wx in(-110,110): plane(c,cm,z-4,x+wx*sc*flip,y-122*sc,wheel(120),sc,spin*flip)
@L_
def throne(a='#5a2f86',b='#f0c04a'):
    def f(c):
        leather(c,sp([(-210,-40,1),(-230,-640),(-150,-760),(0,-860,1),(150,-760),(230,-640),(210,-40,1)]),b,6,dot=(12,20,3.6)); leather(c,sp([(-160,-60,1),(-176,-600),(-100,-690),(0,-740,1),(100,-690),(176,-600),(160,-60,1)]),a,5,dot=(12,22,3.4)); rosette(c,0,-600,70,(b,RED,HOLE),14); [rosette(c,x,-440,24,(b,RED),9) for x in(-90,90)]
        for x in(-1,1): leather(c,sp([(x*170,-300),(x*280,-320),(x*290,-250),(x*262,-20),(x*200,-20)]),b,5,dot=(10,18,3)); c.drawCircle(x*284,-334,30,P(RED)); c.drawCircle(x*284,-334,30,P(INK,1,5))
        leather(c,rrect(-270,-120,270,-20,12),b,6,dot=(12,20,3.4)); band(c,(-260,-70),(260,-70),34,RED,b,'tri')
    return make(-340,-880,340,40,1.2,f)
def herd(c,cm,t,z0=520,n=5,y=G0+40,x0=0,gap=430,sc=.95,march=1.,hz='#c2482a',a=.22):
    """a wall of elephants coming at us"""
    for r,(z,h) in enumerate(((z0+420,a+.25),(z0,a))):
        for i in range(n): X=x0+(i-(n-1)/2)*gap+(r*gap/2); b=abs(math.sin(t*2.6+i*1.3+r))*12*march; plane(c,cm,z,X,y-b,elephant(i+r),sc*(-1 if (i+r)%2 else 1),1.4*math.sin(t*2.6+i),paint=haze(hz,h),sy=sc)
def jit(t,a=7,f=17): return a*math.sin(t*f*2.1)+a*.5*math.sin(t*f*3.7+1)

# ---- worlds with the new props standing BEHIND the puppets
def mix_world(n,base,behind,front=None):
    f0,rim,mul,g=WORLD[base]
    def f(c,cam,t,f):
        f0(c,cam,t,f)
        if not f: behind(c,cam,t)
        elif front: front(c,cam,t)
    WORLD[n]=(f,rim,mul,g)
mix_world('herd','war',lambda c,cm,t:herd(c,cm,t))
mix_world('herdclose','war',lambda c,cm,t:herd(c,cm,t,z0=180,n=4,sc=1.25,a=.10))
mix_world('sabha','palace',lambda c,cm,t:plane(c,cm,160,0,G0+30,throne(),1.18))
mix_world('sabhaR','palace',lambda c,cm,t:plane(c,cm,160,230,G0+30,throne(),1.0))
mix_world('rath','dusk',lambda c,cm,t:chariot(c,cm,t,0,z=70,sc=1.15,spin=0))
mix_world('nightwar','night',lambda c,cm,t:(army(c,cm,t,[(700,9),(420,8)],y0=G0+60,hz='#1a2050',march=.8),torches(c,cm,t,[(x,-150+30*(i%2),260,150) for i,x in enumerate((-420,-140,160,430))])) )
def drums(c,cm,t): pass
@L_
def broken():
    def f(c):
        c.save(); c.rotate(64); put(c,sp_spear()); c.restore(); c.save(); c.translate(210,30); c.rotate(-72); put(c,sp_sword()); c.restore(); c.save(); c.translate(-230,0); put(c,sp_shield('#8c2a24')); c.restore()
    return make(-700,-420,700,420,1.,f)
def leafrow(c,cm,t,names,y0=-900,t0s=None,gap=170,z=-60):
    for i,n in enumerate(names):
        k=1. if t0s is None else e_back(clamp((t-t0s[i])/.22))
        if k>.02: plane(c,cm,z,0,y0+i*gap,longleaf(n,True) if n else longleaf(' ',True),.62*k,1.2*math.sin(t*1.4+i))

# ================================================================== SMOOTH CUTS + WORD NAMES (Dinesh, 25 Dec). His original puppets and colours stay exactly as they are.
import re as _re, kit as _k, cast as _c, film as _f
# gentle hits: a small pop instead of a flash and a hard shake
_sh=_k.shake; _k.shake=lambda cam,t,t0,a=34.,d=.42,f=17: _sh(cam,t,t0,a*.28,d*.8,9); _k.hit_=lambda t,h:.10*math.exp(-(t-h)/.10) if t>=h else 0.
# short names for his original worlds
for _n,_o in dict(pink='red',mint='green',sky='blue',lilac='violet',sun='gold',camp='war').items(): WORLD[_n]=WORLD[_o]
WORLD['hall']=WORLD['sabha']
WORLD['hallR']=WORLD['sabhaR']
# words instead of numbers: 'c3:million' or 'c1:you#2' (second "you" of block 1)
_m0=_k.moment
def _moment(E,w):
    if isinstance(w,str) and ":" in w and not _re.fullmatch(r'c\d+:[\d.+-]+',w):
        ch,q=w.split(':'); off=0.; m=_re.search(r'([+-][\d.]+)$',q)
        if m: off=float(m[1]); q=q[:m.start()]
        q,_,n=q.partition('#'); hits=[x for x in E.T.w if x['c']==ch and _re.sub(r"[^a-z']",'',x['r'].lower())==q.lower()]; assert len(hits)>=int(n or 1),('word not found',w); return hits[int(n or 1)-1]['t0']+off
    return _m0(E,w)
_k.moment=_moment
# ---- transitions: every cut melts, slides or opens like a flower
def _mixp(a,b,q):
    o=dict(b)
    for k in set(a)|set(b):
        x,y=a.get(k),b.get(k)
        if isinstance(x,(int,float)) and isinstance(y,(int,float)): o[k]=lerp(x,y,q)
        elif k=='vig' and x and y: o[k]=tuple(lerp(m,n,q) if isinstance(n,(int,float)) else (n if q>.5 else m) for m,n in zip(x,y))
    o['mb']=(0,0); o['flash']=0; return o
def _layer(f,t,a,b):
    su=S.Surface.MakeRasterN32Premul(W,H); c=su.getCanvas(); c.clear(rgb('#000000')); p=dict(f(c,Cam(W,H),t,t-a,min(1.,(t-a)/(b-a))) or {}); return su.makeImageSnapshot(),p
def smooth(E,TR=.40,kinds=('melt','left','flower','melt','up','melt','right','flower')):
    S0=[(a-(.16 if i else 0),b,f) for i,(a,b,f) in enumerate(E.SHOTS)]; S0=[(a,(S0[i+1][0] if i+1<len(S0) else E.D+1),f) for i,(a,b,f) in enumerate(S0)]; out=[S0[0]]
    for i in range(1,len(S0)):
        a,b,f=S0[i]; pa,pb,pf=S0[i-1]; tr=min(TR,(b-a)*.6); kd=kinds[(i-1)%len(kinds)]
        def w(c,cam,t,lt,u,a=a,b=b,f=f,pa=pa,pb=pb,pf=pf,tr=tr,kd=kd):
            if lt>=tr: return f(c,cam,t,lt,u)
            q=e_io(clamp(lt/tr)); A_,p0=_layer(pf,t,pa,pb); B_,p1=_layer(f,t,a,b); R=S.Rect.MakeWH(W,H)
            def dr(im,dx=0,dy=0,z=1.,al=1.): c.save(); c.translate(W/2+dx,H/2+dy); c.scale(z,z); c.translate(-W/2,-H/2); c.drawImage(im,0,0,SAMP,S.Paint(Alphaf=al)); c.restore()
            if kd=='melt': dr(A_,z=1+.10*q); dr(B_,z=1.08-.08*q,al=q)
            elif kd in('left','right'): s=-1 if kd=='left' else 1; dr(A_,dx=s*W*q); dr(B_,dx=-s*W*(1-q))
            elif kd=='up': dr(A_,dy=-H*q); dr(B_,dy=H*(1-q))
            else:
                dr(A_,z=1+.06*q); r=30+1230*q; fl=S.Path(); n=14
                for k in range(n): an=tau*k/n+q*.5; fl=join(fl,circ(W/2+r*.86*math.cos(an),H*.47+r*.86*math.sin(an),r*.24)) if k else join(circ(W/2,H*.47,r*.90),circ(W/2+r*.86*math.cos(an),H*.47+r*.86*math.sin(an),r*.24))
                c.save(); c.clipPath(fl,S.ClipOp.kIntersect,True); dr(B_); c.restore(); c.drawPath(fl,P(INK,1-q*.6,26)); c.drawPath(fl,P('#ffd25e',1,16))
            return _mixp(p0,p1,q)
        out.append((a,b,w))
    E.SHOTS=out
