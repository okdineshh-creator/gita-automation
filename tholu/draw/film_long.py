"""THE LONG VIDEO: 16:9, 24 fps, slow and dark. Every scene is a seamless loop cut into one-second pieces,
so forty minutes cost the drawing of about ten. python film_long.py stills out.jpg | loops [--jobs n] | assemble"""
from worlds import *
W,H,FPS,P_=1920,1080,24,24.; HERE_=os.path.dirname(os.path.abspath(__file__)); SC={}
import film_short as FS   # the ready pieces of the Short: wheel, tower, swing, archway, jaw mountain, halo ...
from film_short import bigwheel,tower,swing,archway,jawmount,ridgeline,ridge_y,halo,leaves,sitking,at_draw,tinyhut,SKW,SKG2
def scene(n):
    def d(f): SC[n]=f; return f
    return d
w_=lambda t,k,ph=0.: math.sin(tau*k*t/P_+ph)          # anything built from this closes the loop by itself
def drift(cam,t,a=1.): cam.x+=26*a*w_(t,1); cam.y+=9*a*w_(t,1,1.3); cam.roll+=.35*a*w_(t,1,.6)
def calm(p,t,s=0): q=dict(p); q['lean']+=.9*w_(t,3,s); q['head']+=1.5*w_(t,3,s+.8); q['ua1']+=2*w_(t,2,s+.3); q['ua2']+=2*w_(t,2,s+1.9); q['sway']+=.25*w_(t,4,s); q['t']=t; q['wind']=q['wind']+.05*w_(t,3,s); b=(t+s*2.1)%6.; k=1-max(0,1-abs(b-.13)/.12); q['eye']*=k if q['eye']>.4 else 1; return q
def lstars(c,cam,t,n=150,seed=0,a=.8,y1=.7):
    g=rng('ls',seed,n)
    for i in range(n): x,y,r,ph=g.random(4); px,py=(x*1.1-.05)*cam.W-cam.x*.06,y*y1*cam.H-cam.y*.05; tw=.5+.5*w_(t,2+int(ph*6),ph*30); s=1.+2.4*r**3; c.drawCircle(px,py,s*3.2,P('#ffe9b0',.16*tw*a,blend='Plus')); c.drawCircle(px,py,s,P('#fff6da',(.35+.65*tw)*a))
def lmotes(c,t,n=36,seed=0,col='#cfdcff',a=.45):
    g=rng('lm',seed,n)
    for i in range(n): x,y,r,ph,v=g.random(5); px=(x*W+60*w_(t,1+int(v*3),ph*9)); py=(y*H-t/P_*H*(1+int(v*2))*.5)%H if False else y*H+40*w_(t,1+int(ph*2),v*9); s=1.6+5*r*r; c.drawCircle(px,py,s,P(col,a*(.25+.75*(.5+.5*w_(t,3+int(ph*4),ph*20)))*(1 if s<4 else .35),blur=0 if s<4 else 3,blend='Plus'))
SK_N=('#060a22','#101a4a','#27306e','#4a3f78')
@scene('night')
def night(c,cam,t,off=1.):
    cam.zoom=.62; cam.y=-520; drift(cam,t); backdrop(c,cam,sky(SK_N,seed=5)); lstars(c,cam,t); mx,my=cam.to(760,-1050,1500); glow(c,mx,my,380,'#b9c8ff',.55); plane(c,cam,1500,760,-1050,moon(230),1.15)
    for i,(z,x,s) in enumerate(((1200,-1750,.78),(1150,-980,.70),(1250,1650,.82),(1180,900,.64),(700,-1500,1.0),(660,1420,.94),(620,-420,.72))): plane(c,cam,z,x,G0-470*s+230,tower(),s,paint=haze('#1a2157',.30+z/3400,(.70,.74,1.)))
    windows(c,cam,t,620,-420,.72,1,off); windows(c,cam,t,700,-1500,1.,2,off); windows(c,cam,t,660,1420,.94,3,off); plane(c,cam,120,470,G0-430,tower(),1.05,paint=haze('#0c1030',.10,(.82,.85,1.))); windows(c,cam,t,120,470,1.05,4,off,True)
    return dict(bloom=.8,exp=.98,con=.24,warm=-.14,vig=(.5,.46,.95,.72,'#04061a'))
def windows(c,cam,t,z,x0,s,seed,off,last=False):
    """off 1..0: how many lights are still on; one stays"""
    g=rng('win',seed); y0=G0-470*s+230 if z>200 else G0-430; k=cam.k(z)
    for j in range(7):
        for i in range(4):
            r,q,ph=g.random(3); on=r<.10+.75*(1-off) or (last and (i,j)==(1,2)); on=on or (off<1 and r<off_level(off)); px,py=cam.to(x0+s*(-240+i*160),y0+s*(-1120+j*190),z); a,b=46*k*s,58*k*s; R=S.Rect.MakeLTRB(px-a,py-b*.2,px+a,py+b*2); warm=q>.35 
            c.drawRect(R,P('#0a0f2a'))
            if on: f=.88+.12*w_(t,5+int(ph*5),ph*20); c.drawRect(R,P('#ffffff',f,shader=lin((px,py),(px,py+b*2),['#fff0b8' if warm else '#cfe8ff','#f0a03c' if warm else '#5aa0e8']))); glow(c,px,py+b,a*3.2,'#ffb84a' if warm else '#7fc4ff',.26*f)
            c.drawRect(R,P(INK,1,4.4*k*s)); c.drawLine(px,py-b*.2,px,py+b*2,P(INK,1,3.4*k*s))
def off_level(o): return 0.
@scene('open')
def open_(c,cam,t):
    """the city goes to sleep, window by window (plays once)"""
    r=night(c,cam,t,1-(1-ss(2.,P_-3.,t))*.9); return r
@L_
def lhills(v,a,b,w=6760,h=560,k=.62):
    """wide hills with room above for the tips; the two ends match, so copies placed w apart show no seam"""
    g=rng('lhill',v); R=[[(g.random(),g.random(),g.uniform(-.1,.1)) for i in range(round((9+row*2)*w/2600))] for row in range(3)]
    def f(c):
        for row in range(3):
            y0=70+row*120; n=len(R[row]); m=w/n; col=mix(a,b,row/2)
            for o in(-1,0,1):
                for i,(p,q_,u) in enumerate(R[row]):
                    x=(i+.5+(row%2)*.5)*m-w/2+o*w; r=m*(.62+.18*p); hh=r*(1.05+.5*q_)*(1.25-row*.2)
                    if abs(x)>w/2+r+20: continue
                    q=sp([(x-r,y0+420,1),(x-r*.95,y0+60),(x-r*.6,y0-hh*.55),(x+u*r,y0-hh),(x+r*.6,y0-hh*.55),(x+r*.95,y0+60),(x+r,y0+420,1)]); leather(c,q,col,4,dot=(12,22,2.6),shade=.45)
                    for s_ in(.72,.5): c.drawPath(sp([(x-r*s_,y0+40),(x-r*s_*.7,y0-hh*.5*s_),(x,y0-hh*s_),(x+r*s_*.7,y0-hh*.5*s_),(x+r*s_,y0+40)],False),P(INK,.4,3))
    return make(-w/2,-460,w/2,h,k,f)
@scene('wheel')
def wheel(c,cam,t):
    """he stands guard while the wheel of days turns once per loop"""
    cam.zoom=.70; cam.y=-190; drift(cam,t,.8); ang=360*t/P_; nt=.5-.5*math.cos(math.radians(ang)); sky2(c,cam,sky(('#2c1a4c','#74327a','#cc5c60','#f7b566'),'#ffd9a0',seed=8),sky(SK_N,seed=5),nt); lstars(c,cam,t,110,2,.9*nt); M=mul3((.92,.88,.90),(.45,.5,.85),nt)
    cam.push(c,760); c.translate(0,-300); c.save(); c.rotate(ang/1.); put(c,bigwheel(),haze('#5a3a6a',.22,M)); c.restore()
    for a0,s in((0,disc(170,('#fff2c4','#ffd25e','#f09a2c'))),(180,moon(165))): a=math.radians(ang+a0-90); x,y=math.cos(a)*1050,math.sin(a)*780; glow(c,x,y,460,'#ffcf70' if a0==0 else '#b9c8ff',.45); c.save(); c.translate(x,y); put(c,s); c.restore()
    c.restore()
    plane(c,cam,900,0,G0+70,lhills(2,'#5a3a4a','#2f1f36',5200),1.2,paint=haze('#7a3a62',.28,M))
    plane(c,cam,60,0,G0+16,wideground('#6a3a3a'),1.,paint=haze('#000000',0,M)); p=calm(dict({**Actor.BASE,'ua1':34,'fa1':62,'hand1':'fist','ua2':-14,'fa2':24,'hand2':'fist','lean':3,'head':0,'mood':-.3,'brow':.3,'eye':.9,'look':(.7,-.1),'wind':-.18}),t,1); p['prop1']=lambda c:at_draw(c,sp_sword(),0,14,180-34-62+178,1.1)
    shot_actor(c,cam,0,KING,0,-30,1.,rim=(mix('#ffe0a0','#cfd9ff',nt),1.,0,-1),mul=M,sh=.35,p=p,pad=(700,1150,760,640)); return dict(bloom=.7,exp=.98,con=.24,warm=lerp(.02,-.14,nt),vig=(.5,.45,.95,.74,'#0a0618'))
@L_
def wideground(col):
    def f(c): leather(c,sp([(-2600,0,1),(-1500,-10),(-500,2),(500,-10),(1500,4),(2600,-6,1),(2600,1300,1),(-2600,1300,1)]),col,5,dot=(16,30,3.2),deco=lambda c:[c.drawPath(sp([(x,y),(x+60,y-14),(x+150,y+4)],False),P(INK,.42,5)) for y in range(60,1300,64) for x in range(-2550+(y//64%2)*110,2560,240)])
    return make(-2610,-30,2610,1300,.45,f)
@scene('home')
def home(c,cam,t):
    cam.zoom=.80; cam.y=-190; drift(cam,t); c.clear(rgb('#12141c')); M=(.60,.64,.76); plane(c,cam,1300,0,-60,sky(SKG2[0],seed=3),2.3,paint=haze('#181b26',.45))
    for z,xs,s in((900,(-3400,0,3400),1.9),(420,(-2900,0,2900),1.62)): [plane(c,cam,z,x,G0+60,archway(),s,paint=haze('#6a7288',.26*(z/900),M)) for x in xs]
    plane(c,cam,60,0,G0+16,wideground('#454858'),1.); x,y=cam.to(520,-1500,500); beam(c,x,y,16,2300*cam.zoom,50,520,'#cfdcff',.20); a=9*w_(t,5); cam.push(c,120); c.translate(0,-820); c.rotate(a); c.translate(0,1100); put(c,swing(),haze('#7a828e',.06,(.80,.83,.92))); c.restore(); lmotes(c,t,40,4,'#dfe8ff',.45); lleaves(c,cam,t,16)
    return dict(bloom=.55,exp=1.0,con=.20,warm=-.12,vig=(.5,.45,.92,.80,'#06070e'))
def lleaves(c,cam,t,n):
    g=rng('leafL')
    for i in range(n):
        a,b,z_,r_,q=g.random(5); z=-300+700*z_; k=1+int(r_*2); X=((a+k*t/P_)%1.-.5)*3400; Y=lerp(-420,G0-20,b)+60*w_(t,3,q*9); px,py=cam.to(X,Y,z); kk=cam.k(z)
        with at(c,px,py,360*w_(t,2,q*6)*.4+q*360,kk,kk*(.35+.65*abs(w_(t,3,q*5)))): o=sp([(0,-26,1),(13,0),(0,26,1),(-13,0)]); c.drawPath(o,P(('#8a6a3a','#a8803f','#6a5a3a')[i%3])); c.drawPath(o,P(INK,1,3)); c.drawLine(0,-20,0,20,P(INK,.7,2))
@scene('lamp')
def lamp_(c,cam,t):
    cam.zoom=.86; cam.y=-20; cam.x=40; drift(cam,t,.6); f=1+.07*w_(t,31,.4)+.05*w_(t,47,1.2)+.04*w_(t,19); c.clear(rgb('#07060b')); x,y=cam.to(270,150,-40); glow(c,x,y,1250*f,'#ff9a3c',.34); glow(c,x,y,420*f,'#ffd98a',.50); plane(c,cam,60,0,G0+16,wideground('#5a3430'),1.,paint=haze('#000000',0,(.72,)*3))
    p=calm(dict({**Actor.BASE,'ua1':44,'fa1':50,'ua2':16,'fa2':60,'lean':16,'head':11,'eye':.30,'brow':-.7,'mood':-.5,'bags':1.,'th1':84,'sh1':-96,'th2':70,'sh2':-104,'look':(.8,.3)}),t,1); shot_actor(c,cam,0,KINGOLD,-110,250,1.,rim=('#ffc46a',1.,1,-.35),mul=(.86*f,.74*f,.66*f),sh=.4,p=p); plane(c,cam,-40,270,G0-60,lamp(),1.25,paint=haze('#000000',0,(.95,)*3)); fx,fy=cam.to(352,G0-86,-40); lflame(c,fx,fy,150*cam.zoom*f,64*cam.zoom,t); lmotes(c,t,26,6,'#ffcf8a',.4)
    return dict(bloom=.85,exp=1.0,con=.24,warm=.04,vig=(.52,.55,.90,.85,'#040308'))
def lflame(c,x,y,h,w,t,pal=('#b3201f','#ee6a1e','#ffc23c','#fff3b8')):
    for i,col in enumerate(pal): k=1-.23*i; H_,W_=h*k*(1+.06*w_(t,23,i)),w*k; s1,s2,s3=(w_(t,(13,17,29)[j],i*.7+j)*W_*.16 for j in range(3)); q=sp([(x-W_*.5,y-H_*.06),(x-W_*.46+s1*.3,y-H_*.34),(x-W_*.20+s2*.6,y-H_*.62),(x+s3,y-H_,1),(x+W_*.16+s2*.5,y-H_*.60),(x+W_*.46+s1*.3,y-H_*.32),(x+W_*.5,y-H_*.06),(x,y+H_*.05)]); c.drawPath(q,P(col)); c.drawPath(q,P('#4a0e08',.8 if i==0 else .35,max(1.2,w*.02)))
@L_
def cavewide(v,col,hole_,edge=None): return rockframe(v,col,hole_,2900,1900,.62,True,edge)
def lcave(c,cam,t,season=0.,krish=0.,dim=1.):
    """the cave in wide: the opening shows the sky; season>0 lets sun, moon and rain go by outside"""
    if season:
        u=(t/P_*2)%1.; nt=.5-.5*math.cos(tau*u); sky2(c,cam,sky(('#7a6a9a','#c88a86','#f0b878'),'#ffe0b0',seed=21),sky(SK_N,seed=5),nt); lstars(c,cam,t,90,3,.9*nt)
        for a0,s,col in((0,disc(150),'#ffcf70'),(.5,moon(150),'#b9c8ff')):
            v=((u+a0)%1.); x=lerp(-900,900,(v-.0)); y=-420-260*math.sin(math.pi*v); mx,my=cam.to(x,y,1500); a=ss(0,.12,v)*(1-ss(.88,1,v)); glow(c,mx,my,340,col,.5*a); cam.push(c,1500); c.translate(x,y); put(c,s,S.Paint(Alphaf=a)); c.restore()
    else: backdrop(c,cam,sky(SK_N,seed=5)); lstars(c,cam,t,100,3); mx,my=cam.to(260,-560,1500); glow(c,mx,my,420,'#b9c8ff',.52); plane(c,cam,1500,260,-560,moon(190),1.)
    for v,z,col,h in((1,620,'#403d78',(60,-150,760,480)),(2,300,'#2f2c60',(0,-40,960,600))): plane(c,cam,z,0,0,cavewide(v,col,h,'#8fb4ff' if v==1 else None),max(1.05,2160/(2900*cam.k(z))),paint=haze('#ffb45a',.16*krish*(1 if v==2 else .7)))
    plane(c,cam,40,0,G0-6,widecavefloor(),1.)
@L_
def widecavefloor():
    def f(c): leather(c,sp([(-2300,0,1),(-1500,-18),(-600,-6),(200,-20),(1100,-8),(2300,-16,1),(2300,1000,1),(-2300,1000,1)]),'#262350',5,dot=(16,30,3.2),deco=lambda c:[c.drawPath(sp([(x,y),(x+80,y-22),(x+180,y+6)],False),P(INK,.5,5)) for y in range(60,1000,70) for x in range(-2250+(y//70%2)*110,2260,230)])
    return make(-2310,-40,2310,1000,.5,f)
def drops(c,cam,t,x=-560):
    """one drop falls every six seconds and rings in a small pool"""
    q=(t%6.)/6.; px,py=cam.to(x,G0-8,-20); c.drawPath(oval(px,py,120*cam.zoom,17*cam.zoom),P('#3f57a8',.75)); c.drawPath(oval(px,py,120*cam.zoom,17*cam.zoom),P('#9fb8ff',.5,2.5))
    if q<.10: v=q/.10; dx,dy=cam.to(x,lerp(-560,G0-10,v*v),-20); c.drawCircle(dx,dy,4.5,P('#cfe0ff',.95))
    elif q<.55:
        for i in range(3): v=(q-.10-.05*i)/.32; (c.drawPath(oval(px,py,118*cam.zoom*clamp(v),16*cam.zoom*clamp(v)),P('#dfe8ff',.7*(1-v),2.6)) if 0<v<1 else None)
def lbed(c,cam,t,x=230,y=235,cover=.62):
    b=w_(t,6); cam.push(c,0); c.translate(x,y); put(c,slab('#4a4580',1080))
    with at(c,372,-84,-4): put(c,pillow('#8d2f3a'))
    s=KINGOLD.sash; KINGOLD.sash=None
    with at(c,-40,-150-b*2.4,90,.92,.92): KINGOLD.draw(c,0,0,0,1.,eye=0,ua1=4,fa1=8,ua2=2,fa2=6,th1=2,sh1=0,th2=-2,sh2=0,head=-6+1.2*b,flip=-1,bags=.5,mood=.5,t=t)
    KINGOLD.sash=s
    with at(c,-150,-150,0,.86,1+.055*b): put(c,bigblanket('#2f6f73'))
    c.restore()
@scene('cave')
def cave_(c,cam,t): cam.zoom=.80; cam.y=-70; cam.x=60; drift(cam,t); lcave(c,cam,t); x,y=cam.to(260,-560,1500); beam(c,x,y,3,1500,70,480,'#a9bcff',.42); lbed(c,cam,t); beam(c,x,y,3,1500,70,420,'#a9bcff',.12); drops(c,cam,t); lmotes(c,t,44,2); return dict(bloom=.8,exp=1.0,con=.24,warm=-.13,vig=(.5,.52,.92,.78,'#04061a'))
@scene('ages')
def ages(c,cam,t): cam.zoom=.80; cam.y=-70; cam.x=60; drift(cam,t); lcave(c,cam,t,1.); lbed(c,cam,t); drops(c,cam,t); lmotes(c,t,44,2); return dict(bloom=.75,exp=.98,con=.24,warm=-.06,vig=(.5,.52,.92,.78,'#04061a'))
def ridge2(x): return 34*math.sin(x*.006+.6)+14*math.sin(x*.017)
@L_
def wideridge():
    def f(c): leather(c,sp([(x,ridge2(x),1 if x in(-2600,2600) else 0) for x in range(-2600,2601,100)]+[(2600,1100,1),(-2600,1100,1)]),'#1d2052',6,dot=(16,30,3.4),deco=lambda c:[c.drawPath(sp([(x,y),(x+70,y-18),(x+170,y+4)],False),P(INK,.45,5)) for y in range(90,1000,70) for x in range(-2600+(y//70%2)*110,2600,230)])
    return make(-2610,-140,2610,1100,.5,f)
@scene('ridge')
def ridge_(c,cam,t):
    cam.zoom=.80; cam.y=-190; drift(cam,t,.8); backdrop(c,cam,sky(SK_N,seed=5)); lstars(c,cam,t,150,9); mx,my=cam.to(-900,-860,1900); glow(c,mx,my,460,'#b9c8ff',.5); plane(c,cam,1900,-900,-860,moon(230),1.4)
    plane(c,cam,1500,0,G0-20,lhills(1,'#2f3270','#1c1f4c'),1.5,paint=haze('#3a3f8a',.28))
    plane(c,cam,900,560,110,jawmount(),1.18,paint=haze('#3a3f8a',.14)); gx,gy=cam.to(560,310,860); glow(c,gx,gy,190,'#6f8cff',.20)
    plane(c,cam,300,0,250,wideridge(),1.0)
    X=lerp(-1250,420,t/P_); a=ss(0,1.2,t)*(1-ss(P_-1.4,P_-.1,t))
    for nm,dx,f_,o,k in(('KRISHNA',120,1.4,0.,1.),('KAAL',-70,1.4,.13,1.1)):
        p,b=run(t+o,f_,.62); x=X+dx; p.update(wind=-.6,t=t,lean=9 if dx>0 else 15); yy=250+ridge2(x)
        if a>0: shot_actor(c,cam,290,globals()[nm],x,yy-470*.17*k+b*.17,.17,rim=('#dfe8ff',1.,-.5,-1),mul=(.75,.78,1.05),sh=.2,alpha=a,p=p)
    lmotes(c,t,30,7); return dict(bloom=.8,exp=1.04,con=.24,warm=-.13,vig=(.5,.48,.95,.72,'#04061a'))
@scene('light')
def light(c,cam,t):
    """the one who came"""
    cam.zoom=.72; cam.y=-160; cam.x=20; drift(cam,t,.8); lcave(c,cam,t,0,1.); x,y=cam.to(-420,-420,200); g_=1+.04*w_(t,5); glow(c,x,y,1250*g_,'#ffb45a',.42); glow(c,x,y,640*g_,'#8fb6ff',.40); halo(c,cam,t*1.0 if False else P_*0+t,-420,-435,270,200,'#ffe0a0',.95)
    p=calm(dict({**Actor.BASE,'ua1':24,'fa1':44,'hand1':'palm','ua2':-14,'fa2':22,'mood':1.6,'head':1,'look':(.7,.2),'eye':.86,'wind':-.10}),t,2); p['garl']=6*w_(t,4); shot_actor(c,cam,0,KRISHNA,-420,-30,1.,rim=('#fff0c8',1.,.2,-1),sh=.4,p=p)
    cam.push(c,0); c.translate(560,300); put(c,slab('#4a4580',900)); c.restore(); q=calm(sitking(t,flip=-1,lean=9,head=3,brow=-.4,mood=.7,bags=.3,eye=.86,look=(.8,-.4),ua1=48,fa1=92,hand1='palm',ha1=10,ua2=42,fa2=92,hand2='palm'),t,4); q['flip']=-1; shot_actor(c,cam,-20,KINGOLD,520,210,.96,rim=('#ffd9a0',1.,-1,-.6),sh=.35,p=q); lmotes(c,t,50,5,'#ffe0b0',.5)
    return dict(bloom=.85,exp=.98,con=.24,warm=.0,vig=(.42,.46,.95,.76,'#05061a'))
def stroll(t,k=20,lean=3): st=w_(t,k); return dict({**Actor.BASE,'th1':17*st+3,'th2':-17*st+3,'sh1':-7-16*max(0,-w_(t,k,.6)),'sh2':-7-16*max(0,w_(t,k,.6)),'ua1':-9*st+6,'ua2':9*st-4,'fa1':24,'fa2':20,'lean':lean,'head':1.2*w_(t,3),'eye':.86,'mood':1.6,'wind':-.18,'t':t,'look':(.7,-.1)}),7*abs(st)
@scene('names')
def names(c,cam,t):
    """dust of the earth, rising, uncountable"""
    cam.zoom=.80; cam.y=-250; drift(cam,t,.8); backdrop(c,cam,sky(('#070b26','#141a50','#3a2f6c','#8a5a6c'),seed=5)); lstars(c,cam,t,170,21)
    plane(c,cam,1500,0,G0-10,lhills(1,'#2a2a62','#181a44'),1.5,paint=haze('#6a4a7a',.25))
    x,y=cam.to(0,-250,300); glow(c,x,y,900,'#ffb45a',.34); plane(c,cam,300,0,G0-30,wideridge(),1.0); halo(c,cam,t,0,-190,180,140,'#ffe0a0',.95)
    p=calm(dict({**Actor.BASE,'ua1':96,'fa1':52,'hand1':'palm','ua2':-58,'fa2':-30,'hand2':'open','mood':1.7,'head':-5,'look':(.4,-.7),'eye':.9,'wind':-.10}),t,2); shot_actor(c,cam,280,KRISHNA,0,G0-30-300+34,.62,rim=('#fff0c8',1.,.2,-1),sh=.4,p=p)
    g=rng('dust')
    for i in range(420):
        a,b,r,v,d=g.random(5); k=1+int(v*2); u=(t*k/P_+b)%1; x=(a-.5)*3400+90*w_(t,1+int(d*2),b*9)+(1-u)*0; y=lerp(G0+40,-1250,u**1.15); z=-250+900*d; px,py=cam.to(x,y,z); e=ss(0,.10,u)*(1-ss(.80,1.,u)); s=(2.2+7*r**3)*(1.15-.55*u)*cam.k(z); tw=.6+.4*w_(t,4+int(d*5),b*40)
        c.drawCircle(px,py,s*3.4,P('#ffb84a',.16*e*tw,blend='Plus')); c.drawCircle(px,py,s,P(mix('#ffc860','#fff8e0',u),.95*e*tw))
    return dict(bloom=.85,exp=1.02,con=.24,warm=-.02,vig=(.5,.48,.95,.74,'#04051a'))
@L_
def sleepmount():
    """the same mountain, asleep"""
    def f(c):
        q=sp([(-900,420,1),(-820,120),(-690,-120),(-560,-210),(-430,-430),(-300,-520),(-160,-760),(0,-860),(150,-780),(290,-560),(430,-470),(560,-240),(720,-110),(830,130),(900,420,1)]); m=sp([(-250,424,1),(-300,180),(-250,-60),(-120,-180),(20,-206),(150,-170),(260,-40),(290,180),(240,424,1)]); leather(c,cut(q,m),'#2a2a5e',6,dot=(18,32,3.6),deco=lambda c:[c.drawPath(sp([(-880+i*120,380-abs(7-i)*8),(-760+i*110,60-abs(7-i)*10),(-600+i*88,-200)],False),P(INK,.4,6)) for i in range(15)])
        for i in range(8): x=-226+i*66; L=(120 if i%2 else 78); y=-150+abs(3.5-i)**2*13; leather(c,sp([(x-26,y-26,1),(x+26,y-26,1),(x+6,y+L*.6),(x,y+L,1),(x-7,y+L*.6)]),'#3a3a78',4,dot=(7,13,2))
        for i in range(6): x=-190+i*76; leather(c,sp([(x-28,424,1),(x-6,350),(x,320-20*(i%2),1),(x+8,350),(x+28,424,1)]),'#3a3a78',4)
        for s in(-1,1): c.drawPath(sp([(s*150-66,-344,1),(s*150-34,-318),(s*150,-308),(s*150+34,-318),(s*150+66,-344,1)],False),P(INK,1,9)); c.drawPath(sp([(s*150-66,-352,1),(s*150-34,-326),(s*150,-316),(s*150+34,-326),(s*150+66,-352,1)],False),P('#8f8fd0',.8,3)); [c.drawLine(s*150+q_*.55,-314+abs(q_)*.12,s*150+q_*.72,-290+abs(q_)*.10,P(INK,1,5)) for q_ in(-50,-18,18,50)]
    return make(-930,-880,930,440,.9,f)
@scene('came')
def came(c,cam,t):
    """he came himself, on foot, to the one who once called"""
    cam.zoom=.86; cam.y=-150; cam.x=60; drift(cam,t,.8); backdrop(c,cam,sky(SK_N,seed=5)); lstars(c,cam,t,150,9); mx,my=cam.to(-1100,-980,1900); glow(c,mx,my,380,'#b9c8ff',.45); plane(c,cam,1900,-1100,-980,moon(230),1.15)
    plane(c,cam,1500,0,G0-20,lhills(1,'#2f3270','#1c1f4c'),1.5,paint=haze('#3a3f8a',.28))
    plane(c,cam,900,640,110,sleepmount(),1.18,paint=haze('#3a3f8a',.14)); gx,gy=cam.to(640,300,860); glow(c,gx,gy,330*(1+.05*w_(t,5)),'#ffb45a',.42); plane(c,cam,300,0,250,wideridge(),1.0)
    for i in range(9): x=-980+i*158; yy=250+ridge2(x); plane(c,cam,286,x,yy+4,lamp(),.30); fx,fy=cam.to(x,yy-30,286); glow(c,fx,fy,90,'#ffb45a',.30+.05*w_(t,6,i)); lflame(c,fx,fy,40*cam.zoom,17*cam.zoom,t+i*1.7)
    p,b=stroll(t,16); X=lerp(-900,330,t/P_); a=ss(0,1.3,t)*(1-ss(P_-1.5,P_-.1,t)); yy=250+ridge2(X)
    if a>0: hx,hy=cam.to(X,yy-250,290); glow(c,hx,hy,330,'#ffd98a',.55*a); shot_actor(c,cam,280,KRISHNA,X,yy-470*.40-b*.4+4,.40,rim=('#fff0c8',1.,.2,-1),mul=(.95,.93,1.02),sh=.25,alpha=a,p=p)
    lmotes(c,t,34,7,'#ffe0b0',.4); return dict(bloom=.85,exp=1.04,con=.24,warm=-.08,vig=(.5,.48,.95,.72,'#04061a'))
@L_
def snow(v):
    g=rng('snow',v)
    def f(c):
        pts=[(-1300,400,1)]; tops=[]
        for i in range(7): x=-1150+i*380+g.uniform(-40,40); h=g.uniform(380,760); pts+=[(x-150,400-h*.45),(x,400-h,1),(x+150,400-h*.42)]; tops.append((x,400-h,h))
        q=sp(pts+[(1300,400,1)]); leather(c,q,'#5a6ea0',5,dot=(16,30,3.2),deco=lambda c:[c.drawPath(sp([(x,y-6,1),(x-74,y+h*.24),(x-40,y+h*.20),(x-14,y+h*.31),(x+20,y+h*.21),(x+52,y+h*.27),(x+78,y+h*.22)]),P('#f3f0ea')) for x,y,h in tops]+[c.drawPath(sp([(x,y-6,1),(x-74,y+h*.24),(x-40,y+h*.20),(x-14,y+h*.31),(x+20,y+h*.21),(x+52,y+h*.27),(x+78,y+h*.22)]),P(INK,.7,3.4)) for x,y,h in tops])
    return make(-1310,-420,1310,410,.7,f)
@L_
def shrine2():
    def f(c):
        for i,(w,h,y) in enumerate(((190,120,0),(150,90,-120),(110,70,-210))): leather(c,rrect(-w,y-h,w,y,5),('#c0562c','#d9823a','#c0562c')[i],4.5,dot=(10,18,2.6)); band(c,(-w,y-h+10),(w,y-h+10),18,GOLD,RED,'tri')
        arch(c,0,0,90,104,'#3a1a18','#ffb84a',5); dome(c,0,-280,66,'#d98a34'); c.drawLine(120,-280,120,-470,P(INK,1,8)); leather(c,sp([(122,-466,1),(200,-446),(122,-420,1)]),VERM,3.5,tex=0)
    return make(-210,-480,220,20,1.2,f)
@scene('path')
def path(c,cam,t):
    """north, slowly"""
    v=150.; X=t*v; q=Cam(W,H,0,0,0,.80,0); drift(q,t,.6); q.y=-190; cam.zoom,cam.y,cam.roll=q.zoom,q.y+cam.y,q.roll; cam.x=X; cb=Cam(W,H,X*.0,cam.y,0,cam.zoom,cam.roll); backdrop(c,cb,sky(('#28346e','#6a5a96','#d88a7c','#ffd090'),'#ffe6b8',seed=23)); lstars(c,cb,t,70,4,.45,.4); x,y=cb.to(520,-120,1800); rays(c,x,y,0,24,0,1500,'#ffe6b0',.04); plane(c,cb,1800,520,-120,disc(210,('#fff2d0','#ffd890','#f0a868')),1.3,t/P_*30)
    for z,sp_,n,sc in((2600,2560,snow(1),2.3),(1700,2560,snow(2),1.55)):
        for j in range(-2,4): x=j*sp_*sc*.98; (plane(c,cam,z,x,G0-10,n,sc,paint=haze('#e8a890' if z>2000 else '#a88aa8',.42 if z>2000 else .22)) if abs(cam.to(x,0,z)[0]-W/2)<W*.5+1500*sc*cam.k(z) else None)
    plane(c,cam,1500,1650,G0-150,shrine2(),1.1,paint=haze('#e8a890',.20))
    for j in range(-2,5): plane(c,cam,900,j*2600,G0+80,lhills(2,'#7a6a86','#4a4a6a',2600),1.0,paint=haze('#d89a90',.22))
    for j in range(-6,16):
        g=rng('ph',j); xx=j*420+g.uniform(-90,90)
        if abs(xx-X)<2600: plane(c,cam,300,xx,G0+30,(tree(j%3,'#5a7a4a','#a89a4a') if j%3 else tinyhut(j%3 if j%3<3 else 0)),.34 if j%3 else .75,paint=haze('#d89a90',.14))
    plane(c,cam,60,X-(X%240),G0+16,wideground('#7a5a52'),1.); st=w_(t,20); p=dict({**Actor.BASE,'th1':22*st+3,'th2':-22*st+3,'sh1':-8-20*max(0,-w_(t,20,.6)),'sh2':-8-20*max(0,w_(t,20,.6)),'ua1':-12*st,'ua2':12*st,'fa1':20,'fa2':18,'lean':4,'head':1.5*w_(t,3),'eye':.82,'mood':1.,'bags':.2,'wind':-.20,'t':t,'look':(.7,-.1)}); shot_actor(c,cam,0,KINGOLD,X-140,-30-7*abs(st),1.,rim=('#ffe6c0',1.,.6,-1),sh=.35,mul=(.90,.86,.92),p=p)
    return dict(bloom=.7,exp=.96,con=.22,warm=.0,vig=(.5,.45,.95,.66,'#1a1026'))
@L_
def wave(a,b,w=2400,n=12):
    def f(c):
        q=sp([(-w/2,0,1)]+[p for i in range(n) for p in((-w/2+(i+.25)*w/n,-34),(-w/2+(i+.75)*w/n,20))]+[(w/2,0,1),(w/2,560,1),(-w/2,560,1)])
        def d(c):
            for r in range(5):
                for i in range(-1,n+1): x=-w/2+(i+.5*(r%2))*w/n+50; y=52+r*88; [c.drawPath(sp([(x-w/n*.44*k_,y+26),(x-w/n*.2*k_,y-26*k_),(x+w/n*.2*k_,y-26*k_),(x+w/n*.44*k_,y+26)],False),P(b if k_>.6 else INK,.55,5)) for k_ in(1.,.66,.34)]
        leather(c,q,a,5,deco=d,dot=None); [hole(c,-w/2+j*30,22+10*math.sin(j*.9),3,False,'#dfe8ff') for j in range(1,int(w/30))]
    return make(-w/2,-50,w/2,560,.7,f)
def sea(c,cam,t,mo=1.):
    backdrop(c,cam,sky(SK_N,seed=5)); lstars(c,cam,t,150,11,.85,.55); mx,my=cam.to(0,-560,1700); glow(c,mx,my,560,'#b9c8ff',.5*mo); plane(c,cam,1700,0,-560,moon(230),1.25)
    for i,(z,y,a,b,k) in enumerate(((1250,60,'#24367a','#6f8cd8',1),(820,170,'#1f2f6e','#5f7cc8',-1),(430,270,'#1a275e','#4f6cb8',1),(90,390,'#141f4c','#3f5ca0',-1))):
        for j in(-1,0,1): plane(c,cam,z,j*2380+k*2380/12*(t/P_*(2 if i<2 else 1)),y+9*w_(t,4,i),wave(a,b),1.)
        if i<3:
            for m in range(7): px,py=cam.to(90*w_(t,3,m*1.7)*(.4+.25*i),y+60+m*(20+9*i),z); c.drawPath(oval(px,py,(130-14*m)*cam.k(z)*(1+.3*w_(t,5,m)),5),P('#dfe8ff',.30*mo))
@scene('river')
def river(c,cam,t): cam.zoom=.86; cam.y=-160; drift(cam,t,.7); sea(c,cam,t); lmotes(c,t,30,9); return dict(bloom=.85,exp=.98,con=.22,warm=-.14,vig=(.5,.45,.95,.70,'#04061a'))
VL={'leaf1':('नात्यश्नतस्तु योगोऽस्ति न चैकान्तमनश्नतः ।','न चातिस्वप्नशीलस्य जाग्रतो नैव चार्जुन ॥','6.16'),'leaf2':('युक्ताहारविहारस्य युक्तचेष्टस्य कर्मसु ।','युक्तस्वप्नावबोधस्य योगो भवति दुःखहा ॥','6.17'),'leaf3':('यतो यतो निश्चरति मनश्चञ्चलमस्थिरम् ।','ततस्ततो नियम्यैतदात्मन्येव वशं नयेत् ॥','6.26'),'leaf4':('आपूर्यमाणमचलप्रतिष्ठं समुद्रमापः प्रविशन्ति यद्वत् ।','तद्वत्कामा यं प्रविशन्ति सर्वे स शान्तिमाप्नोति न कामकामी ॥','2.70'),'leaf5':('भोक्तारं यज्ञतपसां सर्वलोकमहेश्वरम् ।','सुहृदं सर्वभूतानां ज्ञात्वा मां शान्तिमृच्छति ॥','5.29'),'leaf6':('मा शुचः','','18.66')}
@L_
def longleaf(s_,big=0):
    w=560 if big else 800
    def f(c): leather(c,sp([(-w,-70,1),(-w*.4,-76),(w*.4,-72),(w,-68,1),(w+7,0),(w,70,1),(w*.4,74),(-w*.4,72),(-w,68,1),(-w-7,0)]),'#d8b272',5,dot=None,shade=.35,light='#f0d8a0',deco=lambda c:[c.drawLine(-w,y,w,y+g_,P('#a8743a',.35,2.4)) for y,g_ in((-46,3),(-20,-2),(8,2),(34,-3),(52,2))]); [hole(c,x,0,11,True,'#3a1d0f') for x in(-w+56,w-56)]; z=118 if big else min(64,64*1290/max(1,width(s_,'TiroDevanagariSanskrit-Regular.ttf',64))); text(c,s_,0,z*.36,'TiroDevanagariSanskrit-Regular.ttf',round(z),'#3a1206',0)
    return make(-w-16,-90,w+16,90,1.25,f)
def leafscene(n):
    def f(c,cam,t):
        cam.zoom=.86; cam.y=-160; drift(cam,t,.7); sea(c,cam,t,.8); a,b,ref=VL[n]
        for i,l in enumerate((a,b)):
            if l: plane(c,cam,-40-30*i,0,(-120 if b else -40)+i*186+7*w_(t,3,i*1.4),longleaf(l,not b),1.,.7*w_(t,2,i*2.),paint=haze('#0c1236',.04,(.92,.88,.90)))
        px,py=cam.to(0,300 if b else 130,-80); tag(c,'Bhagavad Gita '+ref,px,py,34,'#6a1a20',GOLD,1.); lmotes(c,t,30,9); return dict(bloom=.7,exp=.96,con=.22,warm=-.08,vig=(.5,.45,.95,.70,'#04061a'))
    return f
for n_ in VL: SC[n_]=leafscene(n_)
@scene('cave2')
def cave2(c,cam,t,dim=1.):
    """the same cave, later; the light has stayed"""
    cam.zoom=.74; cam.y=-90; cam.x=40; drift(cam,t); lcave(c,cam,t,0,.8); x,y=cam.to(-640,-40,120); g_=1+.05*w_(t,5); glow(c,x,y,900*g_,'#ffb45a',.36); glow(c,x,y,300*g_,'#cfe0ff',.45); plane(c,cam,60,-640,G0-40,lamp(),1.1); fx,fy=cam.to(-570,G0-66,60); lflame(c,fx,fy,120*cam.zoom,52*cam.zoom,t); x,y=cam.to(260,-560,1500); beam(c,x,y,3,1500,70,480,'#a9bcff',.34); lbed(c,cam,t); drops(c,cam,t,-1050); lmotes(c,t,44,2); return dict(bloom=.8,exp=.92,con=.22,warm=-.08,vig=(.5,.52,.92,.82,'#04061a'))
# ---------------------------------------------------------------- frames, loops, assembly
OUT=HERE_+'/../long/seg'
LOOPS=['night','wheel','home','lamp','cave','ages','ridge','light','names','came','path','river']+list(VL)+['cave2']; ONCE=['open']; XF=1.25
def pic(n,t,fi,dim=1.):
    su=S.Surface.MakeRasterN32Premul(W,H); c=su.getCanvas(); c.clear(rgb('#000000')); cam=Cam(W,H); p=dict(SC[n](c,cam,t) or {}); p['grain']=2.2; im=np.array(su.makeImageSnapshot().toarray(colorType=S.ColorType.kBGRA_8888_ColorType))[...,:3].copy(); im=finish(im,p,fi); return im if dim==1 else cv2.convertScaleAbs(im,alpha=dim)
def lframe(n,f):
    """frame f of the loop; the first moments dissolve out of the tail so the seam never shows"""
    t=(f%int(P_*FPS))/FPS; im=pic(n,t,f)
    if n in LOOPS and t<XF and n not in('wheel',): u=t/XF; im=cv2.addWeighted(im,u,pic(n,P_+t,f),1-u,0)
    return im
def enc(path): return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g',str(FPS),'-bf','0','-threads','1',path],stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
def job(a):
    kind,name,i=a[:3]; cv2.setNumThreads(1); p=f'{OUT}/{name}_{i:03d}.mp4'
    if os.path.exists(p): return p
    q=p[:-4]+'.part.mp4'; ff=enc(q)
    for k in range(FPS):
        if kind=='loop': im=lframe(name,i*FPS+k)
        else:   # dissolve from scene A (phase pa seconds) to scene B, i-th second of n
            A_,pa,B_,pb,n=a[3:]; u=(i*FPS+k+.5)/(n*FPS); u=u*u*(3-2*u); im=cv2.addWeighted(lframe(A_,int((pa+i)*FPS)+k),1-u,lframe(B_,int((pb+i)*FPS)+k),u,0)
        ff.stdin.write(cv2.cvtColor(im,cv2.COLOR_BGR2RGB).tobytes())
    ff.stdin.close(); assert ff.wait()==0; os.replace(q,p); return p
def pool(jobs,J=2):
    os.makedirs(OUT,exist_ok=True); t0=time.time(); jobs=[j for j in jobs if not os.path.exists(f'{OUT}/{j[1]}_{j[2]:03d}.mp4')]; print(len(jobs),'one-second pieces to draw',flush=True)
    with mp.get_context('fork').Pool(J,maxtasksperchild=30) as po:
        for i,_ in enumerate(po.imap(job,jobs)): (print(f'{i+1}/{len(jobs)} {time.time()-t0:.0f}s',flush=True) if i%12==11 else None)
    print('LOOPSDONE',flush=True)
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='stills':
        names=a[2].split(',') if len(a)>2 else ['open']+LOOPS; ts=[float(x) for x in a[3].split(',')] if len(a)>3 else [7.]; ims=[]
        for n in names:
            for t in ts: im=cv2.resize(lframe(n,int(t*FPS)),(640,360),interpolation=cv2.INTER_AREA); cv2.putText(im,f'{n} {t:.1f}',(8,350),0,.5,(0,255,255),1,cv2.LINE_AA); ims.append(im)
        while len(ims)%3: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(a[1],np.vstack([np.hstack(ims[i:i+3]) for i in range(0,len(ims),3)]),[cv2.IMWRITE_JPEG_QUALITY,90])
    elif a[0]=='loops':
        J=int(a[a.index('--jobs')+1]) if '--jobs' in a else 2; names=a[a.index('--only')+1].split(',') if '--only' in a else ONCE+LOOPS; pool([('loop',n,i) for n in names for i in range(int(P_))],J)
