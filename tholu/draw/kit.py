"""THE KIT: a new Short from ready pieces. An episode is one small file: see episodes/ep02/shots.py for a full example.

from kit import *
E=Episode(__file__)                                   # reads timeline.json made by voice.py
E.use(12,'c2:0','c2:7',swap={'KAAL':RAVANA})          # library shot no. 12 (see CATALOGUE.jpg) stretched over these words
E.new('c3:0','c3:6','cave',[A('RAM',-230,'stand point@c3:2'),A('HANUMAN',260,'stand pray@c3:4',face='left')],cam='push',fx='halo')
E.tag('RAVANA','c2:1','c2:3')                         # leather name plate
E.go()                                                # then: python shots.py stills|sheet|film

Moments are 'chunk:word' (c2:7 = eighth word of chunk 2) or plain seconds."""
import sys,os,json; HERE_K=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE_K)
import film_short as FS; from film_short import *; import cast2; from cast2 import *; import film_long as FL
from film_long import snow,wave,lhills,sleepmount,longleaf,wideground
W,H,FPS=1080,1920,30; OLD=list(FS.SHOTS); OT=FS.T; ACTORS={k:v for k,v in {**vars(cast2),**vars(FS)}.items() if isinstance(v,Actor)}
SKYDAY=sky(('#8fd0e0','#cfe8d8','#ffe9b8'),'#fff6d8'); SKYRED=(('#3a0d18','#8c1f22','#d9572c'),'#ffb04a')
# ---------------------------------------------------------------- worlds: f(c,cam,t,front) ; second value = light on the puppets
WORLD={}
def world(n,rim='#ffe7b0',mul=None,**g):
    def d(f): WORLD[n]=(f,rim,mul,g); return f
    return d
def flat(c,cam,col,dots_=True,y=G0): cam.push(c,0); leather(c,rrect(-2600,y,2600,y+2200,4),col,6,dot=(18,34,4) if dots_ else None); c.restore()
@world('heaven','#fff2c0',exp=.97,con=.30,warm=.10,vig=(.5,.45,.92,.72,'#6a1c06'))
def _heaven(c,cam,t,f): f or (devlok(c,cam,t),heaven_floor(c,cam,t,front=False))
@world('cave','#a9bcff',(.88,.86,1.04),exp=1.05,con=.24,warm=-.06,vig=(.5,.45,.92,.74,'#05061a'))
def _cave(c,cam,t,f): cavefront(c,cam,t,.35) if f else (cave(c,cam,t,lit=.35),moonbeam(c,cam,t,.35))
@world('war','#ffd070',exp=1.04,con=.30,warm=.08,vig=(.5,.45,.92,.74,'#1a0408'))
def _war(c,cam,t,f):
    if f: army(c,cam,t,[(-560,5)],y0=G0+330,hz='#5a1420',march=.8); return
    backdrop(c,cam,sky(*SKYRED,seed=4)); x,y=cam.to(0,-420,900); rays(c,x,y,t,24,0,2000,'#ffb04a',.18,.2); plane(c,cam,1500,0,G0+40,lhills(5,'#6a1c24','#34101a'),1.5,paint=haze('#e0602c',.35)); army(c,cam,t,[(900,9),(560,8)],y0=G0+60,hz='#c2482a',march=.6,k0=.1); [plane(c,cam,z,x,G0+90,banner(k),1.25*(1 if x<0 else 1),2*math.sin(t*2+x),paint=haze('#c2482a',.25)) for x,z,k in((-560,420,'#a01f1f'),(560,420,'#7a1a2a'))]; flat(c,cam,'#5a1c22')
def _land(tod):
    def g(c,cam,t,f):
        if not f: runworld(c,cam,t,tod)
    return g
for n_,td,rm,ml,gr in(('day',0.,'#fff2d0',None,dict(exp=.98,con=.26,warm=.06)),('dusk',1.,'#ffb070',(.98,.86,.84),dict(exp=1.02,con=.28,warm=.08)),('night',2.,'#b9c8ff',(.74,.78,1.06),dict(exp=1.08,con=.24,warm=-.12))): world(n_,rm,ml,vig=(.5,.45,.92,.70,'#1a0a10'),**gr)(_land(td))
@world('mathura','#ffd9a0',(.92,.86,.98),exp=1.06,con=.26,warm=.0,vig=(.5,.45,.92,.72,'#0a0418'))
def _math(c,cam,t,f): f or mathura(c,cam,t,0.,False)
@L_
def pillar(): return make(-90,-1500,90,30,.9,lambda c:(leather(c,rrect(-46,-1500,46,0,6),'#b5532c',5,dot=(12,24,3.2)),[band(c,(-60,y),(60,y),34,RED,GOLD,'tri') for y in(-1440,-1100,-330)],leather(c,rrect(-72,-60,72,26,8),'#8c2a24',5,dot=(10,20,3)),[rosette(c,0,y,30,(GOLD,RED,HOLE),12) for y in(-900,-600)]))
@world('palace','#ffe0a0',exp=1.0,con=.28,warm=.08,vig=(.5,.45,.92,.72,'#2a0a08'))
def _palace(c,cam,t,f):
    if f: return
    backdrop(c,cam,sky(('#4a1626','#8c3a2a','#d98a3a'),'#ffd08a',seed=8)); x,y=cam.to(0,-500,900); glow(c,x,y,900,'#ffb45a',.35); plane(c,cam,1100,0,G0+30,heaven_city(),1.1,paint=haze('#c2582c',.45))
    [plane(c,cam,430,x,G0+6,pillar(),1.) for x in(-640,640)]; [plane(c,cam,130,x,G0+20,pillar(),1.) for x in(-900,900)]
    for i in range(5): xx=(i-2)*330; px,py=cam.to(xx,-1010+26*math.sin(t*1.3+i),300); glow(c,px,py,130,'#ffb84a',.4); plane(c,cam,300,xx,-1000+26*math.sin(t*1.3+i),lamp(),.42)
    flat(c,cam,'#7a2c24')
@world('kailash','#ffffff',(.92,.96,1.06),exp=1.0,con=.22,warm=-.10,vig=(.5,.45,.92,.66,'#0a1a3a'))
def _kail(c,cam,t,f):
    if not f:
        backdrop(c,cam,sky(('#1c3f7a','#5a8fc0','#cfe6ee'),'#ffffff',seed=6)); x,y=cam.to(0,-560,1800); glow(c,x,y,900,'#ffffff',.35); [plane(c,cam,z,x,G0+20,snow(v),s,paint=haze('#dcecf6',h)) for z,x,v,s,h in((2400,0,1,2.5,.42),(1300,200,2,1.7,.18))]; flat(c,cam,'#c3d6e6')
    g=rng('snw',int(f))
    for i in range(46 if f else 80): a,b,r,v=g.random(4); px=((a+t*.03*(1+v)+.02*math.sin(t+i))%1)*(W+80)-40; py=((b+t*(.06+.08*r)*(1.8 if f else 1))%1)*H; c.drawCircle(px,py,(2.2+4*r)*(2.4 if f else 1),P('#ffffff',.8 if not f else .5,blur=0 if not f else 5))
@world('forest','#e8ffc0',(.92,.98,.90),exp=1.0,con=.26,warm=.02,vig=(.5,.45,.92,.72,'#0a1408'))
def _forest(c,cam,t,f):
    if f: [plane(c,cam,-520,x,G0+190,soft('bush',9,v),1.5,paint=haze('#0a1a0c',.35)) for x,v in((-520,0),(560,2))]; return
    backdrop(c,cam,sky(('#1f4a44','#4f8a5a','#e8d890'),'#fff0b0',seed=12)); x,y=cam.to(180,-600,1500); rays(c,x,y,t,16,0,2000,'#fff0b0',.16,.05); [plane(c,cam,z,x,G0+20,tree(abs(int(x))%3,'#3f7a44','#6fa04a'),s,paint=haze('#a8c890',min(.6,z/2200))) for z,x,s in((1200,-900,1.6),(1200,-250,1.5),(1250,420,1.7),(1150,1050,1.5),(560,-640,1.45),(600,690,1.5))]; [plane(c,cam,260,x,G0+20,bush(v),1.,paint=haze('#6a9a5a',.12)) for x,v in((-520,0),(480,1))]; flat(c,cam,'#5a6a34')
@world('sea','#cfe0ff',(.80,.86,1.06),exp=1.06,con=.24,warm=-.10,vig=(.5,.45,.95,.72,'#04061a'))
def _sea(c,cam,t,f):
    if f: return
    backdrop(c,cam,sky(FL.SK_N,seed=5)); mx,my=cam.to(0,-760,1700); glow(c,mx,my,520,'#b9c8ff',.5); plane(c,cam,1700,0,-760,moon(230),1.25); [plane(c,cam,z,j*2380+k*t*18,y+10*math.sin(t*.9+z),wave(a,b),1.) for z,y,a,b,k in((1250,60,'#24367a','#6f8cd8',1),(820,170,'#1f2f6e','#5f7cc8',-1),(430,270,'#1a275e','#4f6cb8',1)) for j in(-1,0,1)]; plane(c,cam,60,0,G0+14,wideground('#3a3560'),1.)
@world('cosmos','#fff0c8',(.94,.92,1.06),exp=1.04,con=.26,warm=.02,vig=(.5,.48,.95,.74,'#04051a'))
def _cos(c,cam,t,f):
    if f: return
    backdrop(c,cam,sky(('#070b26','#1a1650','#4a2f6c'),seed=5,holes=170)); x,y=cam.to(0,-330,700); glow(c,x,y,980,'#ffb45a',.34); cam.push(c,700); c.translate(0,-330); c.rotate(t*7); put(c,disc(560)); c.restore(); g=rng('cos')
    for i in range(130): a,b,r,v=g.random(4); u=(t*(.03+.05*v)+b)%1; px,py=cam.to((a-.5)*1900,lerp(G0+60,-1300,u),200); c.drawCircle(px,py,2+4*r**2,P('#ffd98a',.8*ss(0,.1,u)*(1-ss(.8,1,u))))
    flat(c,cam,'#2a2456')
def _rays(a,b,cc,r,fl):
    def g(c,cam,t,f):
        if f: return
        backdrop(c,cam,sky((a,b,cc),r,seed=15)); x,y=cam.to(0,-380,600); rays(c,x,y,t,22,0,2100,r,.30,.16); flat(c,cam,fl)
    return g
for n_,q_,rm in(('red',('#4a0f1a','#a8242a','#e0602c','#ffb04a','#6a1c22'),'#ffd070'),('gold',('#b5601c','#f0a838','#ffe39a','#fff6d0','#a8642a'),'#fff6d8'),('blue',('#0f1f4a','#24468c','#5a8fc8','#b9dcff','#1f2f6a'),'#dfeaff'),('violet',('#241046','#5a2a7a','#a85a9a','#ffc0e8','#3a1c56'),'#ffd0f0'),('green',('#0f3a34','#2f7a5a','#8fc08a','#f0ffc0','#1f4a3a'),'#eaffd0')): world(n_,rm,exp=1.0,con=.28,warm=.02,vig=(.5,.45,.92,.72,'#14060a'))(_rays(*q_))
@world('city','#bcd0ff',(.80,.84,1.06),exp=1.08,con=.24,warm=-.10,vig=(.5,.45,.92,.72,'#05071c'))
def _city(c,cam,t,f):
    if f: return
    backdrop(c,cam,sky(FL.SK_N,seed=5,holes=150)); mx,my=cam.to(300,-900,1500); glow(c,mx,my,330,'#b9c8ff',.5); plane(c,cam,1500,300,-900,moon(200),1.1)
    for z,x,s,sd in((1200,-820,.9,1),(1150,720,.8,2),(700,-430,1.05,3),(640,500,1.0,4)): plane(c,cam,z,x,G0-470*s+230,tower(),s,paint=haze('#1a2157',.30+z/3400,(.70,.74,1.))); FL.windows(c,cam,t,z,x,s,sd,.45)
    flat(c,cam,'#1c2247')
@world('room','#a9dcff',(.80,.86,1.08),exp=1.10,con=.24,warm=-.06,vig=(.5,.45,.92,.72,'#05071c'))
def _room(c,cam,t,f):
    if f: return
    c.drawRect(S.Rect.MakeWH(W,H),P('#141d44')); plane(c,cam,420,0,60,room(),1.5,paint=haze('#141d44',.2,(.72,.78,1.))); fan(c,cam,t,0,-1010,200); flat(c,cam,'#2a2f5e')
# ---------------------------------------------------------------- poses, props, camera
PO=dict(stand={},calm=dict(eye=.84,mood=1.2),talk=dict(ua1=42,fa1=72,hand1='palm',head=-2),tell=dict(ua1=70,fa1=40,hand1='open',ua2=-30,fa2=40,lean=3),point=dict(ua1=88,fa1=4,hand1='point',lean=6,brow=.7,head=2),up=dict(ua1=150,fa1=14,hand1='point',head=-9,look=(.4,-.9)),pray=dict(ua1=48,fa1=92,hand1='palm',ha1=10,ua2=42,fa2=92,hand2='palm',head=7,eye=.7,mood=1.),bow=dict(ua1=48,fa1=92,hand1='palm',ha1=10,ua2=42,fa2=92,hand2='palm',lean=26,head=12,eye=.4),
 bless=dict(ua1=62,fa1=74,hand1='palm',ha1=6,ua2=-12,fa2=16,mood=1.6,eye=.9),fist=dict(ua1=-26,fa1=84,hand1='fist',ua2=30,fa2=80,hand2='fist',lean=5,brow=1.3,mood=-1.2,th1=20,th2=-20),arms=dict(ua1=142,fa1=26,hand1='open',ua2=-134,fa2=-30,hand2='open',head=-12,mouth=.5,lean=-5),shock=dict(ua1=74,fa1=78,hand1='open',ua2=-62,fa2=-70,hand2='open',lean=-9,head=-8,eye=1.12,mouth=.85,brow=-1.3),
 laugh=dict(ua1=18,fa1=112,hand1='open',ua2=-24,fa2=60,lean=-11,head=-14,mouth=1.,mood=1.6,eye=.45),sad=dict(ua1=6,fa1=10,ua2=-2,fa2=8,lean=9,head=17,eye=.5,mood=-1.6,brow=-1.1,look=(.2,.8)),think=dict(ua1=34,fa1=128,hand1='fist',ua2=24,fa2=72,hand2='open',head=9,brow=.4,look=(.5,.5)),tired=dict(ua1=4,fa1=8,ua2=0,fa2=6,lean=13,head=14,eye=.32,bags=1.,mouth=.2,mood=-.6),
 weapon=dict(ua1=58,fa1=36,hand1='fist',ua2=-20,fa2=30,lean=3,brow=.8),raise_=dict(ua1=152,fa1=18,hand1='fist',lean=-4,head=-6,mouth=.8,brow=1.2,mood=-1.),aim=dict(ua1=88,fa1=2,hand1='fist',ua2=64,fa2=-128,hand2='fist',lean=-3,brow=1.,look=(.9,0),th1=24,th2=-24),sleepy=dict(eye=.05,head=16,lean=4,mood=.4),back=dict(hf=-1.,head=-3),kneel=dict(th1=84,sh1=-92,th2=-4,sh2=-86,ua1=48,fa1=92,hand1='palm',ua2=42,fa2=92,hand2='palm',head=8),
 sit=dict(ua1=30,fa1=40,hand1='open',ua2=20,fa2=40,th1=86,sh1=-84,th2=80,sh2=-82,lean=3))
DROP=dict(kneel=150,sit=170)
PROP=dict(sword=lambda:(sp_sword(),1.05,None),bow=lambda:(sp_bow(),1.05,0),trident=lambda:(sp_trishul(),.92,0),mace=lambda:(sp_gada(),1.,0),stick=lambda:(sp_stick(),1.1,None))
def moment(E,w):
    if isinstance(w,(int,float)): return float(w)
    c_,i=w.split(':'); e=0.
    if '+' in i: i,e=i.split('+'); 
    elif '-' in i: i,e=i.split('-'); e=-float(e)
    return E.T.at(c_,int(i))+float(e)
def step(E,words,k=.78,v0=1.,d=.16):
    """a size that drops by k on every one of these words, with a small bounce: sc=step(E,['c4:9','c4:10'])"""
    ts=[E.t(w) for w in words]
    def f(t):
        v=v0
        for a in ts: v*=lerp(1.,k,e_back(clamp((t-a)/d))) if t>a else 1.
        return v
    return f
def go(E,*keys):
    """a moving position or size: x=go(E,('c9:7',-200),('c9:9',400))"""
    ks=[(E.t(w),v) for w,v in keys]; return lambda t:kf(t,ks,'io')
@L_
def cow():
    def f(c):
        for x in(-96,-58,70,108): leather(c,sp([(x-15,30,1),(x+15,30,1),(x+11,150,1),(x-13,150,1)]),'#e9dcc0' if x in(-58,70) else '#cbb894',3.6,dot=(6,14,2))
        leather(c,sp([(-150,-60),(-60,-84),(60,-78),(140,-96),(160,-30),(140,44),(40,60),(-90,56),(-150,30)]),'#f0e6d0',4.6,dot=(9,16,2.6)); leather(c,sp([(130,-90),(168,-140),(222,-136),(262,-96),(250,-70),(196,-66),(150,-40)]),'#f0e6d0',4.2,dot=(7,14,2.2)); [c.drawPath(sp([(176,-138),(168+k*14,-186),(196+k*20,-206)],False),P(INK,1,13)) or c.drawPath(sp([(176,-138),(168+k*14,-186),(196+k*20,-206)],False),P(GOLD,1,7)) for k in(0,1)]
        eye(c,206,-112,.42,.9,(.3,0)); band(c,(120,-86),(150,-20),16,RED,GOLD,'dots'); leather(c,sp([(-70,-84),(30,-82),(44,-14),(-84,-14)]),VERM,3.6,dot=(7,13,2.2)); c.drawPath(sp([(-150,-50),(-190,0),(-176,70)],False),P(INK,1,9)); leather(c,sp([(-184,60),(-166,62),(-164,100,1),(-190,98,1)]),'#3a2416',3,tex=0)
    return make(-210,-220,280,160,1.6,f)
def bigclock(c,x,y,r,t,spd=9.,hour=None):
    with at(c,x,y,0,r/150.):
        put(c,disc(150)); c.drawCircle(0,0,112,P('#fff3d6')); c.drawCircle(0,0,112,P(INK,1,6)); [c.drawLine(96*math.sin(tau*i/12),-96*math.cos(tau*i/12),(74 if i%3==0 else 84)*math.sin(tau*i/12),-(74 if i%3==0 else 84)*math.cos(tau*i/12),P(INK,1,7 if i%3==0 else 4)) for i in range(12)]
        for L,w,a in((52,11,t*spd*30/12),(86,7,t*spd*30)): c.drawLine(0,0,L*math.sin(math.radians(a)),-L*math.cos(math.radians(a)),P(RED,1,w))
        c.drawCircle(0,0,11,P(GOLD)); c.drawCircle(0,0,11,P(INK,1,3))
def verse(c,cam,lines,y=-820,z=-40,sway=0.):
    for i,l in enumerate(lines): plane(c,cam,z-10*i,0,y+i*176,FS.leaf(i,l,0),1.,1.2*math.sin(sway*1.3+i))
def A(who,x=0,do='stand',face='right',y=0,sc=1.,z=0,prop=None,talk=False,run_=None,burn=None,rim=None,fade=None,walk=0,**kw): return dict(who=who,x=x,do=do,face=face,y=y,sc=sc,z=z,prop=prop,talk=talk,run=run_,burn=burn,rim=rim,fade=fade,walk=walk,kw=kw)
CAMS=dict(still=((0,0,1.),(0,0,1.03)),push=((0,0,1.),(0,-30,1.17)),pull=((0,-30,1.22),(0,0,1.)),left=((110,0,1.06),(-110,0,1.08)),right=((-110,0,1.08),(110,0,1.06)),rise=((0,190,1.08),(0,-90,1.04)),fall=((0,-260,1.06),(0,20,1.06)),swing=((-150,60,1.14),(90,-40,1.02)))
SIZE=dict(wide=(.66,-300),full=(.94,-230),mid=(1.34,-420),near=(1.75,-520))
class Episode:
    W,H,FPS=W,H,FPS
    def __init__(s,file): s.dir=os.path.dirname(os.path.abspath(file)); s.T=Words(s.dir+'/timeline.json'); s.D=s.T.dur; s.SHOTS=[]; s.TAGS=[]; s.CUES=[]; s.caps=Caps(s.T,1500,size=76,maxw=900)
    def t(s,w): return moment(s,w)
    def _add(s,a,b,f,**cue): s.SHOTS.append((a,b,f)); s.CUES.append(dict(a=a,b=b,**cue))
    def tag(s,txt,a,b,y=1210,size=92,col='#8c1f22',sub=None,x=540): s.TAGS.append((s.t(a)-.05,s.t(b)-.05,txt,x,y,min(size,int(size*930/max(1,width(txt,'YatraOne-Regular.ttf',size)+size*1.5))),col,sub))
    def use(s,n,a,b,swap=None,hit=None,at=None,mood='gold',mirror=False):
        """library shot n between two moments. hit='c2:3' puts the shot's own peak (at, seconds from its start) on that word"""
        a,b=s.t(a)-.08,s.t(b)-.08; o0,o1,f=OLD[n-1]; sw={k:(ACTORS[v] if isinstance(v,str) else v) for k,v in (swap or {}).items()}; h=s.t(hit) if hit else None; pk=o0+(at if at is not None else (o1-o0)*.5)
        X=[a,h,b] if h and a<h<b else [a,b]; Y=[o0+.004,pk,o1-.004] if len(X)==3 else [o0+.004,o1-.004]
        def d(c,cam,t,lt,u):
            old={k:getattr(FS,k) for k in sw}; tk=OT.talk; FS.__dict__.update(sw); OT.talk=lambda q:s.T.talk(t)
            try:
                if mirror: c.translate(W,0); c.scale(-1,1)
                q=float(np.interp(t,X,Y)); return f(c,cam,q,q-o0,(q-o0)/(o1-o0))
            finally: FS.__dict__.update(old); OT.talk=tk
        s._add(a,b,d,mood=mood,hit=h,n=n)
    def new(s,a,b,where,who=(),cam='push',size='full',fx='',hit=None,mood=None,look=0,grade=None,draw=None,over=None):
        """a fresh shot: a world, puppets with pose changes on words, a camera move, effects and an optional hit"""
        a,b=s.t(a)-.08,s.t(b)-.08; fn,rim,mul,g=WORLD[where]; hs=[s.t(h) for h in ([hit] if isinstance(hit,(str,float)) else hit or [])]; (x0,y0,z0),(x1,y1,z1)=CAMS[cam]; zz,yy=SIZE[size]; fxs=fx.split(); K=[]
        for q in who:
            ks=[]; pv=None
            for it in q['do'].split():
                nm,_,w=it.partition('@'); w=w.rstrip('!'); po=dict(PO[nm]); 
                if pv is None: ks=[(a-1,po)]
                else: tt=s.t(w); ks+=[(tt-.12,pv),(tt+.16,po,'back')]
                pv={**Actor.BASE,**po}; po['_d']=DROP.get(nm,0)
                if len(ks)==1: ks[0][1].update(_d=DROP.get(nm,0))
            K.append(ks)
        sd=len(s.SHOTS)
        def d(c,cm,t,lt,u):
            e=e_out(clamp(lt/max(.6,(b-a)*.9)))*.75+u*.25; cm.zoom=zz*lerp(z0,z1,e); cm.x=look+lerp(x0,x1,e); cm.y=yy+lerp(y0,y1,e); hand_cam(cm,t,.8,sd); G=dict(bloom=.62,exp=1.,con=.26,warm=0.,vig=(.5,.45,.92,.70,'#10060a')); G.update(g); G.update(grade or {}); G['exp']+=.03*fbm(t*7,sd); fl=0.
            for h in hs:
                shake(cm,t,h,30); fl=max(fl,hit_(t,h)); cm.zoom*=1+.07*math.exp(-max(0,t-h)/.12)*(t>=h)
            fn(c,cm,t,0)
            if 'rays' in fxs: x,y=cm.to(0,-420,500); rays(c,x,y,t,22,0,2000,rim,.22,.15)
            if 'gold' in fxs: goldrain(c,cm,t,front=False,num=90)
            if 'bolt' in fxs:
                for h in (hs or [a+.3]): bolt(c,W*.7,-20,W*.45,H*.55,t-h,sd,clamp(1-(t-h)/.35)) if h<=t<h+.35 else None
            for i,(q,ks) in enumerate(zip(who,K)):
                Z=ACTORS[q['who']]; p=pose(t,ks); dy=p.pop('_d',0) or 0; p=alive(p,t,sd+i,1.2); fc=1 if q['face']=='right' else -1; X=q['x'](t) if callable(q['x']) else q['x']; SC=q['sc'](t) if callable(q['sc']) else q['sc']; Y=G0-(292-12)*(SC if q['z']==0 else 1)+q['y']+dy*SC+(40 if q['who']=='RAVANA' else 0)
                if q['run']: r_,bb=run(t+i*.13,q['run'],1.); r_.update(wind=-.8,lean=12); p.update(r_); Y-=bb*.8; X+=fc*(u-.5)*0
                if q['walk']: st=math.sin(tau*.9*t+i); p.update(th1=20*st+3,th2=-20*st+3,sh1=-8-18*max(0,-st),sh2=-8-18*max(0,st),wind=-.25); X+=fc*q['walk']*lt; Y-=6*abs(st)
                if q['talk']: p['mouth']=max(p['mouth'],clamp(s.T.talk(t)*1.1))
                p.update({k:v for k,v in q['kw'].items()}); p['t']=t
                if q['who']=='RAVANA': p['head']*=.25; p['lean']*=.6
                if q['prop']:
                    spr,ps,up=PROP[q['prop']](); 
                    if up is None: p['prop1']=lambda c,spr=spr,ps=ps:at_draw(c,spr,0,14,180,ps)
                    else: hold(p,1,spr,ps)
                    p['hand1']='fist'
                al=1. if not q['fade'] else (ss(0,.5,lt) if q['fade']=='in' else 1-ss(b-a-.6,b-a-.1,lt)); bn=None
                if q['burn']: tb=s.t(q['burn']); bn=(clamp((t-tb)/1.1),sd,c,'fire') if t>tb else None
                p['flip']=fc
                if 'halo' in fxs and i==0: halo(c,cm,t,X,Y-400*Z.scale*SC,240*SC,90)
                if bn is None or bn[0]<1: shot_actor(c,cm,q['z'],Z,X,Y,SC,rim=(q['rim'] or rim,1.,.3*fc,-1),mul=mul,sh=.4,alpha=al,burn=bn,p=p)
            fn(c,cm,t,1)
            if draw: draw(c,cm,t,lt,u)
            if 'gold' in fxs: goldrain(c,cm,t,back=False,num=90)
            if 'embers' in fxs: embers(c,W,H,t,60,sd)
            if 'dust' in fxs: motes(c,W,H,t,50,sd)
            if 'leaves' in fxs: leaves(c,cm,t,26)
            for h in hs:
                if 'impact' in fxs and h<=t<h+.7: impact(c,W*.5,H*.42,(t-h)/.7,620,seed=sd)
                if 'smoke' in fxs and h<=t<h+.9: puff(c,W*.5,H*.66,(t-h)/.9,260,DUST,12,sd)
            G['flash']=max(fl,.9*math.exp(-lt/.05) if 'flash' in fxs else 0); G['mb']=(whip(t,a if 'whip' in fxs else None,None),0) if 'whip' in fxs else (0,0); return G
        s._add(a,b,d,mood=mood or where,hit=hs[0] if hs else None,n=0)
    def overlay(s,c,t,sh,p):
        for a,b,txt,x,y,z,col,sub in s.TAGS:
            if a<=t<b: tag(c,txt,x,y,z,col,GOLD,clamp((t-a)/.22),sub=sub)
        s.caps.draw(c,W,t)
    def go(s):
        s.SHOTS=[(0. if i==0 else a,(s.SHOTS[i+1][0] if i+1<len(s.SHOTS) else s.D+1),f) for i,(a,b,f) in enumerate(s.SHOTS)]; json.dump([{k:v for k,v in q.items()} for q in s.CUES],open(s.dir+'/cues.json','w')); av=sys.argv[1:]
        if not av: print(len(s.SHOTS),'shots,',round(s.D,1),'s. python shots.py sheet | stills 1.2 5 | film'); return
        if av[0]=='sheet': sys.argv=['x','stills',s.dir+'/sheet.jpg']+[f'{(a+min(b,s.D))/2:.2f}' for a,b,_ in s.SHOTS]; main(s); return
        if av[0]=='stills': sys.argv=['x','stills',s.dir+'/stills.jpg']+av[1:]; main(s); return
        if av[0]=='film': J=av[av.index('--jobs')+1] if '--jobs' in av else str(max(2,(os.cpu_count() or 4)-3)); sys.argv=['x','render',s.dir+'/silent.mp4','--jobs',J,'--part','4','--crf','18']; main(s)
def hit_(t,h): return .55*math.exp(-(t-h)/.06) if t>=h else 0.
