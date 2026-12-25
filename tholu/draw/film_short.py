"""THE SHORT  'He Could Ask the Gods for Anything. He Asked for Sleep.'  every cut and hit sits on a spoken word"""
from worlds import *
W,H,FPS=1080,1920,30; HERE_=os.path.dirname(os.path.abspath(__file__)); T=Words(HERE_+'/../short/timeline.json'); D=T.dur; A=T.at; E=T.end
CAPS=Caps(T,1500,size=76,maxw=900); SHOTS=[]; TAGS=[]
def shot(t0,t1):
    def d(f): SHOTS.append((t0,t1,f)); return f
    return d
def hand_cam(cam,t,a=1.,seed=0): cam.x+=fbm(t*.9,seed)*9*a; cam.y+=fbm(t*.8,seed+3)*9*a; cam.roll+=fbm(t*.6,seed+5)*.45*a
def shake(cam,t,t0,a=34.,d=.42,f=17):
    if t0<=t<t0+d*2: k=a*math.exp(-(t-t0)/d*3.2); cam.x+=k*math.sin((t-t0)*tau*f); cam.y+=k*.8*math.sin((t-t0)*tau*f*1.23+1); cam.roll+=k*.03*math.sin((t-t0)*tau*f*.8)
def hit(t,t0,a=.9,d=.10): return a*math.exp(-(t-t0)/d) if t>=t0 else 0.
def whip(t,t0,t1,d=.16,p=90):
    """smear at the head and tail of a shot that is entered and left with a whip"""
    return max(p*math.exp(-((t-t0)/d)**2*3) if t0 is not None else 0,p*math.exp(-((t1-t)/d)**2*3) if t1 is not None else 0)
def say(t,a=1.): return a*clamp(T.talk(t)*1.1)
# ================================================================================================== c1  the wish
t=[A('c1',i) for i in range(33)]
@shot(0.,t[7]-.10)
def s01(c,cam,tm,lt,u):
    b=ss(t[5]-.1,t[5]+.25,tm); cam.zoom=kf(tm,[(0,1.30),(t[5],1.13,'out'),(t[7],1.04,'lin')]); cam.y=kf(tm,[(0,-300),(t[5],-205,'out')]); cam.roll=kf(tm,[(0,-5),(t[5],0,'out'),(t[7],1.5,'lin')]); cam.x=kf(tm,[(0,-46),(t[7],20,'lin')]); hand_cam(cam,tm); shake(cam,tm,t[5],16)
    devlok(c,cam,tm); goldrain(c,cam,tm+.62,front=False,spd=.9+.8*b,num=130); heaven_floor(c,cam,tm,front=False)
    p=pose(tm,[(0,dict(ua1=126,fa1=34,ua2=-112,fa2=-46,head=-13,look=(.4,-.9),hand1='palm',hand2='open',mood=1,mouth=.35,lean=-4)),(t[5]-.1,dict(ua1=118,fa1=44,ua2=-104,fa2=-38,head=-9,mouth=.2),'io'),(t[5]+.22,dict(ua1=142,fa1=26,ua2=-134,fa2=-30,head=-17,mouth=.75,lean=-7),'back'),(t[7],dict(ua1=132,fa1=34,ua2=-122,fa2=-36,head=-12,mouth=.4),'io')]); p=alive(p,tm,1,1.4)
    shot_actor(c,cam,0,KINGOLD,0,-30-16*abs(math.sin(tm*4.2))*(1-u),1.,rim=('#fff2c0',1.,0,-1),sh=.30,p=p)
    hx,hy=cam.to(30,-470,0); goldrain(c,cam,tm+.62,back=False,spd=.9+.8*b,num=130,face=(hx+30,hy,250,330)); heaven_floor(c,cam,tm) if 0 else None
    # the coin that opens (and closes) the film
    if tm<.55: v=e_in(tm/.55); x,y=300+110*v,1540+900*v; 
    if tm<.55:
        with at(c,x,y,20+90*v,5.2*math.cos(.35+v*1.6),5.2): put(c,blurred_coin(3))
    return dict(bloom=.55,exp=.97+.04*fbm(tm*7,2)+(.14*math.exp(-(tm-t[5])*4) if tm>t[5] else 0),warm=.10,con=.30,vig=(.5,.45,.92,.72,'#6a1c06'))
TAGS.append((-1,t[7]-.10,'EK WISH. KYA MAANGOGE?',540,200,62,'#8c1f22'))
@shot(t[7]-.10,t[10]-.08)
def s02(c,cam,tm,lt,u):
    n=ss(t[9]-.08,t[9]+.36,tm); fr=min(tm,t[8]+.10); cam.zoom=kf(tm,[(t[7]-.1,1.62),(t[9]-.05,1.72,'lin'),(t[9]+.4,1.36,'out'),(t[10],1.42,'lin')]); cam.y=kf(tm,[(t[9]-.05,-345),(t[9]+.4,-300,'out')]); cam.x=kf(tm,[(t[7],60),(t[9],40,'lin'),(t[9]+.4,0,'out')]); cam.roll=kf(tm,[(t[9]-.05,2.),(t[9]+.4,-1.5,'out')]); hand_cam(cam,tm,.8,2)
    if n<1: devlok(c,cam,tm,0.); goldrain(c,cam,fr+.62,0.,front=False,num=130)
    if n>0:
        x,y=cam.to(10,-470,1100); R=40+1750*n; c.save(); c.clipPath(circ(x,y,R),S.ClipOp.kIntersect,True); devlok(c,cam,tm,1.,suny=-500); goldrain(c,cam,fr+.62,1.,front=False,num=130); glow(c,x,y,640,'#c9d4ff',.55); plane(c,cam,1100,10,-470,moon(420),lerp(.55,1.,e_out(n))); c.restore()
        if n<1: c.drawCircle(x,y,R,P('#fff6d8',.9*(1-n),16)); c.drawCircle(x,y,R,P('#fff6d8',.35*(1-n),60,blur=20))
    p=pose(tm,[(t[7]-.1,dict(ua1=78,fa1=74,ha1=10,hand1='palm',ua2=-8,fa2=30,hand2='fist',head=3,look=(.9,.1),eye=.8,brow=.2,mood=-1)),(t[8]-.05,dict(ua1=62,fa1=98,head=-5,eye=.62,mood=-1),'io'),(t[8]+.13,dict(ua1=104,fa1=18,ha1=-20,head=7,hand1='open'),'out'),(t[9]-.08,dict(ua1=70,fa1=24,head=5,eye=.4),'io'),(t[9]+.38,dict(ua1=150,fa1=50,ua2=-150,fa2=-52,head=-20,eye=0,mouth=1.05,mood=.3,hand2='open',lean=-8),'io'),(t[10]-.1,dict(ua1=136,fa1=62,ua2=-138,fa2=-58,head=-14,mouth=.7,eye=.05,lean=-5),'lin')]); 
    M=mul3((1,1,1),(.50,.56,.95),n); shot_actor(c,cam,0,KINGOLD,0,-30,1.,rim=(mix('#fff2c0','#cfd9ff',n),1.,lerp(0,.2,n),-1),mul=M,sh=.3,p=alive(p,tm,2,1))
    if tm<t[8]+.62:   # he looks at the coin, then flicks it at us
        v=clamp((tm-t[8]-.02)/.42); a=math.radians(0); hx,hy=cam.to(250,-430,0)
        if tm<t[8]+.02: hx,hy=cam.to(kf(tm,[(t[7]-.1,372),(t[8]-.05,300)]),kf(tm,[(t[7]-.1,-392),(t[8]-.05,-470)]),0); 
        with at(c,hx+v*150,hy-60-260*math.sin(v*2.4)+v*v*1500,30+500*v,(1.9+9*v*v)*max(.15,abs(math.cos(tm*3+v*9))),1.9+9*v*v): put(c,coin() if v<.35 else blurred_coin(2 if v<.7 else 5))
    goldrain(c,cam,fr+.62,0.,back=False,num=130,a=1-ss(0,.35,n),face=(cam.to(20,-430)[0],cam.to(20,-430)[1],330,430)) if n<.35 else None
    return dict(bloom=lerp(.55,.8,n),exp=lerp(.97,1.12,n)+hit(tm,t[9],.25,.12),con=.28,warm=lerp(.10,-.25,n),vig=(.5,.42,.95,.72,mix('#6a1c06','#060a26',n)),flash=hit(tm,t[9]+.02,.35,.07),flashc='#ffffff')
@shot(t[10]-.08,t[15]-.10)
def s03(c,cam,tm,lt,u):
    fall=clamp((tm-t[13]+.10)/.42); th=t[13]+.32; cam.zoom=kf(tm,[(t[10],1.02),(t[12],.98,'lin'),(th,1.0,'io'),(t[15],1.07,'lin')]); cam.y=kf(tm,[(t[10],-330),(t[12],-300,'lin'),(th,-215,'io'),(t[15],-190,'lin')]); cam.x=kf(tm,[(t[10],0),(th,60,'io')]); cam.roll=kf(tm,[(t[10],2),(th,-1.5)]); hand_cam(cam,tm,.9,4); shake(cam,tm,th,18)
    devlok(c,cam,tm,.88,suny=-760); goldrain(c,cam,1.6+.1*tm,1.,front=False,num=130); up=ss(t[11]-.1,t[11]+.35,tm)
    GD=((DEVA,-400,-350,420,.80,1),(DEVA,420,-370,420,.80,-1),(INDRA,0,-440,300,.92,1)); gx,gy=cam.to(0,-740,600); glow(c,gx,gy,980,'#ff9d3c',.62+.05*math.sin(tm*2)); rays(c,gx,gy,tm,30,90,900,'#ffc860',.13)
    for i,(a,x,y,z,s,fl) in enumerate(GD):
        hx_,hy_=cam.to(x+20*fl,y-440*s,z+20); hr=205*cam.k(z); c.drawCircle(hx_,hy_,hr,P('#ffd06a',.85)); c.drawCircle(hx_,hy_,hr,P(INK,.8,4)); [c.drawCircle(hx_+math.cos(tau*j/20+tm*.4)*hr*.9,hy_+math.sin(tau*j/20+tm*.4)*hr*.9,5*cam.zoom,P('#a8481c')) for j in range(20)]
        q=alive(dict(ua1=lerp(20,64,up),fa1=lerp(30,52,up),ha1=lerp(0,38,up),hand1='palm',ua2=8,fa2=30,head=9,look=(.3,.7),eye=.9,mood=1,mouth=say(tm,.8) if i==2 and tm<t[15] else 0,lean=2,brow=0,**{k:Actor.BASE[k] for k in('browy','ha2','sway','th1','sh1','ft1','th2','sh2','ft2','hand2','tilt','garl','wind','hf','bags','glow','legs')}),tm+i,10+i)
        shot_actor(c,cam,z,a,x,y+10*math.sin(tm*1.3+i),s,rim=('#ffe7a0',1.,0,-1),mul=(.92,.88,.95),sh=.25,flip=fl,p=q); plane(c,cam,z-10,x,y+430+10*math.sin(tm*1.3+i),cloud(i,'#fff3d6','#f6b98a'),1.0,paint=haze('#6a5aa0',.18,(.8,.78,1.)))
    if up>0:
        for x0 in(-1,0,1): gx,gy=cam.to(x0*300+120,-420,300); beam(c,gx,gy,x0*16+4,1500*up,20,170,'#ffe0a0',.22*up)
    heaven_floor(c,cam,tm,.85,G0+60,front=False); plane(c,cam,30,120,G0-30,pillow('#8d2f3a'),1.6,paint=haze('#000000',0,(.75,.75,1.)))
    f=e_in(fall); b=.10*math.exp(-(tm-th)*6)*math.sin((tm-th)*26) if tm>th else 0; rot=90*(f-b); hy=lerp(150,G0-170,f); hx=lerp(-160,-230,f)
    p=dict(eye=0 if tm>t[12]+.1 else .3,mouth=.5*(1-fall),ua1=lerp(10,4,f)+70*math.sin(math.pi*fall),fa1=lerp(12,8,f)+30*math.sin(math.pi*fall),ua2=lerp(-8,0,f)-60*math.sin(math.pi*fall),fa2=10,head=lerp(12,-4,f),th1=6,sh1=-4,th2=-6,sh2=-2,flip=-1,bags=.6)
    shot_actor(c,cam,0,KINGOLD,hx+30*math.sin(tm*2)*(1-fall),hy,.66,rot=rot,rim=('#ffe2a8',1.,0,-1),mul=(.80,.78,.98),sh=.3,sway=0,t=tm,wind=-.6*math.sin(math.pi*fall),p=p)
    px,py=cam.to(60,G0-20,0); puff(c,px,py,(tm-th)/.8,170,'#9f92d6',10,3,.6)
    return dict(bloom=.8,exp=1.06,warm=-.05,vig=(.5,.45,.95,.66,'#080a26'))
@shot(t[15]-.10,t[24]-.12)
def s04(c,cam,tm,lt,u):
    tp=t[18]+.42; ta=t[21]-.05; k=ss(tp,ta,tm); cam.zoom=kf(tm,[(t[15],.72),(tp,.79,'io'),(ta,.84,'lin'),(t[24],.78,'io')]); cam.x=kf(tm,[(t[15],70),(tp,56,'io'),(ta,50,'lin'),(t[24],70,'io')]); cam.y=kf(tm,[(t[15],-40),(tp,-70),(t[24],-40)]); hand_cam(cam,tm,1,6); shake(cam,tm,tp,10); shake(cam,tm,ta,26)
    fl=.5+.5*ss(t[15],t[16],tm); cave(c,cam,tm,lit=.8*fl); moonbeam(c,cam,tm,.25)
    def ring(back):
        n=26
        for i in range(n):
            a=tau*(i+.5)/n; 
            if (math.sin(a)<0)!=back: continue
            x,y,z=100+math.cos(a)*760,G0-20+math.sin(a)*40,-math.sin(a)*330; px,py=cam.to(x,y,z); kk=cam.k(z); g=clamp((lt*3.4-i/n*1.6)); h=(130+50*math.sin(i*2.3))*g*kk*(1.45 if k>0 else 1.)
            if g<=0: continue
            glow(c,px,py-h*.4,h*1.5,'#ff7a24',.20); flame(c,px,py,h,h*.62,tm,i)
    ring(True); bedrock(c,cam,tm,150,235,cover=0,blank='#2f6f73'); 
    x=kf(tm,[(t[15]-.1,-900),(t[16],-720,'lin'),(tp-.15,-492,'io'),(t[24],-492)]); hop=0 if tm>tp-.1 else -abs(math.sin(tm*8.5))*16
    p=pose(tm,[(t[15]-.1,dict(ua1=40,fa1=70,ua2=-30,fa2=80,head=6,lean=12,hand1='open',hand2='open',th1=30,sh1=-40,th2=-20,sh2=-30,eye=1.05,look=(.9,.3))),(tp-.30,dict(ua1=30,fa1=60,lean=14),'io'),(tp,dict(ua1=70,fa1=14,hand1='point',lean=20,head=4),'out'),(tp+.12,dict(ua1=66,fa1=22,eye=1.15,mouth=.9,browy=1.4,lean=6),'back'),(ta,dict(ua1=110,fa1=60,ua2=-110,fa2=-50,head=-16,lean=-8,mouth=1.,th1=6,th2=-6,sh1=0,sh2=0),'io')])
    if tm<tp-.1: s_=math.sin(tm*8.5); p.update(th1=24*s_+8,th2=-24*s_+8,sh1=-34*max(0,s_),sh2=-34*max(0,-s_))
    bu=None if tm<tp+.12 else (clamp((tm-tp-.12)/(ta-tp+.36))**1.25,4,(.62,.50))
    if bu: px,py=cam.to(x,-60,0); glow(c,px,py-120,520*math.sin(math.pi*clamp(bu[0]*1.1)),'#ff9a34',.75)
    if bu is None or bu[0]<1: shot_actor(c,cam,-20,MAN,x,-20+hop,.98,rim=('#ffb25a',1.,1,-.4),mul=(1.,.86,.80),sh=.35,burn=bu,t=tm,**{k_:v for k_,v in p.items() if k_!='t'})
    if bu:
        v=clamp((tm-ta+.10)/1.1); g=rng('ash1')
        for i in range(150):
            a,b_,r,q,s=g.random(5); s0=clamp((tm-tp-.12-.5*b_)/1.1); 
            if s0<=0: continue
            ax,ay=cam.to(x+(a-.5)*300+60*s0*math.sin(q*9+tm*2),lerp(-560+b_*960,G0-4-r*26,e_in(s0)),-20); c.drawCircle(ax,ay,(2.4+6*s)*cam.zoom,P(mix('#1b1210','#ff8a2c',max(0,.9-s0*1.6)),1))
        # what is left of him
        px,py=cam.to(x,G0+4,-30); w=170*e_out(v); 
        if v>0: q=sp([(px-w,py+10,1),(px-w*.6,py-26*v),(px-w*.1,py-62*v),(px+w*.35,py-34*v),(px+w,py+10,1)]); c.drawPath(q,P('#2a2022')); c.drawPath(q,P(INK,1,4)); embers(c,W,H,tm,26,3,x=(px/W-.12,px/W+.12),y=(.45,.78),a=v)
    ring(False); cavefront(c,cam,tm,fl)
    return dict(bloom=1.0,exp=1.06+.05*fbm(tm*10,1)+hit(tm,tp+.1,.35,.2),warm=.12,vig=(.5,.55,.92,.72,'#0a0410'))
# ================================================================================================== the kick (time stops) and the man behind it
t2=[A('c2',i) for i in range(44)]; TK=t[30]+.05
def kaalkick(tm):
    return pose(tm,[(t[24]-.2,dict(ua1=20,fa1=30,ua2=-14,fa2=26,hand1='fist',hand2='fist',head=8,look=(.6,.7),brow=1.,mood=-1,lean=2,th1=10,sh1=-8,th2=-14,sh2=-6)),(t[28],dict(),'io'),(TK-.10,dict(th1=-50,sh1=-84,ft1=-20,lean=10,ua1=-40,fa1=60,ua2=46,fa2=60,mouth=.5),'io'),(TK,dict(th1=76,sh1=-6,ft1=16,lean=-20,ua1=-62,fa1=40,ua2=62,fa2=50,mouth=1.,mood=-1.4),'inn'),(TK+9,dict())])
@shot(t[24]-.12,t2[5]-.06)
def s05(c,cam,tm,lt,u):
    fz=min(tm,TK+.03+max(0,tm-TK)*.03); up=t2[4]-.12
    cam.x=kf(tm,[(t[24]-.12,-190),(t[28],-170,'lin'),(TK-.12,-215,'io'),(TK+.04,-70,'inn'),(t2[0],40,'out'),(up,-352,'io'),(t2[5],-372,'lin')]); cam.y=kf(tm,[(t[24]-.12,300),(TK-.2,270,'io'),(TK,190,'inn'),(t2[0],150,'out'),(up,-455,'io'),(t2[5],-440,'lin')]); cam.zoom=kf(tm,[(t[24]-.12,1.62),(TK-.2,1.50,'io'),(TK,1.42,'inn'),(t2[0],1.30,'out'),(up,1.72,'io'),(t2[5],1.60,'lin')]); cam.z=kf(tm,[(TK,0),(t2[0],-60,'out'),(up,120,'io')]); cam.roll=kf(tm,[(t[24],0),(TK-.2,3),(TK,-7,'inn'),(t2[0],-9,'out'),(up,2.5,'io'),(t2[5],0,'lin')]); hand_cam(cam,tm,.7,8); shake(cam,tm,TK,54,.5)
    red=ss(up-.25,up+.12,tm); lit=.55; cave(c,cam,fz,lit=lit); moonbeam(c,cam,fz,.22*(1-red))
    if red>0: c.saveLayerAlpha(None,int(255*red)); backdrop(c,cam,sky(*SKB)); hx,hy=cam.to(-360,-470,400); rays(c,hx,hy,tm,20,0,1900,'#ff8a2c',.34,.25); plane(c,cam,500,0,G0+60,hills(5,'#5a1420','#2c0a12'),1.1); c.restore()
    ko=clamp((fz-TK)/.03); bed=dict(x=330+22*ko,y=235)
    if red<1:
        bedrock(c,cam,fz,cover=0 if ko else 1,**bed)
        if ko: plane(c,cam,-10,bed['x']+30,bed['y']-290,bigblanket('#d9822a'),1.02,-13); 
    st=[(t[24]+.05,-760,-560),(t[25]+.30,-560,-420)]; x=-420
    if tm<t[25]+.62:
        x=kf(tm,[(t[24]-.12,-880),(t[24]+.22,-650,'io'),(t[25]+.10,-650),(t[25]+.46,-420,'io')])
    w=tm<t[28]; p=kaalkick(fz)
    if w: 
        a=clamp((tm-t[24]+.12)/.34); b=clamp((tm-t[25]-.10)/.36); p.update(th1=34*math.sin(math.pi*a)+10,sh1=-50*math.sin(math.pi*a),th2=30*math.sin(math.pi*b)-12,sh2=-50*math.sin(math.pi*b))
    if red>.45: p=pose(tm,[(up-.2,dict(ua1=-26,fa1=74,ua2=30,fa2=70,hand1='fist',hand2='fist',lean=-6,head=-7,brow=1.3,mood=-1.3,look=(.5,.2),th1=20,th2=-18,mouth=.5)),(up+.35,dict(lean=1,head=2,mouth=0),'back'),(t2[5],dict(lean=3,head=5,mouth=.15),'lin')])
    p['wind']=-.25-.5*ko+.1*math.sin(tm*3); p['t']=tm*(1 if red>.5 else .3); shot_actor(c,cam,-30,KAAL,x,-77,1.,rim=(mix('#ff9a4a','#ffd070',red),1.,-1 if red<.5 else 0,-1),mul=mul3((.92,.74,.74),(1.05,.98,.98),red),sh=.45,p=p)
    for tt,xx in((t[24]+.20,-600),(t[25]+.44,-360)):
        px,py=cam.to(xx,G0+4,-40); puff(c,px,py,(tm-tt)/.7,120,'#6d62a0',9,int(xx))
    if tm>=TK and red<1:
        px,py=cam.to(-20,170,-60); impact(c,px,py,(tm-TK)/.62,400*cam.zoom)
        g=rng('deb')
        for i in range(44): a,r,s,z=g.random(4); an=tau*a; rr=(120+560*r)*(1+.05*(tm-TK)); qx,qy=cam.to(-20+math.cos(an)*rr,170+math.sin(an)*rr*.8,-500+800*z); s_=(5+17*s)*cam.k(-500+800*z); 
        g=rng('deb')
        for i in range(44):
            a,r,s,z=g.random(4); an=tau*a; rr=(120+560*r)*(1+.05*(tm-TK)); qx,qy=cam.to(-20+math.cos(an)*rr,170+math.sin(an)*rr*.8,-500+800*z); s_=(5+17*s)*cam.k(-500+800*z)
            with at(c,qx,qy,a*900): q=poly([(-s_,-s_*.6),(s_*.8,-s_),(s_,s_*.7),(-s_*.5,s_)]); c.drawPath(q,P('#6a63a8' if s<.6 else '#d9822a')); c.drawPath(q,P(INK,1,2.5))
    if red>.5: embers(c,W,H,tm,50,2,a=red)
    if red==0: cavefront(c,cam,fz,.5)
    fs=hit(tm,TK,.8,.045); return dict(bloom=.95,exp=lerp(1.02,1.12,red)+.04*fbm(tm*9,1),con=lerp(.22,.30,red),warm=lerp(.0,.15,red),flash=fs,vig=(.5,.45,.92,.72,'#0a0410'),ab=10*hit(tm,TK,1,.12),mb=(0,34*math.exp(-((tm-(t2[0]+up)/2)/.16)**2)))
TAGS.append((t2[4]-.04,t2[5]-.06,'KABHI NAHI HAARA',540,1250,84,'#8c1f22'))

# ================================================================================================== three crore soldiers, no equal
@shot(t2[5]-.06,t2[8]-.06)
def s06(c,cam,tm,lt,u):
    v=e_io(clamp(lt/(t2[8]-t2[5]-.1))); cam.z=lerp(520,-1650,v); cam.y=lerp(-330,-250,v); cam.zoom=lerp(1.05,1.22,v); cam.roll=lerp(-3,2,v); hand_cam(cam,tm,1,3)
    backdrop(c,cam,sky(*SKR,seed=4)); hx,hy=cam.to(0,-420,900); rays(c,hx,hy,tm,24,0,2000,'#ffb04a',.20,.2); plane(c,cam,1500,0,G0+40,hills(5,'#6a1c24','#34101a'),1.7,paint=haze('#e0602c',.35))
    for z in(900,560): army(c,cam,tm,[(z,9)],y0=G0+110,hz='#c2482a',march=.6,k0=.1)
    for x,z,cl in((-520,420,'#a01f1f'),(520,420,'#a01f1f'),(-820,-300,'#7a1a2a'),(860,-260,'#7a1a2a'),(-1050,-900,'#a01f1f'),(1120,-860,'#7a1a2a')): plane(c,cam,z,x,G0+130,banner(cl),1.25*(1 if x<0 else 1),2*math.sin(tm*2+x),paint=haze('#c2482a',clamp((z+900)/3600)))
    p=alive(pose(tm,[(t2[5]-.1,dict(ua1=-24,fa1=74,ua2=28,fa2=70,hand1='fist',hand2='fist',head=2,brow=1.2,mood=-1.2,look=(.5,.2),th1=18,th2=-18)),(t2[6]+.1,dict(ua1=150,fa1=16,head=-7,mouth=.9),'back')]),tm,3); p['wind']=-.4+.12*math.sin(tm*3)
    p['prop1']=lambda c:at_draw(c,sp_sword(),0,14,180,1.05); shot_actor(c,cam,0,KAAL,0,-77,1.,rim=('#ffd070',1.,0,-1),pad=(700,1150,700,640),p=p)
    army(c,cam,tm,[(-160,8),(-420,7),(-680,6),(-940,5),(-1180,4)],y0=G0+90,hz='#5a1420',march=.8)
    n=int(3e7*clamp((tm-t2[5]+.05)/(t2[7]-t2[5]))**2.2); n=30000000 if tm>=t2[7]-.02 else n-n%137; q=f"{n:,}"; 
    d=str(n); ind=d if len(d)<=3 else ','.join([d[:-3][max(0,i-2):i] for i in range(len(d[:-3]),0,-2)][::-1])+','+d[-3:]
    k=1+.10*math.exp(-max(0,tm-t2[7])/.10)*(tm>=t2[7]); 
    if tm>t2[6]-.12:
      with at(c,W/2,330-90*(1-ss(t2[6]-.12,t2[6]+.1,tm)),-2,k): text(c,ind,0,46,'RozhaOne-Regular.ttf' if os.path.exists(FONTS+'RozhaOne-Regular.ttf') else 'YatraOne-Regular.ttf',168 if len(ind)<11 else 150,'#ffd25e',12,'#3a0a10')
    return dict(bloom=.7,exp=1.04,con=.30,warm=.08,zoomblur=.05*math.sin(math.pi*clamp(lt/.9)),vig=(.5,.45,.92,.74,'#1a0408'))
def at_draw(c,s,x,y,r=0,sc=1.):
    with at(c,x,y,r,sc): put(c,s)
@shot(t2[8]-.06,t2[13]-.05)
def s07(c,cam,tm,lt,u):
    th=t2[11]+.02; cam.zoom=kf(tm,[(t2[8],.90),(th-.05,.99,'io'),(th+.12,.93,'out'),(t2[13],.91)]); cam.x=kf(tm,[(t2[8],0),(th,40,'io'),(t2[13],20)]); cam.y=-140; cam.roll=kf(tm,[(t2[8],2),(th,-2,'io'),(th+.1,3,'out'),(t2[13],1)]); hand_cam(cam,tm,1,5); shake(cam,tm,th,30)
    backdrop(c,cam,sky(*SKR,seed=4)); hx,hy=cam.to(60,-300,1200); plane(c,cam,1200,60,-330,disc(330,('#ffd9a0','#ff8a3a','#c8381c')),1.2,tm*8); plane(c,cam,800,0,G0+40,hills(5,'#6a1c24','#34101a'),1.4,paint=haze('#e0602c',.25)); army(c,cam,tm,[(620,8),(420,7)],y0=G0+60,hz='#a83a24',march=.2,k0=.05)
    plane(c,cam,60,0,G0+16,groundstrip('#7a2a22'),1.); 
    # the challenger
    a=pose(tm,[(t2[8]-.1,dict(ua1=120,fa1=40,ua2=-20,fa2=60,hand1='fist',hand2='fist',lean=12,brow=1,eye=1.1,mouth=.8))]); rn,bob=run(tm,3.2,.9); a.update({k:v for k,v in rn.items() if k[:2] in('th','sh','ft')}); a['prop1']=lambda c:at_draw(c,sp_sword(),0,14,180,1.)
    x=kf(tm,[(t2[8]-.1,900),(th,250,'lin')]); 
    if tm<th: shot_actor(c,cam,0,FRIEND2,x,-30+bob,1.,rim=('#ffd070',1.,1,-1),flip=-1,sh=.35,pad=(700,1150,700,640),p=a)
    p=pose(tm,[(t2[8]-.1,dict(ua1=10,fa1=24,ua2=-12,fa2=20,hand1='fist',hand2='fist',head=4,brow=1.,mood=-1,look=(.9,0))),(th-.22,dict(ua1=-70,fa1=70,lean=-12),'io'),(th,dict(ua1=96,fa1=6,lean=16,head=8,mouth=1.),'inn'),(th+.22,dict(ua1=128,fa1=20,lean=10),'out'),(t2[13],dict(ua1=40,fa1=30,lean=2,mouth=.2,head=2),'io')]); p['wind']=-.3+.7*pulse(tm,th,.12)*.5; p['t']=tm; shot_actor(c,cam,-10,KAAL,-240,-77,1.,rim=('#ffd070',1.,1,-1),pad=(700,900,760,640),p=p)
    if tm>=th-.03:
        px,py=cam.to(170,-300,-20); impact(c,px,py,(tm-th+.03)/.30,360)
    if tm>=th:   # thrown straight past the lens
        v=(tm-th)/.62; z=lerp(0,-1150,e_in(clamp(v))*.4+clamp(v)*.6); 
        if v<1: shot_actor(c,cam,z,FRIEND2,250+260*v,-60-720*v+520*v*v,1.,rot=620*v,rim=('#ffd070',1.,1,-1),flip=-1,sh=0,blur=3+16*v*v,ua1=140,fa1=20,ua2=-130,fa2=-20,th1=50,sh1=-60,th2=-60,sh2=-30,eye=1.15,mouth=1.,t=tm)
    return dict(bloom=.7,exp=1.04+hit(tm,th,.3,.08),con=.30,warm=.08,vig=(.5,.45,.92,.72,'#1a0408'),ab=8*hit(tm,th,1,.08),mb=(60*hit(tm,t2[8]-.06,1,.07),0))
@shot(t2[13]-.05,t2[18]-.08)
def s08(c,cam,tm,lt,u):
    cam.zoom=lerp(1.0,1.14,e_out(u)); cam.y=lerp(-150,-190,u); cam.x=lerp(-20,10,u); cam.roll=lerp(-2,1,u); hand_cam(cam,tm,1,7)
    backdrop(c,cam,sky(*SKR,seed=4)); plane(c,cam,1200,60,-250,disc(330,('#ffd9a0','#ff8a3a','#c8381c')),1.3,tm*8); plane(c,cam,800,0,G0+40,hills(5,'#6a1c24','#34101a'),1.4,paint=haze('#e0602c',.25))
    for x,z in((-560,500),(600,480)): plane(c,cam,z,x,G0+40,banner('#7a1a2a'),1.3,2*math.sin(tm*2+x))
    plane(c,cam,60,0,G0+16,groundstrip('#7a2a22'),1.); heap(c,cam,tm)
    y=-150+6*math.sin(tm*1.4); s_=ss(t2[15]-.1,t2[15]+.5,tm)
    p=dict(lean=10+4*s_,head=lerp(4,14,s_),look=(.6,.5),eye=lerp(.75,.42,s_),brow=-.2,mood=-1.2,mouth=.55*math.sin(math.pi*ss(t2[14],t2[17],tm)),ua1=52,fa1=112,ha1=0,hand1='fist',ua2=-14,fa2=40,hand2='fist',th1=82,sh1=-78,th2=60,sh2=-66,ft1=0,wind=-.15,t=tm)
    shot_actor(c,cam,0,KAAL,-20,y,1.,rim=('#ffd070',1.,0,-1),p=p)
    # one shield slides down the heap and rolls away
    v=clamp((tm-t2[14])/1.2); x=lerp(170,640,v*v); plane(c,cam,-90,x,lerp(170,G0-96,e_out(clamp(v*1.6))),sp_shield('#8c2a24','#f2b233'),.8,v*v*620)
    embers(c,W,H,tm,40,4,a=.8); return dict(bloom=.7,exp=1.04,con=.30,warm=.06,vig=(.5,.45,.92,.74,'#1a0408'))
def heap(c,cam,t):
    g=rng('heap'); 
    for i in range(34):
        r=i/34; x=(g.random()-.5)*(960-640*r)*1.05; yy=G0+10-470*r*(1-abs(x)/760)-g.random()*40; k=g.integers(0,4); z=60-150*r*g.random()
        if k<2: plane(c,cam,z,x,yy,sp_shield(('#2f6f73','#8c2a24','#5a3a6a')[i%3],GOLD),.72,g.uniform(-40,40),paint=haze('#40101a',.18),sy=.72*g.uniform(.5,1))
        elif k==2: plane(c,cam,z,x,yy-60,sp_sword(),.95,g.uniform(100,260),paint=haze('#40101a',.15))
        else: plane(c,cam,z,x,yy,helmspr(i%3),.8,g.uniform(-60,60),paint=haze('#40101a',.18))

# ================================================================================================== Mathura, and the man who walks out alone
def mathura(c,cam,t,op=0.,arm=True,torch=1.,glowy=1.):
    backdrop(c,cam,sky(*SKM,holes=170,seed=2)); stars(c,cam,t,110,3,.55); mx,my=cam.to(-520,-640,2200); glow(c,mx,my,360,'#cfd8ff',.45); plane(c,cam,2200,-520,-640,moon(200),1.2)
    plane(c,cam,1700,0,G0+60,hills(1,'#4a2a56','#2c1a3e'),1.6,paint=haze('#3a2352',.35)); plane(c,cam,1150,0,G0+110,city(),1.75,paint=haze('#4a2a5a',.20))
    gx,gy=cam.to(0,G0-430,620); 
    if op>0: glow(c,gx,gy,700*op*cam.zoom,'#ffc45a',.55*op)
    cam.push(c,640); c.translate(0,G0+40); c.scale(1.55,1.55); c.drawRect(S.Rect.MakeLTRB(-150,-720,150,30),P('#1a0c1c')) ; 
    if op>0: c.drawRect(S.Rect.MakeLTRB(-150,-720,150,30),P('#ffffff',1,shader=lin((0,-720),(0,30),[rgb('#fff3c0',op),rgb('#ffb84a',op),rgb('#c8501c',op)])))
    for sd in(-1,1):   # two leaves swing inwards
        w=150*math.cos(op*1.35); c.save(); c.translate(sd*150,0); c.scale(-sd*w/150,1); put(c,doorleaf()); c.restore()
    put(c,gate()); c.restore()
@L_
def doorleaf():
    def f(c): leather(c,rrect(0,-740,150,30,3),'#7a3f2a',4,dot=(10,20,2.8)); [band(c,(0,y),(150,y),20,GOLD,RED,'tri') for y in range(-690,20,115)]; [rosette(c,75,y+58,26,(GOLD,RED,GOLD),9) for y in range(-690,-40,115)]
    return make(-6,-750,156,36,1.2,f)
@shot(t2[18]-.08,t2[28]-.10)
def s09(c,cam,tm,lt,u):
    op=ss(t2[25]-.05,t2[27]+.1,tm); cam.z=kf(tm,[(t2[18]-.1,-1250),(t2[20],-820,'out'),(t2[25],-420,'lin'),(t2[28],140,'inn')]); cam.y=kf(tm,[(t2[18]-.1,-420),(t2[20],-250,'out'),(t2[28],-120,'io')]); cam.zoom=1.12; cam.roll=kf(tm,[(t2[18]-.1,-5),(t2[20],-1,'out'),(t2[28],1.,'lin')]); hand_cam(cam,tm,1,9)
    mathura(c,cam,tm,op); r=ss(t2[22]-.15,t2[24],tm)
    army(c,cam,tm,[(420,8),(220,8),(20,8)],y0=G0+130,hz='#3a1c3e',march=.35)
    pts=[]
    for j in range(12):
        sd=-1 if j%2 else 1; k=j//2; z=430-k*150; x=sd*(210+k*105); g=clamp(r*7-k); 
        if g>0: pts.append((x,G0-150+k*14,z,150*e_back(clamp(g)))) 
    torches(c,cam,tm,pts); army(c,cam,tm,[(-200,7),(-460,6)],y0=G0+150,hz='#2a1430',march=.35)
    return dict(bloom=.9,exp=1.08+.06*op,con=.26,warm=-.02,vig=(.5,.48,.92,.70,'#07061a'),zoomblur=.04*ss(t2[27],t2[28],tm))
TAGS.append((t2[20]-.05,t2[25]-.05,'MATHURA',540,300,100,'#7a2f5a'))
@shot(t2[28]-.10,t2[31]-.06)
def s10(c,cam,tm,lt,u):
    cam.zoom=lerp(1.02,1.12,e_out(u)); cam.y=lerp(-150,-190,u); cam.roll=lerp(1.5,0,u); hand_cam(cam,tm,.7,4); mathura(c,cam,tm,1.)
    x,y=cam.to(0,-420,300); glow(c,x,y,760,'#ffd27a',.60); rays(c,x,y,tm,28,0,1500,'#ffe6a0',.16); halo(c,cam,tm,0,-430,260,360)
    v=clamp(lt/(t2[31]-t2[28])); z=lerp(420,0,e_out(v)); st=math.sin(tm*7.2); k=ss(0,.35,lt)
    p=alive(pose(tm,[(t2[28]-.1,dict(ua1=12,fa1=22,ua2=-10,fa2=18,hand1='open',hand2='open',head=1,mood=1,look=(.5,0))),(t2[31],dict(ua1=26,fa1=30,ua2=-20,fa2=22,hand1='palm',hand2='palm',head=-2),'io')]),tm,20,.7); d=1-ss(.7,1.,v); p.update(th1=16+20*st*d,sh1=-6-26*max(0,-st)*d,th2=-16-20*st*d,sh2=-4-26*max(0,st)*d,wind=-.18+.08*math.sin(tm*2),garl=10*math.sin(tm*3))
    shot_actor(c,cam,z,KRISHNA,0,-30-10*abs(st)*d,1.,rim=('#ffeab0',1.,0,-1),mul=mul3((.30,.26,.42),(1.05,1.02,1.05),k),sh=.4,p=p)
    army(c,cam,tm,[(-120,2)],y0=G0+190,hz='#2a1430',march=0) if 0 else None
    for sd in(-1,1):
        for j in range(3): plane(c,cam,-140-j*130,sd*(470+j*90+90*e_out(u)),G0+170+j*24,soldier(j),-.92*sd,paint=haze('#1c0c26',.45),sy=.92)
    embers(c,W,H,tm,36,7,'#ffd98a',a=.8); return dict(bloom=1.,exp=1.08,con=.26,warm=.05,vig=(.5,.42,.92,.70,'#0a0618'))
def halo(c,cam,t,x,y,r,z=60,col='#ffd86a',a=1.):
    px,py=cam.to(x,y,z); k=cam.k(z); R=r*k
    for i in range(24): b=tau*i/24+t*.25; q=sp([(px+math.cos(b-.10)*R*.98,py+math.sin(b-.10)*R*.98,1),(px+math.cos(b)*R*1.22,py+math.sin(b)*R*1.22,1),(px+math.cos(b+.10)*R*.98,py+math.sin(b+.10)*R*.98,1)]); c.drawPath(q,P('#f2a02c',a)); c.drawPath(q,P(INK,.6*a,2.4*k))
    c.drawCircle(px,py,R,P(col,a)); c.drawCircle(px,py,R,P('#ffffff',a,shader=rad((px,py),R,[rgb('#fff6d0',a),rgb('#ffe08a',.8*a),rgb('#f0a83a',.9*a)]))); c.drawCircle(px,py,R,P(INK,.85*a,4*k))
    for j,m in((.90,40),(.80,28)): [c.drawCircle(px+math.cos(tau*i/m-t*.2)*R*j,py+math.sin(tau*i/m-t*.2)*R*j,(5 if j==.9 else 7)*k,P('#b8541c',a)) for i in range(m)]
@shot(t2[31]-.06,t2[40]-.10)
def s11(c,cam,tm,lt,u):
    g=t2[35]-.16; hx,hy=330,-170; w=ss(g-.10,g+.30,tm)
    cam.zoom=kf(tm,[(t2[31]-.1,1.72),(g-.1,1.95,'lin'),(g+.30,1.62,'io'),(t2[40],1.74,'lin')]); cam.x=kf(tm,[(t2[31]-.1,378),(g-.1,392,'lin'),(g+.30,10,'io'),(t2[40],0,'lin')]); cam.y=kf(tm,[(t2[31]-.1,-400),(g-.1,-385,'lin'),(g+.30,-205,'io'),(t2[40],-150,'lin')]); cam.roll=kf(tm,[(t2[31]-.1,-3),(g-.1,-1,'lin'),(g+.30,2,'io'),(t2[40],0,'lin')]); hand_cam(cam,tm,.6,6)
    backdrop(c,cam,sky(*SKM,holes=170,seed=2)); plane(c,cam,1100,0,G0+110,city(),2.0,paint=haze('#4a2a5a',.35)); x,y=cam.to(0,-430,260); glow(c,x,y,900,'#ffd27a',.50); halo(c,cam,tm,0,-430,300,260)
    p=alive(pose(tm,[(t2[31]-.1,dict(ua1=58,fa1=36,hand1='palm',ha1=6,ua2=-16,fa2=24,mood=1,head=1,look=(.6,.4))),(t2[33],dict(ua1=68,fa1=36,ha1=26),'io'),(g,dict(ua1=66,fa1=38,ha1=20),'io'),(t2[40],dict(ua1=24,fa1=34,ha1=0),'io')]),tm,21,.6); p.update(wind=-.12+.08*math.sin(tm*1.8),garl=8*math.sin(tm*1.6)); gh=1-ss(t2[34]-.02,t2[34]+.34,tm); gr_=p['ua1']+p['fa1']+p['ha1']-p['lean']; p['prop1']=(lambda c:ghost(c,gh,tm,gr_+172)) if gh>0 else None; shot_actor(c,cam,0,KRISHNA,0,-30,1.,rim=('#ffeab0',1.,-1,-.6),sh=.4,p=p,pad=(700,900,760,640))
    # lotus petals drifting on three depths
    gr=rng('petal')
    for i in range(34):
        a,b,z_,r,q=gr.random(5); z=-520+900*z_; X=((a+tm*.05*(1+q))%1.-.5)*1700; Y=((b+tm*(.09+.06*r))%1.-.5)*2300; px,py=cam.to(X+40*math.sin(tm*1.4+q*9),Y,z); kk=cam.k(z)
        with at(c,px,py,q*360+tm*50*(1 if q>.5 else -1),kk*(.55+.45*math.sin(tm*2+q*7)),kk): put(c,petal(i%3),haze('#ffd98a',.0)) if z>-250 else put(c,blurredpetal(i%3))
    return dict(bloom=.9,exp=1.07,con=.26,warm=.04,vig=(.5,.45,.9,.70,'#0a0618'),mb=(70*math.exp(-((tm-g-.08)/.10)**2),0))
def ghost(c,a,tm,rot):
    q=sp([(-13,20,1),(13,20,1),(24,190),(20,330),(-14,440,1),(-26,330),(-18,190)])
    with at(c,4,20-40*(1-a),rot-14*(1-a),.92+.2*(1-a)):
        c.drawPath(q,P('#ffe9b0',.22*a)); pt=P('#fff3c8',.95*a,5); pt.setPathEffect(S.DashPathEffect.Make([16,12],tm*40)); c.drawPath(q,pt); pt=P('#fff3c8',.95*a,9); pt.setPathEffect(S.DashPathEffect.Make([16,12],tm*40)); c.drawLine(-46,18,46,18,pt); c.drawLine(0,16,0,-34,pt)
@L_
def petal(v):
    def f(c): q=sp([(0,-34,1),(20,-10),(16,20),(0,34,1),(-16,20),(-20,-10)]); c.drawPath(q,P(('#f3a7b5','#ffdfe4','#e2557b')[v])); c.drawPath(q,P(INK,1,3)); c.drawLine(0,-24,0,24,P(INK,.4,2))
    return make(-26,-40,26,40,1.6,f)
@L_
def blurredpetal(v): return blurred(petal(v),7)
@shot(t2[40]-.10,A('c3',0)-.08)
def s12(c,cam,tm,lt,u):
    go=t2[42]+.02; bh=t2[43]-.05; cam.zoom=kf(tm,[(t2[40]-.1,.86),(go,.93,'lin'),(bh,.96,'io'),(bh+.5,.90,'out')]); cam.x=kf(tm,[(t2[40]-.1,-20),(go,-14,'lin'),(bh+.1,-10),(bh+.7,70,'io')]); cam.y=-120; cam.roll=kf(tm,[(go,0),(bh+.2,-2.5,'io')]); hand_cam(cam,tm,.8,9); shake(cam,tm,bh,14)
    backdrop(c,cam,sky(*SKM,holes=170,seed=2)); mx,my=cam.to(40,-560,2200); glow(c,mx,my,420,'#cfd8ff',.5); plane(c,cam,2200,40,-560,moon(230),1.3); plane(c,cam,1500,0,G0+110,city(),1.5,paint=haze('#4a2a5a',.35)); plane(c,cam,900,0,G0+70,hills(1,'#4a2a56','#2c1a3e'),1.4,paint=haze('#3a2352',.2)); army(c,cam,tm,[(620,8),(420,7)],y0=G0+60,hz='#3a1c3e',march=0,k0=.1); plane(c,cam,60,0,G0+16,groundstrip('#4a2c4e'),1.)
    lx,ly=cam.to(-330,-300,60); glow(c,lx,ly,640,'#ff4a24',.30); lx,ly=cam.to(330,-300,60); glow(c,lx,ly,640,'#5a9cff',.30)
    k=pose(tm,[(t2[40]-.1,dict(ua1=30,fa1=70,ua2=-20,fa2=70,hand1='fist',hand2='fist',lean=4,head=4,brow=1.3,mood=-1.2,look=(.9,0),mouth=.2)),(go,dict(),'lin'),(bh+.10,dict(brow=-.8,browy=1.6,eye=1.15,head=-6,mouth=.15,lean=-3,hand1='open',ua1=20,fa1=40),'back'),(bh+.45,dict(head=9,look=(1.,-.2)),'io'),(bh+.8,dict(head=-3,brow=1.2,mouth=1.),'io')]); k['wind']=-.2+.06*math.sin(tm*2); shot_actor(c,cam,0,KAAL,-330,-77,1.,rim=('#ff7a4a',1.,1,-.6),sh=.4,p=alive(k,tm,3,.7))
    turn=ss(go-.05,go+.20,tm); fl=lerp(-1,1,turn); fl=fl if abs(fl)>.12 else .12*(1 if fl>=0 else -1)
    rn,bob=run(tm-go,2.7,ss(go+.12,go+.35,tm)); q=pose(tm,[(t2[40]-.1,dict(ua1=14,fa1=22,ua2=-10,fa2=18,hand1='open',hand2='open',mood=1.1,look=(.7,0),head=0)),(go,dict(head=-3),'io')]); q=alive(q,tm,22,.6)
    if tm>go+.12: a=ss(go+.12,go+.35,tm); q.update({kk:lerp(q[kk],v,a) for kk,v in rn.items() if not isinstance(v,str)})
    q.update(flip=fl,wind=-.15-.75*ss(go+.1,go+.6,tm),garl=-26*ss(go+.1,go+.6,tm)+8*math.sin(tm*9)); x=300+1500*e_in(clamp((tm-go-.12)/1.0))*1.2; shot_actor(c,cam,-20,KRISHNA,x,-30+bob*ss(go+.12,go+.35,tm),1.,rim=('#bcd4ff',1.,-1,-.6),sh=.4,p=q)
    for i,dt in enumerate((.18,.40,.62)): px,py=cam.to(300+1500*e_in(clamp(dt/1.0))*1.2-90,G0+4,-30); puff(c,px,py,(tm-go-.12-dt)/.6,130,'#a98a9a',9,i)
    return dict(bloom=.8,exp=1.06,con=.28,warm=-.02,vig=(.5,.45,.92,.72,'#07061a'),mb=(60*math.exp(-((A('c3',0)-.08-tm)/.09)**2),0))
# ================================================================================================== the chase
t3=[A('c3',i) for i in range(28)]; V0=1500
def chase(tm): return (tm-t3[0])*V0
@shot(t3[0]-.08,t3[2]-.05)
def s13(c,cam,tm,lt,u):
    X=chase(tm); cam.x=X+30; cam.y=-130; cam.zoom=kf(tm,[(t3[0]-.1,.70),(t3[2],.78,'lin')]); cam.roll=-2.2; hand_cam(cam,tm,1.4,3); runworld(c,cam,tm,.05)
    p,b=run(tm,3.0); p.update(wind=-1.+.12*math.sin(tm*14),garl=-34+9*math.sin(tm*15),mood=1.1,look=(.8,0),head=-4,hand1='open',hand2='open',t=tm); shot_actor(c,cam,0,KRISHNA,X+430,-30+b,1.,rim=('#fff0c0',1.,.3,-1),sh=.35,p=p)
    p,b=run(tm+.13,2.8); p.update(wind=-.95+.12*math.sin(tm*12),lean=20,ua1=96+8*math.sin(tm*9),fa1=14,ua2=72+9*math.sin(tm*8),fa2=22,hand1='open',hand2='open',brow=1.3,mood=-1.3,mouth=.6,head=2,look=(1.,0),t=tm); shot_actor(c,cam,-30,KAAL,X-400+30*math.sin(tm*2.3),-77+b,1.,rim=('#ffd070',1.,.3,-1),sh=.35,p=p)
    for i in range(5): k=((tm*3+i/5)%1.); px,py=cam.to(X-520-V0*.33*k*.6,G0+4,-40); puff(c,px,py,k,95,'#e0b070',7,i,.55)
    runfront(c,cam,tm,.05); return dict(bloom=.55,exp=1.0,con=.28,warm=.08,vig=(.5,.45,.92,.62,'#4a1a08'),mb=(whip(tm,t3[0]-.08,None,.12,80),0))
@shot(t3[2]-.05,t3[9]-.06)
def s14(c,cam,tm,lt,u):
    """his fingers and the edge of the cape: day burns down to night behind them"""
    X=chase(tm); g=t3[8]+.10; cam.x=X+kf(tm,[(t3[2]-.1,130),(g,190,'io'),(t3[9],230)]); cam.y=-215; cam.zoom=kf(tm,[(t3[2]-.1,1.0),(t3[6],1.16,'lin'),(g,1.42,'io'),(t3[9],1.12,'out')]); cam.roll=kf(tm,[(t3[2]-.1,2),(g,-2.5,'io')]); hand_cam(cam,tm,1.2,5); shake(cam,tm,g,22)
    tod=kf(tm,[(t3[2]-.1,.15),(t3[9],1.12,'lin')]); runworld(c,cam,tm,tod,mid=False); gap=kf(tm,[(t3[2]-.1,800),(t3[6],700,'io'),(g,610,'io'),(g+.28,860,'out'),(t3[9],880)])
    p,b=run(tm,3.0); p.update(wind=-1.05+.10*math.sin(tm*13),garl=-34,mood=1.1,look=(.8,0),head=-3,hand1='open',hand2='open',t=tm); shot_actor(c,cam,20,KRISHNA,X-120+gap,-30+b,1.,rim=('#fff0c0',1.,.3,-1),sh=.35,p=p)
    cl=ss(t3[6],g,tm)-1.6*ss(g,g+.2,tm); p,b=run(tm+.13,2.8,.9); p.update(wind=-.95,lean=lerp(20,30,clamp(cl)),ua1=100+4*cl+3*math.sin(tm*9),fa1=lerp(18,-4,clamp(cl)),ha1=0,ua2=70,fa2=24,hand1='open' if tm<g else 'fist',hand2='open',brow=1.3,mood=-1.3 if tm<g else -1.6,mouth=.4+.5*(tm>g),head=4,look=(1.,0),t=tm); shot_actor(c,cam,-30,KAAL,X-330,-77+b*.8,1.,rim=('#ffd070',1.,.3,-1),sh=.35,p=p,pad=(620,880,820,640))
    runfront(c,cam,tm,tod); return dict(bloom=.6,exp=1.0+hit(tm,g,.15,.1),con=.28,warm=.08,vig=(.5,.45,.92,.66,'#2a0a10'))
@shot(t3[9]-.06,t3[15]-.10)
def s15(c,cam,tm,lt,u):
    X=chase(tm); cam.x=X+90; cam.zoom=kf(tm,[(t3[9]-.1,1.55),(t3[11],1.38,'out'),(t3[15],1.52,'lin')]); cam.y=-370; cam.roll=kf(tm,[(t3[9]-.1,-3),(t3[15],2,'lin')]); hand_cam(cam,tm,1.5,5); shake(cam,tm,t3[11],20,.5)
    tod=kf(tm,[(t3[9]-.1,1.02),(t3[15],1.30,'lin')]); runworld(c,cam,tm,tod,mid=True); m=say(tm,1.1) if tm>t3[11]-.1 else .15
    p,b=run(tm+.13,2.8,.8); p.update(wind=-.95,lean=14,head=-9*m+2,mouth=m,brow=1.3,mood=-1.2,look=(1.,-.1),ua1=120-20*m,fa1=30,hand1='fist',ua2=30,fa2=80,t=tm); shot_actor(c,cam,0,KAAL,X-60,-77+b*.7,1.,rim=('#ffb05a',1.,.5,-1),sh=.35,p=p)
    for i in range(5):   # the shout, as rings of cut hide
        q=(tm*2.6+i/5)%1.; al=min(1.,m*2.2)*(1-q); px,py=cam.to(X+150,-455,-10); R=(60+520*q)*cam.zoom
        if al>.05 and tm>t3[11]-.05: a0=S.Rect.MakeLTRB(px-R*.55,py-R*.8,px+R,py+R*.8); c.drawArc(a0,-42,84,False,P(INK,al,30*(1-q)+10)); c.drawArc(a0,-42,84,False,P('#ffd25e',al,20*(1-q)+5))
    runfront(c,cam,tm,tod); return dict(bloom=.7,exp=1.03,con=.28,warm=.08,vig=(.5,.42,.92,.70,'#1a0614'))
@shot(t3[15]-.10,t3[21]-.08)
def s16(c,cam,tm,lt,u):
    X=chase(tm); cam.x=X+10; cam.zoom=kf(tm,[(t3[15]-.1,1.12),(t3[21],1.36,'io')]); cam.y=kf(tm,[(t3[15]-.1,-260),(t3[21],-350,'io')]); cam.roll=kf(tm,[(t3[15]-.1,2),(t3[21],-1,'io')]); hand_cam(cam,tm,.9,4)
    tod=kf(tm,[(t3[15]-.1,1.55),(t3[21],1.95,'lin')]); runworld(c,cam,tm,tod); lk=t3[17]+.10; h=lerp(1,-1,ss(lk,lk+.16,tm)); h=h if abs(h)>.15 else .15*(1 if h>=0 else -1); bk=clamp(-h)
    p,b=run(tm,2.5,.92); p.update(wind=-.85+.10*math.sin(tm*11),garl=-24+8*math.sin(tm*12),mood=lerp(.6,1.6,bk),look=(.9,.1),head=lerp(-3,4,bk),hf=h,hand1='open',hand2='open',lean=11,t=tm); x,y=cam.to(X+30,-430,40); glow(c,x,y,560*cam.zoom,'#8fb6ff',.38); shot_actor(c,cam,0,KRISHNA,X,-30+b,1.,rim=('#cfe0ff',1.,-.6,-1),mul=(.92,.95,1.06),sh=.35,p=p)
    p,b=run(tm+.13,2.6); p.update(lean=20,ua1=96,fa1=14,ua2=70,fa2=22,wind=-.9,mouth=.7,mood=-1.3,brow=1.2,t=tm); shot_actor(c,cam,560,KAAL,X-560,20+b,1.,rim=('#9fb8ff',.7,-.6,-1),mul=(.42,.42,.66),sh=.2,blur=3.2,p=p)
    runfront(c,cam,tm,tod,.8); return dict(bloom=.8,exp=1.06,con=.24,warm=-.10,vig=(.5,.42,.92,.70,'#05071c'))
@L_
def jawmount():
    """the mountain whose cave is an open mouth"""
    def f(c):
        q=sp([(-900,420,1),(-820,120),(-690,-120),(-560,-210),(-430,-430),(-300,-520),(-160,-760),(0,-860),(150,-780),(290,-560),(430,-470),(560,-240),(720,-110),(830,130),(900,420,1)]); m=sp([(-250,424,1),(-300,180),(-250,-60),(-120,-180),(20,-206),(150,-170),(260,-40),(290,180),(240,424,1)]); leather(c,cut(q,m),'#2a2a5e',6,dot=(18,32,3.6),deco=lambda c:[c.drawPath(sp([(-880+i*120,380-abs(7-i)*8),(-760+i*110,60-abs(7-i)*10),(-600+i*88,-200)],False),P(INK,.4,6)) for i in range(15)])
        for i in range(8): x=-226+i*66; L=(120 if i%2 else 78); y=-150+abs(3.5-i)**2*13; leather(c,sp([(x-26,y-26,1),(x+26,y-26,1),(x+6,y+L*.6),(x,y+L,1),(x-7,y+L*.6)]),'#3a3a78',4,dot=(7,13,2))
        for i in range(6): x=-190+i*76; leather(c,sp([(x-28,424,1),(x-6,350),(x,320-20*(i%2),1),(x+8,350),(x+28,424,1)]),'#3a3a78',4)
        for s in(-1,1): e=sp([(s*150-70,-330,1),(s*150-10,-372),(s*150+62,-338,1),(s*150,-300)]); c.drawPath(e,P('#0a0c26')); c.drawPath(e,P(INK,1,5)); c.drawCircle(s*150,-334,13,P('#8fb4ff',.9))
    return make(-930,-880,930,440,.9,f)
@shot(t3[21]-.08,A('c4',0)-.06)
def s17(c,cam,tm,lt,u):
    e=e_io(clamp(lt/2.0)); cam.zoom=lerp(1.75,.98,e); cam.y=lerp(180,-90,e); cam.x=lerp(-150,60,e); cam.roll=lerp(-3,0,e); hand_cam(cam,tm,.6,4)
    backdrop(c,cam,sky(*RSKY[2],holes=220,seed=9)); mx,my=cam.to(-60,-720,1900); glow(c,mx,my,560,'#b9c8ff',.5); plane(c,cam,1900,-60,-720,moon(230),1.6); plane(c,cam,1500,0,G0-20,hills(1,'#2f3270','#1c1f4c'),1.7,paint=haze('#3a3f8a',.25)); plane(c,cam,900,190,100,jawmount(),1.12,paint=haze('#3a3f8a',.10))
    gx,gy=cam.to(190,300,860); glow(c,gx,gy,190,'#6f8cff',.25); plane(c,cam,300,0,250,ridgeline(),1.)
    X=lerp(-560,130,lt/ (A('c4',0)-t3[21])); 
    def yy(x): return 250+ridge_y(x)
    for nm,dx,sc,f_,o in(('KRISHNA',150,.150,2.7,0.),('KAAL',-20,.150,2.6,.13)):
        p,b=run(tm+o,f_); x=X+dx; p.update(wind=-.9,t=tm,lean=14 if dx>0 else 20); 
        if dx<0: p.update(ua1=96,fa1=14,ua2=70,fa2=22)
        shot_actor(c,cam,290,globals()[nm],x,yy(x)-470*sc*(1.1 if dx<0 else 1)+b*sc,sc,rim=('#dfe8ff',1.,-.5,-1),mul=(.75,.78,1.05),sh=.2,p=p)
    # the trail of footprints he is laying
    for i in range(26):
        x=X+110-i*30
        if x>-620: px,py=cam.to(x,yy(x)+9+4*(i%2),288); c.drawPath(oval(px,py,6.5*cam.zoom,2.6*cam.zoom),P('#ffe08a',clamp(1.-i/26)))
    plane(c,cam,-420,-520,G0+170,soft('bush',9,2),1.5,paint=haze('#05071c',.45,(.3,.32,.55))); plane(c,cam,-460,560,G0+190,soft('bush',9,1),1.6,paint=haze('#05071c',.45,(.3,.32,.55)))
    return dict(bloom=.9,exp=1.12,con=.24,warm=-.12,vig=(.5,.46,.92,.68,'#05071c'))
def ridge_y(x): return 34*math.sin(x*.006+.6)+14*math.sin(x*.017)-x*.05
@L_
def ridgeline():
    def f(c): leather(c,sp([(x,ridge_y(x),1 if x in(-1300,1300) else 0) for x in range(-1300,1301,100)]+[(1300,1100,1),(-1300,1100,1)]),'#1d2052',6,dot=(16,30,3.4),deco=lambda c:[c.drawPath(sp([(x,y),(x+70,y-18),(x+170,y+4)],False),P(INK,.45,5)) for y in range(90,1000,70) for x in range(-1300+(y//70%2)*110,1300,230)])
    return make(-1310,-140,1310,1100,.7,f)

# ================================================================================================== c4  the cave
t4=[A('c4',i) for i in range(30)]
@shot(A('c4',0)-.06,t4[3]-.10)
def s18(c,cam,tm,lt,u):
    v=lt/(t4[3]-t4[0]); cam.z=lerp(-500,2750,v**1.15); cam.roll=lerp(-7,5,v)+fbm(tm*1.2,3)*2; cam.zoom=1.05; cam.y=lerp(60,-30,v)+16*math.sin(tm*9); cam.x=40*math.sin(tm*2.1)
    c.clear(rgb('#05060f')); q=Cam(W,H,cam.x,cam.y,0,1,cam.roll); 
    for j in range(7)[::-1]:
        z=j*520+300; rel=z-cam.z
        if rel<-1150: continue
        col=('#4a4788','#3a3772','#46428a')[j%3]; k=cam.k(z); d=clamp(rel/3300); s_=rockframe(1+j%3,col,((20,-160,430,620),(0,-60,500,730),(0,-40,520,860))[j%3],edge='#8fb4ff' if j%2 else None)
        if j==6: x,y=cam.to(0,-40,z+300); glow(c,x,y,1200*k,'#7f9cff',.55)
        sc_=max(1.25,1560/(1700*k)); p=haze('#5a78e0',.42*d,mul3((.30,.30,.42),(1.05,1.05,1.15),clamp(d*2.2))); p.setAlphaf(clamp((rel+1150)/420)); plane(c,cam,z,60*math.sin(j*1.9),30*math.cos(j*2.3),s_,sc_*(1 if j%2 else -1),(j%3-1)*5,paint=p,sy=sc_)
    # a flick of the orange cape, just ahead, turning into the dark
    v2=clamp((tm-t4[0]+.05)/1.05)
    if v2<1:
        rn,b=run(tm,2.6); rn.update(wind=-.9,garl=-24,t=tm,look=(.6,0),mood=1); z=cam.z+lerp(900,1900,v2); shot_actor(c,cam,z,KRISHNA,lerp(-60,420,e_in(v2)),20+b,1.,rim=('#bcd0ff',1.,-1,-.5),mul=(.55,.58,.85),sh=0,alpha=1-ss(.75,1,v2),p=rn)
    return dict(bloom=.7,exp=1.08,con=.26,warm=-.1,zoomblur=.035,vig=(.5,.48,.80,.90,'#02030a'),fade=ss(.86,1.,u)*.5)
@shot(t4[3]-.10,t4[8]-.10)
def s19(c,cam,tm,lt,u):
    cam.zoom=lerp(.70,.86,e_io(u)); cam.x=lerp(110,150,u); cam.y=lerp(-150,-40,e_io(u)); hand_cam(cam,tm,.6,4)
    cave(c,cam,tm,lit=0,moonb=1.); moonbeam(c,cam,tm,.62); bedrock(c,cam,tm,150,235,cover=1,br=1.7); moonbeam(c,cam,tm,.16,150,-560,-5); motes(c,W,H,tm,46,2,'#cfdcff',.55); cavefront(c,cam,tm,0)
    return dict(bloom=.85,exp=lerp(.75,1.12,ss(0,.5,lt)),con=.24,warm=-.12,vig=(.5,.55,.88,.78,'#04061a'))
def torchprop(tm,p,s=0):
    rot=p['ua1']+p['fa1']+p['ha1']-p['lean']
    def f(c):
        with at(c,2,16,rot+6): 
            with at(c,0,0,180): put(c,sp_stick())
            flame(c,0,-176,190,104,tm,s)
    return f
def wallshadow(c,cam,A_,x,y,sc,z,p,a=.5,dx=0,dy=0):
    """his shadow, huge on the rock"""
    shot_actor(c,cam,z,A_,x+dx,y+dy,sc,rim=None,sh=0,mul=(0,0,0),hz=('#0a0614',0.),blur=9,alpha=a,p=p)
@shot(t4[8]-.10,t4[10]-.08)
def s20(c,cam,tm,lt,u):
    cam.zoom=lerp(1.24,1.34,u); cam.x=lerp(-150,-130,u); cam.y=-330; cam.roll=lerp(-3,-1,u); hand_cam(cam,tm,.8,6)
    cave(c,cam,tm,lit=.9,moonb=.5); lau=clamp(.35+.65*abs(math.sin((tm-t4[9])*tau*3.1)))*(tm>t4[9]-.05); 
    p=pose(tm,[(t4[8]-.1,dict(ua1=70,fa1=74,ha1=-140+0,hand1='fist',ua2=-20,fa2=60,hand2='fist',head=2,lean=2,brow=.9,mood=.4,look=(.9,.4))),(t4[9],dict(),'io'),(t4[9]+.22,dict(head=-13,lean=-6,mood=1.5,brow=.4,eye=.55),'back')]); p['mouth']=.95*lau; p['head']+=-4*lau; p['lean']+=-2*lau; p.update(wind=-.12,t=tm); p['ha1']=0
    p['prop1']=torchprop(tm,p); wallshadow(c,cam,KAAL,120,-20,1.55,560,{**p,'prop1':None},.55,60*math.sin(tm*3)*.2); lx,ly=cam.to(130,-640,-20); glow(c,lx,ly,900,'#ff8a34',.42+.07*fbm(tm*11,1))
    shot_actor(c,cam,0,KAAL,-190,-77+10*lau,1.,rim=('#ffb25a',1.,1,-.8),sh=.4,p=p,pad=(700,1100,760,640)); cavefront(c,cam,tm,.8)
    return dict(bloom=.9,exp=1.05+.04*fbm(tm*12,2),con=.28,warm=.10,vig=(.5,.42,.88,.76,'#0a0410'))
@shot(t4[10]-.08,t4[13]-.08)
def s21(c,cam,tm,lt,u):
    cam.zoom=lerp(.80,.88,e_io(u)); cam.x=lerp(30,20,u); cam.y=-90; cam.roll=lerp(1.5,0,u); hand_cam(cam,tm,.8,3)
    cave(c,cam,tm,lit=.8,moonb=.8); moonbeam(c,cam,tm,.25); m=say(tm,1.); st=clamp(lt/.95); w=math.sin(st*tau*1.0)
    p=alive(pose(tm,[(t4[10]-.1,dict(ua1=60,fa1=80,hand1='fist',ua2=-10,fa2=30,head=4,lean=5,brow=1.,mood=-.4,look=(.9,.6))),(t4[12],dict(ua2=74,fa2=8,hand2='point',lean=8,head=6),'io')]),tm,3,.6); p.update(mouth=m,wind=-.12,t=tm); d=1-st; p.update(th1=p['th1']+24*w*d,th2=p['th2']-24*w*d,sh1=-6-24*max(0,w)*d,sh2=-4-24*max(0,-w)*d); p['prop1']=torchprop(tm,p)
    x=lerp(-700,-430,e_out(st)); wallshadow(c,cam,KAAL,x+260,-90,1.5,560,{**p,'prop1':None},.45); lx,ly=cam.to(x+240,-560,-20); glow(c,lx,ly,820,'#ff8a34',.40+.07*fbm(tm*11,1)); bedrock(c,cam,tm,200,235,cover=1,br=1.7)
    shot_actor(c,cam,-20,KAAL,x,-77,1.,rim=('#ffb25a',1.,1,-.8),sh=.4,p=p,pad=(700,1100,760,640)); cavefront(c,cam,tm,.7)
    return dict(bloom=.9,exp=1.04+.04*fbm(tm*12,2),con=.27,warm=.08,vig=(.5,.5,.90,.74,'#0a0410'))
@shot(t4[13]-.08,t4[20]-.08)
def s22(c,cam,tm,lt,u):
    cam.zoom=kf(tm,[(t4[13]-.1,1.18),(t4[20],1.36,'lin')]); cam.x=lerp(10,60,u); cam.y=lerp(-190,-160,u); cam.roll=lerp(-2,2,u); hand_cam(cam,tm,.8,5)
    cave(c,cam,tm,lit=.9,moonb=.8); m=say(tm,1.); k=ss(t4[13],t4[15],tm)
    p=alive(pose(tm,[(t4[13]-.1,dict(ua1=60,fa1=80,hand1='fist',ua2=30,fa2=120,hand2='fist',lean=10,head=8,brow=.8,mood=.5,look=(.8,.9))),(t4[15],dict(lean=26,head=13,ua1=96,fa1=50,ua2=-28,fa2=92),'io'),(t4[17],dict(lean=30,head=17),'io'),(t4[19],dict(lean=22,head=4,brow=1.3,mood=-1.),'io')]),tm,3,.7); p.update(mouth=m,wind=-.1,t=tm); p['prop1']=torchprop(tm,p)
    wallshadow(c,cam,KAAL,-90,-120,1.6,560,{**p,'prop1':None},.45); bedrock(c,cam,tm,230,250,cover=1,br=1.7); lx,ly=cam.to(60,-560,-20); glow(c,lx,ly,860,'#ff8a34',.42+.07*fbm(tm*11,1))
    shot_actor(c,cam,-40,KAAL,-330,-60,1.,rim=('#ffb25a',1.,1,-.8),sh=.4,p=p,pad=(700,1100,820,640)); cavefront(c,cam,tm,.7)
    return dict(bloom=.9,exp=1.05+.04*fbm(tm*12,2),con=.27,warm=.10,vig=(.5,.48,.88,.76,'#0a0410'))
K4=t4[24]+.05
@shot(t4[20]-.08,t4[25]-.12)
def s23(c,cam,tm,lt,u):
    q=clamp((tm-t4[20])/(K4-t4[20])); cam.zoom=kf(tm,[(t4[20]-.1,.84),(K4-.12,1.06,'inn'),(K4,.98,'out'),(K4+.7,.90,'out')]); cam.x=kf(tm,[(t4[20]-.1,-60),(K4-.14,-215,'io'),(K4+.03,-70,'inn'),(K4+.8,30,'out')]); cam.y=kf(tm,[(t4[20]-.1,-60),(K4-.1,90,'io'),(K4+.6,-30,'out')]); cam.roll=kf(tm,[(t4[20]-.1,0),(K4-.12,8,'io'),(K4+.04,-9,'inn'),(K4+.9,-2,'out')]); hand_cam(cam,tm,.6+1.2*q,3); shake(cam,tm,K4,62,.55)
    cave(c,cam,tm,lit=.7,moonb=.8); ko=tm-K4
    p=pose(tm,[(t4[20]-.1,dict(ua1=20,fa1=60,hand1='fist',ua2=-20,fa2=70,hand2='fist',lean=6,head=6,brow=1.3,mood=-1.4,look=(.9,.7))),(K4-.42,dict(th1=-52,sh1=-88,ft1=-20,lean=22,ua1=62,fa1=66,ua2=-74,fa2=40,head=10,mouth=.3),'io'),(K4-.10,dict(th1=-58,sh1=-96,lean=24),'lin'),(K4,dict(th1=80,sh1=-4,ft1=18,lean=-22,ua1=-66,fa1=40,ua2=70,fa2=50,head=-6,mouth=1.),'inn'),(K4+.30,dict(th1=74),'lin'),(K4+.75,dict(th1=20,sh1=-10,lean=2,ua1=20,fa1=40,ua2=-20,fa2=40,mouth=.2,head=6,brow=.2),'io')]); p.update(wind=-.12-.5*pulse(tm,K4,.15),t=tm)
    bump=26*math.exp(-ko*7)*math.sin(ko*34) if ko>0 else 0; bedrock(c,cam,tm,210+bump,235-abs(bump)*.4,cover=1 if ko<0 else 0,br=1.7 if ko<0 else 0)
    shot_actor(c,cam,-30,KAAL,-425,-77,1.,rim=('#ffb25a',1.,1,-.8),sh=.4,p=p,pad=(700,900,760,640))
    if ko>=0:   # the blanket flies at the lens
        v=clamp(ko/.85); z=lerp(-10,-1050,e_in(v)*.75+v*.25); 
        if v<1: plane(c,cam,z,190+120*v,-50-620*math.sin(v*1.9)+260*v*v,bigblanket('#d9822a'),1.03,-16-160*v,sy=1.03*(.45+.55*abs(math.cos(v*5))))
        px,py=cam.to(-150,130,-60); impact(c,px,py,ko/.42,430*cam.zoom,seed=3); g=rng('chips')
        for i in range(40):
            a,r_,s_,h=g.random(4); an=-math.pi*a; d=ko*(500+1100*r_); x=-120+math.cos(an)*d; y=150+math.sin(an)*d+900*ko*ko; px,py=cam.to(x,y,-300*h); z_=(5+15*s_)*cam.zoom; 
            with at(c,px,py,a*900+ko*600): w_=poly([(-z_,-z_*.6),(z_*.8,-z_),(z_,z_*.7),(-z_*.5,z_)]); c.drawPath(w_,P('#7a73b8')); c.drawPath(w_,P(INK,1,2.5))
    lx,ly=cam.to(-640,-300,-20); glow(c,lx,ly,700,'#ff8a34',.34+.07*fbm(tm*11,1))
    return dict(bloom=.9,exp=1.04+.04*fbm(tm*12,2),con=.28,warm=.05,flash=hit(tm,K4,1.,.06),ab=12*hit(tm,K4,1,.14),vig=(.5,.5,lerp(.92,.66,q if ko<0 else 0),lerp(.74,.95,q if ko<0 else 0),'#07030c'),zoomblur=.05*hit(tm,K4,1,.12))
@shot(t4[25]-.12,A('c5',0)-.08)
def s24(c,cam,tm,lt,u):
    n=t4[28]; cam.zoom=kf(tm,[(t4[25]-.1,1.16),(n-.1,1.26,'lin'),(n+.25,1.44,'out'),(A('c5',0),1.50,'lin')]); cam.x=kf(tm,[(t4[25]-.1,430),(n,510,'io'),(A('c5',0),545)]); cam.y=kf(tm,[(t4[25]-.1,-140),(n,-110,'io')]); cam.roll=kf(tm,[(t4[25]-.1,-3),(A('c5',0),1,'lin')]); hand_cam(cam,tm,.5,3)
    cave(c,cam,tm,lit=.35,moonb=1.); moonbeam(c,cam,tm,.40,330)
    k=pose(tm,[(t4[25]-.1,dict(ua1=24,fa1=70,hand1='fist',ua2=-14,fa2=40,hand2='fist',lean=14,head=10,look=(.7,.9),brow=.9,mood=-.8)),(n-.05,dict(),'io'),(n+.18,dict(browy=1.8,brow=-.9,eye=1.18,head=-4,lean=6,mouth=.35,mood=-.6,hand1='open'),'back')]); k.update(wind=-.1,t=tm); shot_actor(c,cam,140,KAAL,150,-70,1.,rim=('#ffb25a',.9,-1,-.8),mul=(.78,.74,.92),sh=.3,blur=2.2,p=k)
    tw=max(0,math.sin((tm-A('c5',0)+.75)*22))*(tm>A('c5',0)-.75); bedrock(c,cam,tm,210,235,cover=0,br=1.2,pose_=dict(eye=.10*tw,browy=.8*tw,brow=.3*tw,bags=1.)); g=rng('fl')
    for i in range(26): a,b,r_,q=g.random(4); px,py=cam.to(60+a*760,-620+((b+tm*.16*(1+q))%1.)*860,-200+400*r_); c.drawCircle(px,py,2+4*q,P('#cfdcff',.55))
    return dict(bloom=.85,exp=1.10,con=.25,warm=-.08,vig=(.55,.5,.86,.78,'#04061a'))

# ================================================================================================== c5  who he was
t5=[A('c5',i) for i in range(31)]; SKP=(('#0c2f3a','#1b5f66','#5a9a7c','#e8b45a'),'#ffe9a8'); SKW=(('#2c1a4c','#74327a','#cc5c60','#f7b566'),'#ffd9a0')
@shot(A('c5',0)-.08,t5[4]-.08)
def s25(c,cam,tm,lt,u):
    b=t5[3]; cam.zoom=kf(tm,[(t5[0]-.1,1.9),(b,1.12,'out'),(t5[4],1.02,'lin')]); cam.y=kf(tm,[(t5[0]-.1,-420),(b,-190,'out'),(t5[4],-160,'lin')]); cam.roll=kf(tm,[(t5[0]-.1,7),(b,0,'out')]); hand_cam(cam,tm,.7,2); shake(cam,tm,b,14)
    backdrop(c,cam,sky(*SKP,seed=6)); x,y=cam.to(0,-420,500); rays(c,x,y,tm,26,0,2000,'#ffe08a',.24,.22); plane(c,cam,900,0,G0+90,city('#2f6f73','#7a9a6a'),1.35,paint=haze('#8fc0a0',.30))
    halo(c,cam,tm,0,-430,330*e_back(clamp(lt/.5)),240,'#ffd052'); 
    for sd in(-1,1): plane(c,cam,160,sd*470,G0+40,banner('#a92c22' if sd<0 else '#1f6a6c'),1.35,2.5*math.sin(tm*2.2+sd))
    plane(c,cam,60,0,G0+16,groundstrip('#7a5a34'),1.); p=alive(pose(tm,[(t5[0]-.1,dict(ua1=14,fa1=20,ua2=-34,fa2=112,hand1='fist',hand2='fist',head=-2,look=(.6,-.1),mood=.4,th1=18,th2=-18)),(b-.12,dict(ua1=30,fa1=30),'io'),(b+.12,dict(ua1=136,fa1=22,head=-6,mood=.8),'back')]),tm,1,.8); p.update(wind=-.45+.12*math.sin(tm*2.6)); p['prop1']=lambda c:at_draw(c,sp_sword(),0,14,180,1.08); p['prop2']=lambda c:at_draw(c,sp_shield(),0,20,0,1.0)
    shot_actor(c,cam,0,KING,0,-30,1.,rim=('#fff0b0',1.,0,-1),sh=.4,p=p,pad=(700,1200,760,640)); embers(c,W,H,tm,40,8,'#ffe08a',a=.8)
    return dict(bloom=.7,exp=1.02+hit(tm,b,.2,.12),con=.28,warm=.05,vig=(.5,.44,.92,.68,'#04161c'),mb=(0,60*math.exp(-(lt/.09)**2)))
TAGS.append((t5[3]-.06,t5[4]-.08,'RAJA MUCHUKUNDA',540,1240,84,'#1f6a6c'))
def warsky(c,cam,t,fl=0.):
    backdrop(c,cam,sky(*SKW,seed=8)); 
    for i,(z,x,y,v,s_) in enumerate(((1100,-560,-420,1,1.5),(980,620,-250,2,1.5),(760,-420,120,0,1.4),(700,520,260,1,1.4))): plane(c,cam,z,x+40*math.sin(t*.3+i),y,cloud(v,'#f3cfa0','#c86a6a'),s_,paint=haze('#7a3a62',.30))
def bolt(c,x0,y0,x1,y1,t,seed=0,a=1.):
    g=rng('bolt',seed,int(t*15)); pts=[(x0,y0)]; n=9
    for i in range(1,n): u=i/n; pts.append((lerp(x0,x1,u)+g.uniform(-46,46),lerp(y0,y1,u)+g.uniform(-14,14)))
    pts.append((x1,y1)); q=poly(pts,False); c.drawPath(q,P('#9fb8ff',.55*a,34,blur=16)); c.drawPath(q,P('#dfe8ff',a,12)); c.drawPath(q,P('#ffffff',a,5))
@shot(t5[4]-.08,t5[8]-.08)
def s26(c,cam,tm,lt,u):
    cam.zoom=lerp(.74,.84,u); cam.x=lerp(90,-60,e_io(u)); cam.y=-150; cam.roll=lerp(-2,2,u); hand_cam(cam,tm,1.2,3); warsky(c,cam,tm)
    push=lerp(0,150,e_io(u))
    for r_,(z,y0,n) in enumerate(((520,G0-160,4),(260,G0-20,3),(0,G0+90,3))):
        for i in range(n):
            x=-230-i*300-r_*60-push*.7; nm=('DEVA','INDRA')[(i+r_)%2]; b=10*math.sin(tm*5+i*2+r_); plane(c,cam,z,x,y0-470*.82+b,mini(nm,'arch',.6,ua1=86,fa1=6,hand1='fist',ua2=60,fa2=96,hand2='fist',lean=-4,th1=26,th2=-22,brow=.6,wind=-.4),.82,2*math.sin(tm*3+i)-3*u,paint=haze('#7a3a62',.07*(2-r_)))
            x=330+i*330+r_*50-push; nm=('ASURA','ASURA2')[(i+r_)%2]; b=-abs(math.sin(tm*7+i*1.3+r_))*18; plane(c,cam,z,x,y0-470*.86+b,mini(nm,'chrg',.6,ua1=132,fa1=30,hand1='fist',ua2=-40,fa2=80,hand2='fist',lean=14,th1=36,sh1=-30,th2=-34,sh2=-20,brow=1.3,mood=-1.3,mouth=.9,wind=-.5,prop1=lambda c:at_draw(c,sp_sword('#cdbfa6'),0,14,180,1.)),-.86,3*math.sin(tm*6+i),paint=haze('#7a3a62',.07*(2-r_)),sy=.86)
        plane(c,cam,z-20,-520,y0+20,cloud(1,'#f3cfa0','#c86a6a'),1.5,paint=haze('#7a3a62',.08*(2-r_))); plane(c,cam,z-20,560,y0+30,cloud(2,'#8a5a6a','#5a2f4a'),1.5,paint=haze('#7a3a62',.08*(2-r_)))
    g=rng('arr')
    for i in range(30):
        a,b,v,q=g.random(4); w=((tm*(1.1+.5*v)+a)%1.); d=1 if i%3==0 else -1; x=d*(-900+1800*w); y=-520+640*b-260*math.sin(math.pi*w); z=-200+600*q; an=math.degrees(math.atan2(-260*math.pi*math.cos(math.pi*w),d*1800)); px,py=cam.to(x,y,z); k=cam.k(z)
        with at(c,px,py,an,k): c.drawLine(-70,0,60,0,P(INK,1,9)); c.drawLine(-70,0,60,0,P('#e8c878' if d>0 else '#c23a2a',1,4.5)); c.drawPath(poly([(92,0),(56,-13),(56,13)]),P('#f3ead0' if d>0 else '#2a1a22')); c.drawPath(poly([(-72,0),(-96,-14),(-60,0),(-96,14)]),P('#b3201f'))
    fl=0
    for t0,sd,x0,x1 in((t5[5]-.05,1,-80,260),(t5[6]+.12,2,180,-160)):
        if t0<=tm<t0+.26: bolt(c,W/2+x0,-40,W/2+x1,H*.52,tm,sd,1-(tm-t0)/.26); fl=max(fl,.35*(1-(tm-t0)/.26))
    return dict(bloom=.8,exp=1.05+fl,con=.28,warm=.04,vig=(.5,.45,.92,.70,'#120618'))
@shot(t5[8]-.08,t5[13]-.10)
def s27(c,cam,tm,lt,u):
    k=t5[10]-.03; cam.zoom=kf(tm,[(t5[8]-.1,.92),(k,1.05,'io'),(k+.10,.98,'out'),(t5[13],1.10,'lin')]); cam.x=kf(tm,[(t5[8]-.1,40),(k,0),(t5[13],-70,'io')]); cam.y=-150; cam.roll=kf(tm,[(t5[8]-.1,-2),(k+.1,3,'io')]); hand_cam(cam,tm,1.1,4); shake(cam,tm,k,30); warsky(c,cam,tm)
    for i,(x,nm) in enumerate(((560,'ASURA2'),(860,'ASURA'),(300,'ASURA'))): plane(c,cam,460,x-120*u,G0-470*.86-40-abs(math.sin(tm*7+i))*16,mini(nm,'chrg',.6),-.86,0,paint=haze('#7a3a62',.18),sy=.86)
    plane(c,cam,40,-330,G0+30,cloud(1,'#f3cfa0','#c86a6a'),1.7); plane(c,cam,40,400,G0+40,cloud(2,'#8a5a6a','#5a2f4a'),1.7)
    a=pose(tm,[(t5[8]-.1,dict(ua1=130,fa1=60,hand1='fist',ua2=-30,fa2=80,hand2='fist',lean=-10,brow=1.3,mood=-1.3,mouth=.8,th1=30,th2=-26)),(k-.14,dict(ua1=160,fa1=50,lean=-14),'io'),(k,dict(ua1=70,fa1=6,lean=20),'inn'),(t5[13],dict(ua1=60,fa1=30,lean=12),'io')]); a['prop1']=lambda c:at_draw(c,sp_sword('#cdbfa6'),0,14,180,1.08); a.update(wind=-.4,t=tm)
    v=clamp((tm-k)/.6); d=pose(tm,[(t5[8]-.1,dict(ua1=76,fa1=40,hand1='fist',ua2=60,fa2=70,hand2='fist',lean=-4,head=-2,brow=.2,mood=-.6,eye=1.1,th1=22,th2=-24)),(k,dict(lean=-10),'io'),(k+.16,dict(lean=-34,head=-16,ua1=150,fa1=30,ua2=-60,fa2=-20,hand1='open',hand2='open',mouth=.9,th1=46,sh1=-20,th2=6,sh2=-40),'out'),(t5[13],dict(lean=-22,head=10,ua1=60,fa1=50,mouth=.3,eye=.6),'io')]); d.update(wind=.3*pulse(tm,k,.2)-.2,t=tm); d['prop2']=lambda c:at_draw(c,sp_shield('#7b2f87'),0,20,0,.95)
    shot_actor(c,cam,0,INDRA,-250-150*e_out(v),-30+20*v,.98,rim=('#ffe0a8',1.,1,-.8),sh=.35,p=d); shot_actor(c,cam,-20,ASURA,250-60*e_out(v),-50,1.,rim=('#ffb060',1.,-1,-.8),sh=.4,flip=-1,p=a,pad=(700,1150,760,640))
    if tm>=k-.03: px,py=cam.to(-60,-330,-30); impact(c,px,py,(tm-k+.03)/.32,330,seed=5)
    return dict(bloom=.8,exp=1.05+hit(tm,k,.3,.08),con=.28,warm=.04,ab=7*hit(tm,k,1,.1),vig=(.5,.45,.92,.72,'#120618'))
@shot(t5[13]-.10,t5[20]-.08)
def s28(c,cam,tm,lt,u):
    b=t5[15]; cam.zoom=kf(tm,[(t5[13]-.1,.80),(b,.92,'io'),(t5[20],1.06,'lin')]); cam.y=kf(tm,[(t5[13]-.1,-330),(b,-170,'io'),(t5[20],-150)]); cam.x=kf(tm,[(t5[13]-.1,-40),(t5[20],10)]); hand_cam(cam,tm,.6,4)
    backdrop(c,cam,sky(*SKP,seed=6)); x,y=cam.to(-240,-560,700); rays(c,x,y,tm,22,0,1500,'#ffe08a',.20); plane(c,cam,1000,300,G0+90,city('#2f6f73','#7a9a6a'),1.2,paint=haze('#8fc0a0',.35)); plane(c,cam,600,0,G0+70,hills(2,'#5a7a4a','#2f4a3a'),1.2,paint=haze('#8fc0a0',.15)); plane(c,cam,60,0,G0+16,groundstrip('#7a6a3a'),1.)
    bow=ss(t5[14]-.1,t5[16]+.1,tm); d=dict(ua1=lerp(20,50,bow),fa1=lerp(40,86,bow),hand1='palm',ha1=lerp(0,14,bow),ua2=lerp(0,50,bow),fa2=lerp(30,86,bow),hand2='palm',ha2=14*bow,lean=lerp(0,17,bow),head=lerp(4,15,bow),look=(.7,.7),eye=lerp(.9,.5,bow),mood=-.3,brow=-.5,mouth=say(tm,.4)*(tm>t5[17]-.1),t=tm,wind=-.15); 
    for i,(dx,z,nm) in enumerate(((-560,330,'DEVA'),(-720,480,'DEVA'))): shot_actor(c,cam,z,globals()[nm],dx+60,-70+8*math.sin(tm+i),.9,rim=('#ffe7a0',1.,0,-1),hz=('#8fc0a0',.12),sh=.2,p={**d,'mouth':0,'t':tm+i}); plane(c,cam,z-10,dx+60,G0-20,cloud(i,'#fff3d6','#f6b98a'),1.2,paint=haze('#8fc0a0',.12))
    halo(c,cam,tm,-262+90*bow,-500+30*bow,190,80); shot_actor(c,cam,0,INDRA,-270,-60+10*math.sin(tm*1.3),1.02,rim=('#ffe7a0',1.,0,-1),sh=.3,p=d); plane(c,cam,-10,-270,G0-6,cloud(1,'#fff3d6','#f6b98a'),1.35)
    lx,ly=cam.to(290,-300,40); glow(c,lx,ly,620,'#ffe08a',.55*ss(b-.1,b+.2,tm)); k=alive(dict({**Actor.BASE,'ua1':12,'fa1':18,'ua2':-10,'fa2':20,'head':-1,'look':(.7,-.2),'mood':.3,'th1':14,'th2':-14}),tm,2,.8); k['head']+=7*math.sin(math.pi*ss(t5[18],t5[20],tm)); shot_actor(c,cam,0,KING,290,20,.90,rim=('#fff0b0',1.,-1,-.7),sh=.35,flip=-1,p=k)
    return dict(bloom=.75,exp=1.02,con=.26,warm=.05,vig=(.5,.45,.92,.66,'#04161c'))
@shot(t5[20]-.08,t5[24]-.08)
def s29(c,cam,tm,lt,u):
    """three words, three blows"""
    B=(t5[21]+.02,t5[22]+.10,t5[23]+.10); n=sum(tm>=b for b in B); cam.zoom=1.0+.10*sum(math.exp(-max(0,tm-b)/.16) for b in B if tm>=b); cam.x=(-1)**n*40; cam.y=-150; cam.roll=(-1)**n*2.5; hand_cam(cam,tm,1.4,5); [shake(cam,tm,b,30) for b in B]
    warsky(c,cam,tm); 
    for i in range(5): plane(c,cam,520,-760+i*380,G0-470*.86-20-abs(math.sin(tm*7+i))*16,mini(('ASURA','ASURA2')[i%2],'chrg',.6),.80*(1 if i<2 else -1),0,paint=haze('#7a3a62',.28),sy=.80)
    plane(c,cam,60,0,G0+16,groundstrip('#6a3a3a'),1.)
    sd=1 if n%2 else -1; last=B[n-1] if n else t5[20]-.3; nx=B[n] if n<3 else 1e9; q=clamp((tm-(nx-.16))/.16) if n<3 else 0; a1=lerp(150,170,q); v=clamp((tm-last)/.12) if n else 0
    kp=dict(ua1=lerp(168,52,e_out(v)) if n else 150,fa1=lerp(60,2,e_out(v)) if n else 60,hand1='fist',ua2=-50,fa2=90,hand2='fist',lean=lerp(-8,16,e_out(v)) if n else -6,brow=1.1,mood=-1.,mouth=.6,th1=34,sh1=-20,th2=-34,sh2=-10,wind=-.5*sd,t=tm)
    if q>0: kp.update(ua1=lerp(52,168,q),fa1=lerp(2,60,q),lean=lerp(16,-8,q))
    kp['prop1']=lambda c:at_draw(c,sp_sword(),0,14,180,1.1)
    for j,b in enumerate(B):   # the ones he sends flying
        s2=1 if (j+1)%2 else -1; nm=('ASURA','ASURA2','ASURA')[j]
        if tm<b: x=s2*lerp(300,1100,clamp((b-tm)/.5)); shot_actor(c,cam,10,globals()[nm],x,-50-abs(math.sin(tm*9))*14,.98,rim=('#ffb060',1.,-s2,-.8),sh=.3,flip=-s2,ua1=140,fa1=40,hand1='fist',ua2=-30,fa2=80,lean=14,th1=30*math.sin(tm*11),th2=-30*math.sin(tm*11),sh1=-20,sh2=-20,brow=1.3,mood=-1.3,mouth=.8,t=tm) if b-tm<.55 else None
        elif tm<b+.7: v2=(tm-b)/.7; z=lerp(0,-900 if j==2 else 500,v2); shot_actor(c,cam,z,globals()[nm],s2*(300+900*v2),-60-900*v2+900*v2*v2,.98,rot=s2*560*v2,rim=('#ffb060',1.,-s2,-.8),sh=0,flip=-s2,blur=1+8*v2,ua1=150,fa1=30,ua2=-120,fa2=-20,th1=50,sh1=-60,th2=-50,mouth=1.,eye=1.15,t=tm)
    shot_actor(c,cam,0,KING,0,-30,1.,rim=('#fff0b0',1.,0,-1),sh=.4,flip=sd,p=kp,pad=(760,1150,800,640))
    if n and tm-last<.22: x,y=cam.to(sd*70,-260,-20); slash(c,x,y,430*cam.zoom,-120 if sd>0 else -60,40 if sd>0 else -220,120*(1-(tm-last)/.22)+20,al=1-(tm-last)/.22)
    if n and tm-last<.30: px,py=cam.to(sd*300,-250,-30); impact(c,px,py,(tm-last)/.30,300,seed=n)
    return dict(bloom=.8,exp=1.04+.25*max([hit(tm,b,1,.07) for b in B]),con=.30,warm=.04,vig=(.5,.45,.92,.72,'#120618'),ab=6*max([hit(tm,b,1,.08) for b in B]))
@L_
def bigwheel(r=560):
    """the wheel of days: twelve spokes, rim of holes"""
    def f(c):
        q=cut(circ(0,0,r),circ(0,0,r*.83)); leather(c,q,'#c98a2c',6,dot=(r*.03,r*.055,r*.009)); [rosette(c,math.cos(tau*i/12)*r*.915,math.sin(tau*i/12)*r*.915,r*.062,(HOLE,RED,GOLD),9) for i in range(12)]
        for i in range(12): a=360*i/12+15; 
        for i in range(12):
            with at(c,0,0,360*i/12+15): leather(c,sp([(-13,-r*.30,1),(13,-r*.30,1),(20,-r*.60),(11,-r*.84,1),(-11,-r*.84,1),(-20,-r*.60)]),'#a8661e',4,tex=0)
        c.drawCircle(0,0,r*.30,P(INK,1,8)); c.drawCircle(0,0,r*.30,P('#c98a2c',1,4))
    return make(-r*1.05,-r*1.05,r*1.05,r*1.05,.9,f)
@shot(t5[24]-.08,A('c6',0)-.10)
def s30(c,cam,tm,lt,u):
    """day, night, year after year: the wheel spins, his beard goes white, his arm never stops"""
    e=t5[29]; w=clamp((tm-t5[24])/(e-t5[24])); ang=kf(tm,[(t5[24]-.1,0),(t5[25],180,'io'),(t5[26],360,'io'),(e,360*4.0,'inn'),(e+.40,360*4.5,'out'),(e+2,360*4.5+8)]); nt=.5-.5*math.cos(math.radians(ang)); spd=kf(tm,[(t5[26],0),(e-.1,1,'inn'),(e+.3,0,'out')])
    cam.zoom=kf(tm,[(t5[24]-.1,.86),(e,.98,'io'),(e+.5,1.22,'out'),(A('c6',0),1.30,'lin')]); cam.y=kf(tm,[(t5[24]-.1,-190),(e,-200),(e+.5,-290,'out')]); cam.roll=6*spd*math.sin(tm*5); hand_cam(cam,tm,.6+spd,4)
    nt=lerp(nt,.5+.0*nt,spd*.55); nt=nt if tm<e else lerp(nt,1.,ss(e,e+.4,tm)); sky2(c,cam,sky(*SKW,seed=8),sky(*SKN,holes=150,seed=5),nt); M=mul3((1,1,1),(.45,.5,.85),nt)
    cx,cy=0,-330; cam.push(c,700); c.translate(cx,cy); c.save(); c.rotate(ang); put(c,bigwheel(),haze('#5a3a6a',.18,M)); c.restore()
    for a0,sp_ in((0,disc(170,('#fff2c4','#ffd25e','#f09a2c'))),(180,moon(165))): a=math.radians(ang+a0-90); x,y=math.cos(a)*760,math.sin(a)*760; glow(c,x,y,420,'#ffcf70' if a0==0 else '#b9c8ff',.5); c.save(); c.translate(x,y); put(c,sp_); c.restore()
    c.restore(); plane(c,cam,500,0,G0+60,hills(2,'#5a3a4a','#2f1f36'),1.1,paint=haze('#7a3a62',.2,M)); plane(c,cam,60,0,G0+16,groundstrip('#6a3a3a'),1.,paint=haze('#000000',0,M))
    f_=kf(tm,[(t5[24]-.1,1.6),(e-.3,2.6,'io'),(e+.1,0,'out')]); ph=(tm-t5[24])*1.9+1.2*w*w; sw=math.sin(ph*tau) if tm<e else kf(tm,[(e,math.sin(((e-t5[24])*1.9+1.2)*tau)),(e+.45,-1.,'io')]); tired=ss(t5[26],e+.4,tm)
    p=dict(ua1=100+62*sw,fa1=30-24*sw,hand1='fist',ua2=-40+18*sw,fa2=86,hand2='fist',lean=4-10*sw+12*tired,head=6*tired+4*sw*(1-tired),eye=lerp(1.,.42,tired),brow=lerp(1.,-.7,tired),mood=lerp(-.8,-1.4,tired),mouth=lerp(.5,.3,tired),bags=tired,th1=30,sh1=-20-20*tired,th2=-30,sh2=-10-20*tired,wind=-.35*(1-tired),t=tm); g=ss(t5[26]+.2,e-.1,tm)
    if tm>=e: q=ss(e,e+.55,tm); p.update(ua1=lerp(p['ua1'],34,q),fa1=lerp(p['fa1'],40,q),lean=lerp(p['lean'],20,q),head=lerp(p['head'],16,q),eye=lerp(.42,.16+.14*max(0,math.sin(tm*5)),q))
    p['prop1']=lambda c:at_draw(c,sp_sword(),0,14,180 if tm<e+.25 else 180-150*ss(e+.05,e+.5,tm),1.08)
    kw=dict(rim=(mix('#ffe0a0','#cfd9ff',nt),1.,0,-1),mul=M,sh=.35,pad=(700,1150,760,640)); y=-30+18*tired
    shot_actor(c,cam,0,KING,0,y,1.,p=p,**kw)
    if g>0: shot_actor(c,cam,0,KINGOLD,0,y,1.,p=p,alpha=g,**{**kw,'sh':0})
    if spd>.05: 
        for b in range(int(6*spd)): x,yy=cam.to(math.sin(tm*31+b*2)*500,-300+math.cos(tm*27+b*3)*420,-60); slash(c,x,yy,210,tm*900+b*70,tm*900+b*70+110,40,al=.5*spd)
    return dict(bloom=.8,exp=1.05,con=.26,warm=lerp(.05,-.12,nt),vig=(.5,.45,lerp(.92,.80,tired),.74,'#0a0618'),zoomblur=.03*spd)

# ================================================================================================== c6  what the war cost
t6=[A('c6',i) for i in range(37)]; SKD=(('#3a3f6a','#8a6a86','#e8a878','#ffe0a8'),'#fff0c8'); SKG2=(('#20242e','#3a4250','#5e6570','#8a8a86'),)
@shot(A('c6',0)-.10,t6[3]-.08)
def s31(c,cam,tm,lt,u):
    cam.zoom=lerp(1.16,.92,e_out(u)); cam.x=lerp(60,0,e_out(u)); cam.y=lerp(-60,-150,e_out(u)); cam.roll=lerp(-3,0,u); hand_cam(cam,tm,.6,3)
    backdrop(c,cam,sky(*SKD,seed=12)); x,y=cam.to(180,60,1500); rays(c,x,y,tm*.6,24,0,1900,'#fff0c0',.16); plane(c,cam,1500,180,60,disc(260,('#fff6d8','#ffe08a','#f6b050')),1.4,tm*4); plane(c,cam,900,0,G0+60,hills(2,'#8a6a7a','#5a4a66'),1.4,paint=haze('#ffd0a0',.35)); plane(c,cam,60,0,G0+16,groundstrip('#8a5a4a'),1.); g=rng('field')
    for i in range(13): x=(g.random()-.5)*1500; z=420*g.random(); plane(c,cam,z,x,G0+6-z*.05,(sp_sword('#cbbfa8'),helmspr(i%3),sp_shield('#8c2a24','#c99a45'))[i%3],.8,(170+20*g.random()) if i%3==0 else g.uniform(-60,60),paint=haze('#ffd0a0',.08+z/1800))
    v=e_in(clamp((lt-.05)/.26)); plane(c,cam,-10,205,lerp(-900,G0-300,v) if v<1 else G0-300,sp_sword(),1.12,0 if v<1 else 3*math.exp(-(lt-.31)*7)*math.sin(lt*60)); px,py=cam.to(205,G0,-20); puff(c,px,py,(lt-.31)/.8,120,'#e0b48a',8,1)
    p=alive(dict({**Actor.BASE,'ua1':52,'fa1':38,'hand1':'fist','ua2':-6,'fa2':16,'lean':17,'head':17,'eye':.36,'brow':-.7,'mood':-1.1,'bags':1.,'th1':24,'sh1':-28,'th2':-22,'sh2':-26}),tm,1,1.2); p['lean']+=3*math.sin(tm*2.4); p.update(wind=-.22+.08*math.sin(tm*2)); shot_actor(c,cam,0,KINGOLD,-60,-14,1.,rim=('#fff0c0',1.,1,-.7),sh=.4,p=p); motes(c,W,H,tm,40,3,'#ffe9b8',.5)
    return dict(bloom=.7,exp=1.02,con=.24,warm=.03,vig=(.5,.45,.92,.62,'#1a1226'))
@shot(t6[3]-.08,t6[9]-.10)
def s32(c,cam,tm,lt,u):
    b=t6[7]; cam.zoom=lerp(.92,1.05,e_io(u)); cam.x=lerp(-20,30,u); cam.y=lerp(-190,-170,u); hand_cam(cam,tm,.6,5)
    backdrop(c,cam,sky(*SKD,seed=12)); x,y=cam.to(-280,-560,500); glow(c,x,y,900,'#ffe6a0',.5); rays(c,x,y,tm*.7,24,0,1700,'#fff0c0',.18); plane(c,cam,900,0,G0+60,hills(2,'#8a6a7a','#5a4a66'),1.4,paint=haze('#ffd0a0',.35)); plane(c,cam,60,0,G0+16,groundstrip('#8a5a4a'),1.)
    up=ss(t6[4]-.1,t6[4]+.4,tm); d=alive(dict({**Actor.BASE,'ua1':lerp(20,72,up),'fa1':lerp(40,60,up),'ha1':28*up,'hand1':'palm','ua2':10,'fa2':30,'lean':4,'head':8,'look':(.7,.6),'mood':1.,'mouth':say(tm,.9)}),tm,10,.8)
    halo(c,cam,tm,-262,-535,200,80); shot_actor(c,cam,0,INDRA,-280,-90+10*math.sin(tm*1.3),1.02,rim=('#ffe7a0',1.,0,-1),sh=.3,p=d); plane(c,cam,-10,-280,G0-34,cloud(1,'#fff3d6','#f6b98a'),1.35)
    h=ss(b-.05,b+.45,tm); k=alive(dict({**Actor.BASE,'ua1':lerp(18,8,h),'fa1':20,'ua2':-8,'fa2':18,'lean':lerp(13,1,h),'head':lerp(16,-7,h),'eye':lerp(.38,.72,h),'brow':-.4,'mood':lerp(-1.1,1.1,h),'bags':1.,'look':(.6,-.4),'th1':14,'th2':-14}),tm,1,1.); shot_actor(c,cam,0,KINGOLD,270,20,.92,rim=('#fff0c0',1.,-1,-.7),sh=.35,flip=-1,p=k)
    gr=rng('petal2')
    for i in range(46):
        a,b_,z_,r_,q=gr.random(5); z=-420+900*z_; X=(a-.5)*1700; Y=((b_+tm*(.16+.10*r_))%1.-.5)*2300; px,py=cam.to(X+50*math.sin(tm*1.4+q*9),Y,z); kk=cam.k(z)*clamp(up*1.6)
        if kk>.05:
            with at(c,px,py,q*360+tm*60*(1 if q>.5 else -1),kk*(.55+.45*math.sin(tm*2+q*7)),kk): put(c,petal(i%3))
    return dict(bloom=.75,exp=1.03,con=.24,warm=.04,vig=(.5,.45,.92,.60,'#1a1226'))
@L_
def swing():
    def f(c):
        for x in(-150,150): c.drawLine(x,-1100,x,0,P(INK,1,13)); c.drawLine(x,-1100,x,0,P('#8f8a80',1,7)); [c.drawCircle(x,y,9,P('#b8a988')) or c.drawCircle(x,y,9,P(INK,1,2.4)) for y in range(-1060,0,64)]
        leather(c,rrect(-215,-14,215,26,8),'#8a6a4a',5,dot=(9,18,2.6)); leather(c,sp([(-150,-16),(-140,-58),(0,-66),(140,-58),(150,-16),(0,-8)]),'#7a4a4a',4,dot=(9,16,2.6))
    return make(-230,-1110,230,40,1.,f)
@shot(t6[9]-.10,t6[15]-.10)
def s33(c,cam,tm,lt,u):
    """home: the doors open on nobody"""
    o=t6[12]-.10; M=(.62,.66,.74); 
    if tm<o:
        v=(tm-t6[9]+.1)/(o-t6[9]+.1); cam.zoom=lerp(.86,1.02,e_io(v)); cam.y=lerp(-140,-190,v); cam.x=lerp(-40,10,v); hand_cam(cam,tm,.6,3); backdrop(c,cam,sky(*SKG2,seed=3)); plane(c,cam,1200,0,G0+90,city(),1.5,paint=haze('#8a909c',.55,M)); op=ss(t6[11]-.15,t6[11]+.45,tm)
        cam.push(c,520); c.translate(60,G0+40); c.scale(1.5,1.5); c.drawRect(S.Rect.MakeLTRB(-150,-720,150,30),P('#0c0e14')); 
        for sd in(-1,1): w=150*math.cos(op*1.2); c.save(); c.translate(sd*150,0); c.scale(-sd*w/150,1); put(c,doorleaf(),haze('#6a707c',.25,M)); c.restore()
        put(c,gate(),haze('#6a707c',.25,M)); c.restore(); plane(c,cam,60,0,G0+16,groundstrip('#5a5a62'),1.)
        st=clamp(lt/.9); w=math.sin(st*tau*1.3)*(1-st); p=alive(dict({**Actor.BASE,'ua1':10,'fa1':20,'ua2':-8,'fa2':18,'lean':6,'head':2,'eye':.8,'bags':.8,'mood':lerp(1.,-.2,u),'th1':14+22*w,'th2':-14-22*w,'sh1':-8-14*abs(w),'sh2':-8-14*abs(w),'look':(.8,-.2)}),tm,1,1.); shot_actor(c,cam,0,KINGOLD,lerp(-560,-300,e_out(st)),14,.94,rim=('#dfe6f0',1.,-.5,-1),mul=(.80,.82,.88),sh=.35,p=p)
        leaves(c,cam,tm,24); return dict(bloom=.5,exp=1.04,con=.20,warm=-.10,vig=(.5,.45,.92,.66,'#0c0e16'))
    v=(tm-o)/(t6[15]-.1-o); cam.zoom=lerp(.98,1.12,v); cam.y=lerp(-120,-60,v); hand_cam(cam,tm,.4,6); c.clear(rgb('#181b24')); plane(c,cam,1100,0,-60,sky(*SKG2,seed=3),1.6,paint=haze('#20242e',.35)); 
    for z,s_ in((760,1.9),(380,1.75)): plane(c,cam,z,0,G0+60,archway(),s_,paint=haze('#7a828e',.30*(z/760),M))
    plane(c,cam,60,0,G0+16,groundstrip('#4a4c56'),1.); x,y=cam.to(470,-1500,500); beam(c,x,y,18,2500*cam.zoom,40,460,'#dfe8ff',.20)
    a=13*math.sin((tm-o)*1.9+.6); cam.push(c,120); c.translate(0,-820); c.rotate(a); c.translate(0,1100); put(c,swing(),haze('#7a828e',.06,(.92,.94,1.0))); c.restore(); motes(c,W,H,tm,40,4,'#dfe8ff',.5); leaves(c,cam,tm,14)
    return dict(bloom=.5,exp=1.10,con=.18,warm=-.12,vig=(.5,.45,.86,.80,'#07080e'))
@L_
def archway():
    def f(c):
        o=sp([(-250,420,1),(-250,-200),(-200,-420),(-100,-540),(0,-610,1),(100,-540),(200,-420),(250,-200),(250,420,1)]); q=cut(rrect(-900,-1100,900,420,1),o); leather(c,q,'#8a7a86',5,dot=(14,26,3),deco=lambda c:[c.drawLine(-900,y,900,y,P(INK,.3,4)) for y in range(-1000,420,90)]); c.drawPath(o,P('#c9b48a',1,20)); [hole(c,x,y,4,False) for x,y,_ in along(o,30)]; c.drawPath(o,P(INK,1,5))
        for s in(-1,1): leather(c,rrect(s*330-46,-520,s*330+46,420,6),'#9a8a90',4.5,dot=(10,20,2.6)); [band(c,(s*330-46,y),(s*330+46,y),20,'#c9b48a','#7a4a4a','tri') for y in(-500,-60,380)]
    return make(-910,-1110,910,430,.7,f)
def leaves(c,cam,tm,n):
    g=rng('leaf')
    for i in range(n):
        a,b,z_,r_,q=g.random(5); z=-420+800*z_; X=((a+tm*(.20+.14*r_))%1.-.5)*2000; Y=lerp(-500,G0,b)+70*math.sin(tm*2.2+q*9); px,py=cam.to(X,Y,z); k=cam.k(z)
        with at(c,px,py,tm*190*(1 if q>.5 else -1)+q*360,k,k*(.35+.65*abs(math.sin(tm*3+q*5)))): o=sp([(0,-26,1),(13,0),(0,26,1),(-13,0)]); c.drawPath(o,P(('#8a6a3a','#a8803f','#6a5a3a')[i%3])); c.drawPath(o,P(INK,1,3)); c.drawLine(0,-20,0,20,P(INK,.7,2))
def dusted(c,cam,Z,A_,x,y,sc,u,seed,tm,mul=(1,1,1),rim=('#ffe7b0',1.,0,-1),wind=1.,**kw):
    """a loved one turns to gold dust and the wind takes it"""
    if u<=0: shot_actor(c,cam,Z,A_,x,y,sc,rim=rim,mul=mul,sh=.25,t=tm,**kw); return
    if u<1: shot_actor(c,cam,Z,A_,x,y,sc,rim=None,mul=mul,sh=0,burn=(u*.98,seed,(-.15,.35),'dust'),t=tm,**kw)
    g=rng('du',seed)
    for i in range(170):
        a,b,r_,q,v=g.random(5); s0=clamp((u*1.5-(a*.55+.25*b))/.75)
        if s0<=0 or s0>=1: continue
        X=x+(a-.5)*330*sc+wind*900*s0**1.5+30*math.sin(q*9+tm*4); Y=y+lerp(-640,440,b)*sc-190*s0*(.4+q)+40*math.sin(tm*3+q*20); px,py=cam.to(X,Y,Z-40*r_); k=(1-s0)**.7; z=(2.2+6.5*r_*r_)*cam.zoom; c.drawCircle(px,py,z*2.6,P('#ffb84a',.20*k,blend='Plus')); c.drawCircle(px,py,z,P(mix('#ffd98a','#a8641e',v),k))
@shot(t6[15]-.10,t6[22]-.10)
def s34(c,cam,tm,lt,u):
    g=t6[19]-.05; cam.zoom=kf(tm,[(t6[15]-.1,.96),(g,1.08,'lin'),(t6[22],.98,'io')]); cam.x=kf(tm,[(t6[15]-.1,-50),(t6[17],70,'io'),(t6[22],20,'io')]); cam.y=-160; hand_cam(cam,tm,.6,2)
    wm=1-.75*ss(g,t6[22]-.2,tm); c.clear(rgb('#140f14')); sky2(c,cam,sky(*SKG2,seed=3),sky(('#5a3420','#b0662e','#e8a04a','#f8d088'),'#fff0c0'),wm); x,y=cam.to(20,-360,600); glow(c,x,y,900,'#ffcf80',.45*wm); plane(c,cam,820,0,G0+60,archway(),2.0,paint=haze('#e8a050',.25*wm,mul3((.6,.62,.7),(1.05,.92,.78),wm))); plane(c,cam,60,0,G0+16,groundstrip('#7a5038'),1.,paint=haze('#000000',0,mul3((.6,.62,.7),(1,1,1),wm)))
    wd=ss(g,g+.4,tm); 
    for i,(A_,x,y,sc,w,sd,ps) in enumerate(((QUEEN,-300,14,1.0,15,3,dict(ua1=34,fa1=70,hand1='palm',ua2=-6,fa2=20,mood=1.2,eye=.9)),(CHILD,10,G0-470*.56*1.05,1.05,16,5,dict(ua1=128,fa1=26,hand1='palm',ua2=-120,fa2=-30,hand2='palm',mood=1.4,mouth=.5)),(FRIEND,320,-30,.98,17,7,dict(ua1=24,fa1=96,hand1='palm',ha1=20,ua2=-12,fa2=24,mood=1.,flip=-1)))):
        t0=t6[w]-.06; on=ss(t0,t0+.16,tm); 
        if on<=0: continue
        u_=clamp((tm-g-.15*i)/.80)**1.1; hop=-22*math.sin(math.pi*clamp((tm-t0)/.32)); px,py=cam.to(x,y-200*A_.scale,30); glow(c,px,py,440,'#ffe0a0',.5*on*(1-u_)); dusted(c,cam,0,A_,x,y+hop,sc,u_,sd,tm+i,mul=mul3((.2,.16,.14),(1.03,.99,.95),on),wind=1.,alpha=on,sway=.6*math.sin(tm*2+i)+1.4*wd,head=3*math.sin(tm*1.4+i),**ps)
    leaves(c,cam,tm,int(16*wd)) if wd>.1 else None
    return dict(bloom=.8,exp=1.04,con=.22,warm=lerp(-.08,.08,wm),vig=(.5,.45,.9,.70,'#0c0a10'))
@shot(t6[22]-.10,t6[26]-.08)
def s35(c,cam,tm,lt,u):
    cam.zoom=lerp(.80,.94,e_io(u)); cam.y=lerp(-250,-220,u); cam.roll=lerp(-3,2,u); hand_cam(cam,tm,.7,2); devlok(c,cam,tm); goldrain(c,cam,tm,front=False,num=130,spd=1.2,seed=4)
    for i,(nm,x,y,z,s,fl) in enumerate(((DEVA,-400,-360,360,.84,1),(DEVA,410,-370,360,.84,-1),(INDRA,0,-540,480,1.0,1))): halo(c,cam,tm,x+18*fl,y-440*s,185*s,z+30); shot_actor(c,cam,z,nm,x,y+8*math.sin(tm*1.4+i),s,rim=('#fff2c0',1.,0,-1),sh=.25,hz=('#ffd98a',.10),flip=fl,ua1=88+6*math.sin(tm*2+i),fa1=34,ha1=30,hand1='palm',ua2=-60,fa2=-30,hand2='palm',head=8,look=(.6,.7),mood=1.2,mouth=say(tm,.8) if i==2 else 0,t=tm)
    heaven_floor(c,cam,tm,front=False)
    for sd in(-1,1):   # heaps of treasure
        g=rng('tre',sd)
        for i in range(46): r_=i/46; x=sd*(330+(g.random()-.5)*(430-330*r_)); y=G0+60-300*r_-g.random()*24; plane(c,cam,-20-60*g.random(),x,y,coin(),.9,g.uniform(0,360),sy=.9*g.uniform(.4,1.))
        plane(c,cam,-60,sd*330,G0-120,crownspr(),.62,sd*8)
    k=alive(dict({**Actor.BASE,'ua1':6,'fa1':14,'ua2':-4,'fa2':12,'lean':15,'head':19,'eye':.26,'brow':-.8,'mood':-1.2,'bags':1.,'th1':12,'th2':-12,'sh1':-10,'sh2':-8,'look':(.2,.9)}),tm,1,1.4); shot_actor(c,cam,-10,KINGOLD,0,70,.86,rim=('#fff2c0',1.,0,-1),mul=(.70,.68,.74),sh=.4,p=k); goldrain(c,cam,tm,back=False,num=130,spd=1.2,seed=4,face=(cam.to(0,-450)[0],cam.to(0,-450)[1],640,620))
    return dict(bloom=.6,exp=.98,con=.28,warm=.10,vig=(.5,.45,.92,.70,'#6a1c06'))
@L_
def crownspr(): return make(-190,-500,140,-170,1.4,lambda c:crown_tall(c,'#7b2f87','#c43f2c',GOLD))
@shot(t6[26]-.08,t6[34]-.35)
def s36(c,cam,tm,lt,u):
    """the gold goes grey, only he is left"""
    v=e_io(u); g=ss(.25,.85,u); cam.zoom=lerp(1.25,1.78,v); cam.x=lerp(20,55,v); cam.y=lerp(-280,-385,v); cam.roll=lerp(2,-1,u); hand_cam(cam,tm,.6,3)
    devlok(c,cam,tm,far=True); goldrain(c,cam,2+tm*lerp(1.,.25,g),front=False,num=130,spd=1.,seed=4); c.drawPaint(P('#17141c',.86*g))
    k=alive(dict({**Actor.BASE,'ua1':8,'fa1':14,'ua2':-4,'fa2':12,'lean':10+3*math.sin(tm*1.7),'head':13+5*math.sin(tm*1.7+.4),'eye':.30+.14*math.sin(tm*2.3)-.10*g,'brow':-.9,'mood':-1.2,'bags':1.,'look':(.4,.8),'mouth':.12*(tm>t6[33])}),tm,1,.6); x,y=cam.to(30,-420,120); glow(c,x,y,620,'#ffd9a0',.22*g); shot_actor(c,cam,0,KINGOLD,0,-20,1.,rim=(mix('#fff2c0','#ffdca8',g),1.,1,-.6),sh=.4,p=k)
    return dict(bloom=.6,exp=1.0,con=.26,warm=lerp(.10,-.02,g),vig=(.5,.42,lerp(.92,.74,g),lerp(.70,.95,g),mix('#6a1c06','#06050a',g)))
@shot(t6[34]-.35,A('c7',0)-.10)
def s37(c,cam,tm,lt,u):
    """one lamp"""
    o=t6[36]+.42; on=1-ss(o,o+.10,tm); cam.zoom=lerp(1.0,1.14,e_io(u)); cam.y=lerp(-40,-60,u); cam.x=lerp(20,50,u); hand_cam(cam,tm,.4,3); fl=1+.10*fbm(tm*9,2)
    c.clear(rgb('#07060b')); x,y=cam.to(270,150,-40)
    if on>0: glow(c,x,y,1180*fl,'#ff9a3c',.40*on); glow(c,x,y,420*fl,'#ffd98a',.55*on); plane(c,cam,400,0,0,rockframe(2,'#5a3a3a',(0,-60,2300,2700)),1.6,paint=haze('#000000',.55)) if 0 else None
    plane(c,cam,60,0,G0+16,groundstrip('#5a3430'),1.,paint=haze('#000000',0,(on*.8+.02,)*3))
    m=say(tm,.9); bl=ss(o-.32,o-.02,tm)*(1-ss(o+.05,o+.2,tm)); sit=dict({**Actor.BASE,'ua1':44+20*bl,'fa1':50,'ua2':16,'fa2':60,'lean':16+12*bl,'head':10+8*bl,'eye':.34*(1-ss(o-.3,o,tm)),'brow':-.7,'mood':-.6,'bags':1.,'th1':84,'sh1':-96,'th2':70,'sh2':-104,'look':(.8,.3),'mouth':max(m,.75*bl)}); sit=alive(sit,tm,1,.7); L=on*fl
    shot_actor(c,cam,0,KINGOLD,-110,250,1.,rim=('#ffc46a',on,1,-.35),mul=(.92*L+.02,.80*L+.02,.72*L+.03),sh=.4*on,p=sit)
    plane(c,cam,-40,270,G0-60,lamp(),1.25,paint=haze('#000000',0,(on*.95+.03,)*3)); fx,fy=cam.to(352,G0-86,-40)
    if on>0: flame(c,fx,fy,150*cam.zoom*fl,64*cam.zoom,tm,1,lean=34*bl)
    else: 
        for i in range(12): q=((tm-o)*.9-i*.05); c.drawCircle(fx+22*math.sin(q*7+i),fy-40-q*260,8+22*q,P('#aab0c8',.30*clamp(1-q))) if 0<q<1 else None
    if on<=0: k_=clamp(1-(tm-o)/2.2); glow(c,fx+4,fy-10,120,'#ff6a24',.55*k_); c.drawCircle(fx+4,fy-10,5.5,P('#ffb06a',k_))
    return dict(bloom=.9,exp=1.10,con=.24,warm=.06,vig=(.55,.55,.85,.85,'#040308'),fade=ss(o+.5,o+1.2,tm)*.35)

# ================================================================================================== c7  he opens his eyes
t7=[A('c7',i) for i in range(36)]
def eyecu(c,x,y,sc,op,gl,tm,look=(0,0)):
    """the eye, as wide as the screen"""
    with at(c,x,y,-3,sc):
        g=rng('skin'); c.drawPaint(P('#a4693a')); c.drawPaint(P('#ffffff',.9,blend='Multiply',shader=mshader(.6))); c.drawCircle(0,0,170,P('#5a2f1c',.55,blur=40))
        for i in range(5): c.drawPath(sp([(-66+i*3,30+i*8),(-10,44+i*9),(58-i*4,30+i*8)],False),P(INK,.5-.07*i,2.4))
        for i in range(3): c.drawPath(sp([(-90,-58-i*13),(0,-78-i*14),(86,-54-i*13)],False),P(INK,.30,2.2))
        for i in range(26): a=tau*i/26; hole(c,math.cos(a)*96,math.sin(a)*66-2,1.7,True)
        if gl>0: c.drawCircle(4,0,120,P('#ffffff',1,blend='Plus',shader=rad((4,0),120,[rgb('#ff8a2c',.75*gl),rgb('#ff5a1c',.3*gl),rgb('#ff5a1c',0)],[0,.45,1])))
        eye(c,0,0,1.25,op,look,col='#5a2a0c',lid='#8a5630',glow=mix('#ffd25e','#fff6d0',gl) if gl>.35 else None); brow(c,2,-52-8*op,1.35,-10-6*op,1.5,'#d8ccb6')
        if gl>.35:
            for i in range(14): a=tau*i/14+tm*2; r0,r1=22,30+16*fbm(tm*9+i,i); c.drawLine(4+math.cos(a)*r0,math.sin(a)*r0*.6,4+math.cos(a)*r1,math.sin(a)*r1*.6,P('#ff9a2c',.8*gl,2.4))
@shot(A('c7',0)-.10,t7[5]-.08)
def s38(c,cam,tm,lt,u):
    k=t7[4]-.02; sc=kf(tm,[(t7[0]-.1,5.2),(k,5.8,'lin'),(k+.22,7.4,'back'),(t7[5],7.9,'lin')]); vis=ss(t7[1],t7[2]+.2,tm)
    fl_=.10*max(0,math.sin((tm-t7[2])*26))*(t7[2]<tm<k); op=fl_ if tm<k else lerp(0,1.12,e_back(clamp((tm-k)/.16))); gl=ss(k+.10,k+.5,tm)
    cx,cy=W/2+fbm(tm*1.1,2)*10,800+fbm(tm*1.3,4)*10; 
    if vis>0: eyecu(c,cx-20,cy,sc,op,gl,tm,(.35*math.sin(tm*1.2),0)); c.drawPaint(P('#04030a',(1-vis)*1.+.30*vis*(1-gl)))
    else: c.clear(rgb('#04030a'))
    k_=clamp(1-lt/.5); (glow(c,W*.80,H*.655,120,'#ff6a24',.35*k_) if k_>0 else None)
    if tm>=k: embers(c,W,H,tm,44,6,a=gl)
    return dict(bloom=.6+.7*gl,exp=1.02+hit(tm,k,.5,.10),con=.28,warm=.05+.08*gl,vig=(.5,.42,.80,.92,'#05030a'),zoomblur=.05*hit(tm,k,1,.12))
def sitking(tm,**k): return dict({**Actor.BASE,'ua1':30,'fa1':40,'hand1':'fist','ua2':-46,'fa2':20,'hand2':'open','lean':7,'head':0,'brow':1.4,'mood':-1.,'bags':.6,'th1':86,'sh1':-88,'th2':74,'sh2':-94,'eye':1.05,'look':(1.,0),'t':tm},**k)
@shot(t7[5]-.08,t7[7]-.06)
def s39(c,cam,tm,lt,u):
    cam.zoom=lerp(1.30,1.58,e_io(u)); cam.x=lerp(-60,-40,u); cam.y=lerp(-360,-420,u); cam.roll=lerp(2,-3,u); hand_cam(cam,tm,1.2,3); g=ss(0,.7,lt); cave(c,cam,tm,lit=.4+.6*g,moonb=.5)
    p=alive(pose(tm,[(t7[5]-.1,dict(ua1=20,fa1=40,ua2=-20,fa2=40,lean=8,head=8,brow=.4,mood=-.4,look=(.9,.6),eye=.9)),(t7[5]+.30,dict(lean=-8,head=-12,ua1=112,fa1=62,hand1='palm',ua2=-46,fa2=-10,eye=1.2,brow=-1.3,browy=1.6,mouth=.8,look=(1.,.2)),'back'),(t7[7],dict(lean=-13,head=-15,ua1=122,fa1=70),'lin')]),tm,3,1.2); p.update(wind=.2*g,t=tm); lx,ly=cam.to(520,-180,-60); glow(c,lx,ly,1250,'#ff7a24',.55*g*(1+.12*fbm(tm*12,1)))
    shot_actor(c,cam,0,KAAL,-120,-77,1.,rim=(mix('#8fa8ff','#ffa04a',g),1.,1.4,-.5),mul=mul3((.7,.7,.95),(1.10,.92,.80),g),sh=.4,p=p); embers(c,W,H,tm,40,3,x=(.5,1.),a=g)
    return dict(bloom=.8,exp=1.05,con=.28,warm=.10*g,vig=(.5,.42,.88,.76,'#0a0410'))
def cavefight(c,cam,tm,lit): cave(c,cam,tm,lit=lit,moonb=.6)
def firebeam(c,x0,y0,x1,y1,tm,a=1.,w=70):
    L=math.hypot(x1-x0,y1-y0); an=math.degrees(math.atan2(y1-y0,x1-x0))
    with at(c,x0,y0,an):
        c.drawRect(S.Rect.MakeLTRB(0,-w*2.2,L,w*2.2),P('#ffffff',a,blend='Plus',shader=lin((0,-w*2.2),(0,w*2.2),[rgb('#ff5a1c',0),rgb('#ff6a1c',.55*a),rgb('#ff5a1c',0)])))
        for k,(col,q) in enumerate((('#b3201f',1.),('#ee6a1e',.74),('#ffc23c',.46),('#fff3b8',.20))):
            up=[];dn=[]; n=16
            for i in range(n+1): X=L*i/n; ww=w*q*(.55+.45*i/n)*(1+.28*fbm(tm*13-i*1.1,k)); up.append((X,-ww+w*.16*fbm(tm*11-i*.9,k+5))); dn.append((X,ww+w*.16*fbm(tm*11-i*.9,k+9)))
            q_=sp([(up[0][0],up[0][1],1)]+up[1:-1]+[(up[-1][0],up[-1][1],1),(dn[-1][0],dn[-1][1],1)]+dn[1:-1][::-1]+[(dn[0][0],dn[0][1],1)]); c.drawPath(q_,P(col,a)); c.drawPath(q_,P('#4a0e08',(.8 if k==0 else .3)*a,4))
@shot(t7[7]-.06,t7[10]-.08)
def s40(c,cam,tm,lt,u):
    b=t7[9]-.02; cam.zoom=kf(tm,[(t7[7]-.1,1.0),(b,.90,'io'),(b+.12,.84,'out'),(t7[10],.92,'lin')]); cam.x=kf(tm,[(t7[7]-.1,170),(b,60,'io'),(t7[10],-30,'io')]); cam.y=-90; cam.roll=kf(tm,[(b,2),(b+.10,-4,'out'),(t7[10],-1)]); hand_cam(cam,tm,.9,3); shake(cam,tm,b,40,.6); on=1. if tm>=b else 0.; cavefight(c,cam,tm,.5+.7*on)
    cam.push(c,0); c.translate(330,300); put(c,slab('#4a4580',720)); c.restore(); r_=clamp((tm-b)/.10); ex,ey=cam.to(250,-205,-40); tx,ty=cam.to(lerp(250,-290,r_),lerp(-205,-330,r_),-40)
    p=alive(pose(tm,[(t7[7]-.1,dict(lean=-9,head=-12,ua1=116,fa1=66,hand1='palm',ua2=-46,fa2=-10,eye=1.2,brow=-1.3,browy=1.6,mouth=.6,look=(1.,.2))),(b,dict(),'io'),(b+.14,dict(lean=-24,head=-22,ua1=150,fa1=40,ua2=-96,fa2=-20,mouth=1.,th1=34,sh1=-30,th2=8,sh2=-30),'out'),(t7[10],dict(lean=-28,head=-26),'lin')]),tm,3,1.); p.update(wind=.9*on,t=tm)
    if on: x,y=cam.to(-320,-330,40); glow(c,x,y,1100,'#ff8a2c',.65)
    shot_actor(c,cam,0,KAAL,-330,-77,1.,rim=('#ffb04a' if on else '#ffa04a',1.,1.5,-.4),mul=(1.05,.92,.82),sh=.4,p=p)
    q=sitking(tm,flip=-1,lean=7+6*on,head=-2-3*on,glow='#ffe08a' if tm>t7[7] else None,mouth=.3*on); q['wind']=-.4*on; x,y=cam.to(272,-215,-20); glow(c,x,y,420+260*on,'#ffb04a',.6+.3*on); shot_actor(c,cam,-20,KINGOLD,330,210,.96,rim=('#ffd27a',1.,-1,-.6),sh=.35,p=q)
    if on: firebeam(c,ex,ey,tx,ty,tm,1.,66*cam.zoom); glow(c,ex,ey,170,'#fff3c0',.9); px,py=cam.to(-285,-330,-50); impact(c,px,py,min(.36,(tm-b)/.5),360*cam.zoom*(1+.05*math.sin(tm*40)),seed=int(tm*12)) if tm>b+.08 else None; embers(c,W,H,tm,80,3,x=(0,.7),a=1.)
    return dict(bloom=1.0,exp=1.03+hit(tm,b,.35,.10),con=.28,warm=.10,flash=hit(tm,b,.6,.05),ab=8*hit(tm,b,1,.12),vig=(.5,.45,.92,.74,'#0a0410'))
@shot(t7[10]-.08,t7[16]-.08)
def s41(c,cam,tm,lt,u):
    """the undefeated man, remembered in three flashes while he burns"""
    a,b,e=t7[12]-.05,t7[13]+.05,t7[14]
    for x0,x1,f,t_ in((a,a+.42,s06,t2[7]+.12),(b+.10,b+.48,s07,t2[11]+.12)):
        if x0<=tm<x1:
            s0,s1,_=next(z for z in SHOTS if z[2] is f); tq=t_+(tm-x0)*.8; q=dict(f(c,cam,tq,tq-s0,(tq-s0)/(s1-s0)) or {}); q.update(warm=.15,con=.36,exp=.96,flash=hit(tm,x0,.7,.05),flashc='#ffb04a',mb=(0,0),zoomblur=.03,cap2=1); return q
    v=u; cam.zoom=lerp(1.08,1.28,e_io(v)); cam.x=lerp(-150,-170,v); cam.y=lerp(-250,-330,v); cam.roll=lerp(-3,3,v); hand_cam(cam,tm,1.2,3); cavefight(c,cam,tm,1.2); bu=.05+.17*v; x,y=cam.to(-120,-300,40); glow(c,x,y,1200,'#ff7a24',.62+.08*fbm(tm*12,1))
    p=dict({**Actor.BASE,'lean':-20-8*v+2*math.sin(tm*9),'head':-24,'ua1':146,'fa1':34,'hand1':'open','ua2':-118,'fa2':-26,'hand2':'open','mouth':1.,'eye':1.2,'brow':-1.4,'browy':1.6,'look':(.8,-.5),'th1':26,'sh1':-34,'th2':4,'sh2':-34,'wind':.9,'t':tm}); shot_actor(c,cam,0,KAAL,-30,-77,1.,rim=('#ffc04a',1.,1.4,-.4),mul=(1.06,.90,.80),sh=.3,burn=(bu,11,(.62,.40)),p=p)
    embers(c,W,H,tm,130,5,a=1.,size=1.2); return dict(bloom=1.05,exp=1.04,con=.30,warm=.14,vig=(.5,.45,.90,.78,'#1a0408'))
@shot(t7[16]-.08,t7[21]-.12)
def s42(c,cam,tm,lt,u):
    b=t7[20]-.02; cam.zoom=kf(tm,[(t7[16]-.1,.92),(b,1.02,'lin'),(b+.5,1.18,'io'),(t7[21],1.24,'lin')]); cam.x=kf(tm,[(t7[16]-.1,-130),(b+.5,-50,'io')]); cam.y=kf(tm,[(t7[16]-.1,-150),(b,-120),(b+.55,120,'io')]); hand_cam(cam,tm,.9,3); shake(cam,tm,b,26,.5); a=1-ss(b+.1,b+.8,tm); cavefight(c,cam,tm,.25+.95*a)
    bu=kf(tm,[(t7[16]-.1,.22),(b,.44,'lin'),(b+.36,1.02,'inn')]); x,y=cam.to(-60,-200,40); glow(c,x,y,1200*(.6+.4*a),'#ff7a24',.6*a)
    p=dict({**Actor.BASE,'lean':-28,'head':-28,'ua1':152,'fa1':24,'hand1':'open','ua2':-126,'fa2':-20,'hand2':'open','mouth':1.,'eye':1.2,'brow':-1.4,'browy':1.6,'look':(.8,-.5),'th1':30,'sh1':-44,'th2':8,'sh2':-44,'wind':.9,'t':tm})
    if bu<1: shot_actor(c,cam,0,KAAL,-60,-77+60*ss(b-.2,b+.3,tm),1.,rim=('#ffc04a',1.,1.4,-.4),mul=(1.05,.88,.78),sh=0,burn=(bu,11,(.62,.40)),p=p)
    g=rng('ash7')
    for i in range(320):
        a_,b_,r_,q,s_=g.random(5); s0=clamp((tm-(b-.75)-.62*(1-b_)*1.1)/.95)
        if s0<=0: continue
        yy=lerp(-620+b_*1000,G0-6-r_*64*(1-abs(a_-.5)*1.7),e_in(s0)); ax,ay=cam.to(-60+(a_-.5)*(300+260*s0)+40*math.sin(q*9+tm*3)*(1-s0),yy,-20-80*q); c.drawCircle(ax,ay,(2.6+7*s_*s_)*cam.zoom,P(mix('#1d1517','#ff8a2c',max(0,.95-s0*1.5)),1))
    v=ss(b,b+.7,tm)
    if v>0:   # heap of ash; the horned helmet rings down on top of it
        px,py=cam.to(-60,G0+6,-30); w=290*v*cam.zoom; q=sp([(px-w,py+8,1),(px-w*.55,py-44*v*cam.zoom),(px-w*.08,py-104*v*cam.zoom),(px+w*.42,py-56*v*cam.zoom),(px+w,py+8,1)]); c.drawPath(q,P('#2b2226')); c.save(); c.clipPath(q,S.ClipOp.kIntersect,True); [c.drawCircle(px-w+2*w*g.random(),py-110*g.random()*cam.zoom,2+3*g.random(),P('#6a585c',.8)) for _ in range(120)]; c.restore(); c.drawPath(q,P(INK,1,5))
    f=clamp((tm-b+.12)/.46); bn=abs(math.sin((tm-b-.34)*9))*70*math.exp(-(tm-b-.34)*4.5) if tm>b+.34 else 0; hy=lerp(-560,G0-150,e_in(f))-bn; rot=lerp(-20,190,f)+(math.sin((tm-b-.34)*16)*18*math.exp(-(tm-b-.34)*3.5) if tm>b+.34 else 0)
    if tm>b-.12: cam.push(c,-40); c.translate(-50,hy); c.rotate(rot if f<1 else 176+rot-190); c.translate(0,290*1.0); put(c,helmspr(0)); c.restore()
    embers(c,W,H,tm,90,5,a=lerp(.35,1.,a),size=1.1); return dict(bloom=1.0,exp=1.03,con=.29,warm=.12*a,vig=(.5,.5,.90,.78,'#0a0410'))
@shot(t7[21]-.12,t7[27]-.10)
def s43(c,cam,tm,lt,u):
    """he was standing there the whole time"""
    k=t7[25]-.05; cam.zoom=kf(tm,[(t7[21]-.1,.96),(k,1.16,'io'),(t7[27],1.24,'lin')]); cam.x=kf(tm,[(t7[21]-.1,-30),(k,30,'io')]); cam.y=kf(tm,[(t7[21]-.1,-140),(k,-250,'io')]); hand_cam(cam,tm,.5,4); on=ss(.0,.7,lt); cave(c,cam,tm,lit=.12,moonb=1.); x,y=cam.to(60,-440,260); glow(c,x,y,860,'#8fb6ff',.50*on); halo(c,cam,tm,60,-435,270,240,'#cfdcff',on*.9); moonbeam(c,cam,tm,.32,120)
    p=alive(pose(tm,[(t7[21]-.1,dict(ua1=10,fa1=20,ua2=-26,fa2=96,hand1='open',hand2='fist',mood=1.2,head=2,look=(.2,.3),eye=.85)),(t7[23]-.05,dict(),'io'),(t7[23]+.28,dict(ua1=44,fa1=88,ha1=6,hand1='palm'),'io'),(k,dict(),'io'),(k+.3,dict(ua1=14,fa1=22,ha1=0,head=-2,mood=1.7,hand1='open'),'io')]),tm,20,.6); p.update(wind=-.12+.06*math.sin(tm*1.6),garl=6*math.sin(tm*1.5)); shot_actor(c,cam,0,KRISHNA,60,-30,1.,rim=('#dfe8ff',1.,0,-1),mul=mul3((.30,.32,.55),(1.02,1.02,1.08),on),sh=.4,p=p)
    plane(c,cam,-150,-560,G0+60,ashheap(),1.); embers(c,W,H,tm,26,5,a=.5,x=(0,.5)); motes(c,W,H,tm,40,4,'#cfdcff',.5); return dict(bloom=.9,exp=1.08,con=.24,warm=-.08,vig=(.5,.45,.90,.72,'#05071c'))
@L_
def ashheap():
    def f(c): leather(c,sp([(-290,8,1),(-160,-44),(-20,-104),(120,-56),(290,8,1)]),'#2b2226',5,dot=None); 
    return make(-300,-120,300,20,1.,f)
SKT=(('#2a0f2e','#6a1f3a','#c24a2c','#f7a43c'),'#ffcf7a')
@shot(t7[27]-.10,A('c8',0)-.12)
def s44(c,cam,tm,lt,u):
    """the name people still sing: a temple, lamps, raised hands"""
    b=t7[35]-.03; cam.zoom=kf(tm,[(t7[27]-.1,.80),(b,.96,'io'),(b+.15,1.03,'out'),(A('c8',0),1.09,'lin')]); cam.y=kf(tm,[(t7[27]-.1,-190),(b,-215,'io')]); hand_cam(cam,tm,.5,2); backdrop(c,cam,sky(*SKT,seed=7)); x,y=cam.to(0,-420,500); rays(c,x,y,tm,28,0,1800,'#ffd27a',.20,.10); plane(c,cam,620,0,G0+60,shrine(),1.72); glow(c,x,y,900,'#ffc45a',.5+.05*fbm(tm*6,1)); halo(c,cam,tm*1.5,0,-430,330,260)
    p=alive(dict({**Actor.BASE,'ua1':96,'fa1':52,'hand1':'fist','ha1':10,'ua2':-26,'fa2':96,'hand2':'fist','mood':1.5,'head':0,'look':(.4,.1),'eye':.9,'th1':10,'th2':-24,'sh2':-10}),tm,20,.4); p.update(garl=5*math.sin(tm*1.5),wind=-.06); plane(c,cam,40,0,G0+34,pedestal(),1.); shot_actor(c,cam,0,KRISHNA,0,-60,.98,rim=('#fff0c0',1.,0,-1),sh=.35,p=p)
    for sd in(-1,1):
        for j in range(3):   # hanging bells that swing on the beat
            a=9*math.sin(tm*3.4+j*1.1+(sd>0)); cam.push(c,-60-60*j); c.translate(sd*(250+120*j),-1120+40*j); c.rotate(a); put(c,bellspr()); c.restore()
        for j in range(4): px,py=cam.to(sd*(210+95*j),G0-6+20*j,-60-30*j); kk=cam.k(-60-30*j); plane(c,cam,-60-30*j,sd*(210+95*j),G0+10+20*j,lamp(),.62); glow(c,px,py-60*kk,150*kk,'#ff9a3c',.40); flame(c,px+24*kk,py-6*kk,96*kk,40*kk,tm,j+4*(sd>0))
    g=rng('mari')
    for i in range(46):
        a,b_,z_,r_,q=g.random(5); z=-460+760*z_; X=(a-.5)*1700; Y=((b_+tm*(.13+.10*r_))%1.-.5)*2300; px,py=cam.to(X+40*math.sin(tm*1.4+q*9),Y,z); kk=cam.k(z)*(.7+.5*r_)
        with at(c,px,py,q*360+tm*70,kk): put(c,marigold(i%2))
    for i in range(9):   # the crowd
        x=-560+i*140+30*math.sin(i*2.1); up=.5+.5*math.sin(tm*3.4+i*.8); plane(c,cam,-300-40*(i%2),x*.72,G0+330-46*up-70*(i%3==0),handsup(i%3),.92,4*math.sin(tm*2+i),paint=haze('#1a0a14',.35,(.40,.30,.34)))
    return dict(bloom=.95,exp=1.02+hit(tm,b,.25,.14),con=.27,warm=.08,vig=(.5,.45,.92,.70,'#1a0610'))
TAGS.append((t7[35]-.05,A('c8',0)-.12,'RANCHHOD',540,1190,112,'#8c1f22','jo RANN chhod gaya'))
@L_
def shrine():
    def f(c):
        o=sp([(-250,420,1),(-250,-180),(-210,-400),(-110,-520),(0,-590,1),(110,-520),(210,-400),(250,-180),(250,420,1)]); q=cut(rrect(-430,-760,430,420,4),o); leather(c,q,'#c0562c',6,dot=(14,24,3.4)); c.drawPath(o,P(GOLD,1,26)); [rosette(c,x,y,15,(HOLE,RED,GOLD),8) for x,y,_ in along(o,46)]; c.drawPath(o,P(INK,1,5))
        for y,w in((-760,470),(-860,360),(-950,250)): leather(c,rrect(-w,y-90,w,y,8),mix('#c0562c',GOLD,.25),5,dot=(12,22,3)); band(c,(-w,y-10),(w,y-10),26,GOLD,RED,'tri')
        dome(c,0,-1036,150,'#d98a34'); [dome(c,s*330,-846,70,'#d98a34') for s in(-1,1)]
        for s in(-1,1): leather(c,rrect(s*350-52,-560,s*350+52,420,8),'#d9823a',5,dot=(11,20,3)); [band(c,(s*350-52,y),(s*350+52,y),26,GOLD,RED,'tri') for y in(-530,-250,60,380)]; [rosette(c,s*350,y,34,(GOLD,GREEN,HOLE),11) for y in(-390,-95,220)]
    return make(-480,-1420,480,430,.9,f)
@L_
def pedestal():
    def f(c): 
        for i,(w,y) in enumerate(((330,0),(410,60),(500,120))): leather(c,rrect(-w,y,w,y+66,8),('#d9823a','#c0562c','#a8402a')[i],5,dot=(12,22,3)); band(c,(-w,y+12),(w,y+12),20,GOLD,RED,'dots')
    return make(-520,-10,520,200,1.,f)
@L_
def bellspr():
    def f(c): c.drawLine(0,-500,0,0,P(INK,1,11)); c.drawLine(0,-500,0,0,P('#c98a2c',1,6)); leather(c,sp([(-26,0),(26,0),(44,46),(56,120),(84,160,1),(-84,160,1),(-56,120),(-44,46)]),GOLD,5,dot=(9,16,2.8)); band(c,(-60,112),(60,112),18,RED,GOLD,'dots'); c.drawCircle(0,176,17,P('#a8661e')); c.drawCircle(0,176,17,P(INK,1,4))
    return make(-95,-505,95,200,1.2,f)
@L_
def marigold(v): return make(-32,-32,32,32,1.8,lambda c:rosette(c,0,0,28,(('#f28a1c','#ffc23c','#f28a1c'),('#ffc23c','#fff0b0','#f28a1c'))[v],12))
@L_
def handsup(v):
    """two raised arms, palms together or open"""
    def f(c):
        sk=('#9a6238','#b87a45','#7a4a2c')[v]
        for s in(-1,1):
            with at(c,s*(40 if v else 26),0,s*(10 if v else -4)): leather(c,sp([(-24,320),(-20,60),(-15,0),(15,0),(20,60),(24,320)]),sk,4.5,dot=(8,17,2.4),tex=0); band(c,(-19,40),(19,40),18,GOLD,RED,'tri'); 
            with at(c,s*(40 if v else 26),0,180+s*(14 if v else -4)): put(c,sp_hand(sk,'palm' if v!=1 else 'open'))
    return make(-150,-110,150,330,1.3,f)

# ================================================================================================== c8  you
t8=[A('c8',i) for i in range(35)]; SKB2=(('#0a0f28','#141d44','#22305f'),)
@L_
def fanblade():
    def f(c): leather(c,sp([(18,-20,1),(90,-34),(360,-46),(420,-30),(430,0),(420,30),(360,40),(90,22),(18,20,1)]),'#6a5a6a',4.5,dot=(11,22,2.6)); band(c,(330,0),(400,0),58,'#c9b48a','#7a4a4a','chev')
    return make(0,-60,440,60,1.,f)
def fan(c,cam,t,x,y,z,sp_=9.,sc=1.):
    cam.push(c,z); c.translate(x,y); c.scale(sc,sc*.34); c.drawLine(0,-900,0,0,P(INK,1,26)); c.drawLine(0,-900,0,0,P('#8a7a80',1,16))
    for i in range(3): 
        for g_,al in((0,.95),(-9,.35),(-18,.18)) if sp_>5 else ((0,1.),):
            c.save(); c.rotate(t*sp_*57.3+i*120+g_); put(c,fanblade(),S.Paint(Alphaf=al)); c.restore()
    c.scale(1,1/.34); rosette(c,0,0,64,('#c9b48a','#7a4a4a','#c9b48a'),14); c.restore()
@L_
def room():
    def f(c):
        leather(c,rrect(-1300,-1500,1300,560,1),'#33406f',5,dot=None,deco=lambda c:[rosette(c,x+(y//150%2)*75,y,24,('#3f4f86','#2b3661','#3f4f86'),8,holes=False) for y in range(-1450,560,150) for x in range(-1250,1300,150)])
        c.drawRect(S.Rect.MakeLTRB(-470,-560,-60,40),P('#0c1330')); g=rng('win')
        for i in range(8): x=-460+i*52; h=g.uniform(90,260); c.drawRect(S.Rect.MakeLTRB(x,40-h,x+46,40),P('#1c2650')); [c.drawRect(S.Rect.MakeLTRB(x+7+k*18,40-h+14+j*28,x+17+k*18,40-h+28+j*28),P('#ffc14a' if g.random()<.4 else '#2b3a70')) for j in range(int(h//28)-1) for k in range(2)]
        c.drawCircle(-180,-420,58,P('#f3ead0')); c.drawCircle(-158,-432,52,P('#0c1330')); q=cut(rrect(-500,-590,-30,70,10),rrect(-470,-560,-60,40,4)); leather(c,q,'#8a5a3a',5,dot=(9,20,2.8)); c.drawLine(-265,-560,-265,40,P('#8a5a3a',1,16)); c.drawLine(-470,-260,-60,-260,P('#8a5a3a',1,16))
        for s in(-1,1): x=-265+s*270; leather(c,sp([(x-60,-640,1),(x+60,-640,1),(x+70*s+30,-200),(x+60+20*s,110,1),(x,90),(x-60+20*s,110,1),(x-44,-200)]),'#a8402a',5,dot=(12,24,3),deco=lambda c:[c.drawLine(x-50+i*20,-640,x-60+i*24,110,P(INK,.35,4)) for i in range(6)])
        band(c,(-640,-640),(110,-640),30,GOLD,RED,'dots')
    return make(-1310,-1510,1310,570,.62,f)
@L_
def bedspr():
    def f(c):
        leather(c,sp([(-600,-250,1),(-560,-300),(-500,-250,1),(-490,250,1),(-600,250,1)]),'#7a4a2c',5,dot=(12,22,3)); leather(c,rrect(-560,60,620,170,20),'#7a4a2c',5,dot=(12,24,3)); leather(c,rrect(-500,-30,610,80,26),'#e6dcc8',5,dot=(12,26,3)); [leather(c,rrect(x-22,150,x+22,250,6),'#5b3320',4) for x in(-520,570)]
        leather(c,sp([(-490,-34),(-480,-98),(-330,-112),(-200,-86),(-190,-32),(-330,-18)]),'#c9d4e8',4.5,dot=(12,20,3)); 
    return make(-620,-320,640,260,1.1,f)
@L_
def quilt():
    def f(c):
        q=sp([(-170,40,1),(-176,-40),(-120,-150),(60,-170),(300,-150),(470,-120),(560,-60),(590,70,1),(200,96),(-40,84)])
        def d(c):
            for j,y in enumerate(range(-160,90,56)):
                for i,x in enumerate(range(-160,590,56)): c.drawRect(S.Rect.MakeLTRB(x,y,x+56,y+56),P(('#2f6b86','#c9572c','#e0a02e','#4a3f7a')[(i*2+j*3)%4])); rosette(c,x+28,y+28,17,('#ffe9b0',('#c9572c','#2f6b86','#a92c22','#e0a02e')[(i+j)%4]),8,holes=False); c.drawRect(S.Rect.MakeLTRB(x,y,x+56,y+56),P(INK,.55,3))
        leather(c,q,'#2f6b86',5,deco=d,dot=(11,20,3))
    return make(-190,-185,600,110,1.2,f)
def phone(tm,on=1.):
    def f(c):
        with at(c,0,62,0): c.drawPath(rrect(-20,-70,20,70,9),P(INK)); c.drawPath(rrect(-15,-65,15,65,6),P('#1a2030')); 
    return f
ICON=('heart','chat','mail','play','rupee','bell')
def chip(c,x,y,rot,k,kind,a=1.):
    """a notification with an arrowhead"""
    col=dict(heart='#d8304a',chat='#2f9a5a',mail='#2f6fc4',play='#e0531e',rupee='#c98a1c',bell='#7a3fa8')[kind]
    with at(c,x,y,rot,k):
        c.drawLine(-120,0,-52,0,P(INK,a,11)); c.drawLine(-120,0,-52,0,P('#e8c878',a,5)); q=sp([(-52,-40,1),(34,-40,1),(84,0,1),(34,40,1),(-52,40,1)]); c.drawPath(q,P(col,a)); c.drawPath(q,P('#ffffff',.25*a,6)); c.drawPath(q,P(INK,a,5)); w=P('#fff6dc',a)
        with at(c,-8,0,-rot if abs(rot)>90 else 0):
            if kind=='heart': c.drawPath(sp([(0,22,1),(-26,-2),(-20,-20),(-4,-16),(0,-8,1),(4,-16),(20,-20),(26,-2)]),w)
            elif kind=='chat': c.drawPath(rrect(-24,-20,24,12,9),w); c.drawPath(poly([(-10,10),(4,10),(-12,24)]),w); [c.drawCircle(i*12,-4,3.4,P(col,a)) for i in(-1,0,1)]
            elif kind=='mail': c.drawPath(rrect(-25,-17,25,18,3),w); c.drawPath(poly([(-25,-15),(0,6),(25,-15)],False),P(col,a,4))
            elif kind=='play': c.drawPath(poly([(-14,-20),(22,0),(-14,20)]),w)
            elif kind=='rupee': [c.drawLine(-14,yy,16,yy,P('#fff6dc',a,5)) for yy in(-18,-7)]; c.drawPath(poly([(-14,-18),(2,-18),(8,-7),(2,4),(-14,4),(12,24)],False),P('#fff6dc',a,5))
            else: c.drawPath(sp([(-20,14,1),(-15,0),(-13,-14),(0,-24),(13,-14),(15,0),(20,14,1)]),w); c.drawCircle(0,20,5,w)
def clock(c,cam,z,x,y,s_,a=1.):
    px,py=cam.to(x,y,z); k=cam.k(z); 
    with at(c,px,py,cam.roll,k): leather(c,rrect(-150,-62,150,62,14),'#1b1420',5,dot=(12,22,3)); glow(c,0,0,190,'#ff3a2c',.32*a); text(c,s_,0,34,'Poppins-Black.ttf',86,'#ff5a44',0,a=a)
def bedman(c,cam,tm,ps,sc=.92,light=1.,q=0.):
    """the man of today in his bed; his head is on the left, face to the ceiling"""
    plane(c,cam,30,0,G0-180,bedspr(),1.); r=dict({**Actor.BASE,'flip':1.,'lean':0,'t':tm,'legs':False},**ps); r['eye']*=1.
    shot_actor(c,cam,20,MODERN,110,G0-292,sc,rot=-90,rim=(mix('#7f8fd0','#a9dcff',light),1.,-.2,-1.),mul=mul3((.42,.46,.74),(.80,.92,1.12),light),sh=.3,p=r)
    b=1+.018*math.sin(tm*1.7); plane(c,cam,10,lerp(150,16,q),G0-196-46*q,quilt(),1.0+.04*q,paint=haze('#141d44',.12,mul3((.45,.5,.78),(.8,.86,1.02),light)),sy=b)
def bedroom(c,cam,tm,light=1.,fsp=11.,clk='2:47'):
    c.clear(rgb('#0a0f24')); plane(c,cam,420,120,60,room(),1.25,paint=haze('#141d44',.18,mul3((.55,.58,.85),(.72,.78,1.02),light))); clock(c,cam,400,330,-330,clk); fan(c,cam,tm,40,-560,140,fsp,1.); plane(c,cam,60,0,G0+60,groundstrip('#2b2f5c'),1.)
def phonepos(cam,x=-255,y=None): return cam.to(x,G0-700 if y is None else y,0)
@shot(A('c8',0)-.12,t8[7]-.10)
def s45(c,cam,tm,lt,u):
    b=t8[3]-.02; cam.zoom=kf(tm,[(t8[0]-.15,1.5),(t8[2],.92,'out'),(t8[7],1.03,'lin')]); cam.x=kf(tm,[(t8[0]-.15,40),(t8[2],0,'out')]); cam.y=kf(tm,[(t8[0]-.15,-420),(t8[2],-130,'out'),(t8[7],-90,'lin')]); cam.roll=kf(tm,[(t8[0]-.15,-8),(t8[2],0,'out')]); hand_cam(cam,tm,.6,3); shake(cam,tm,b,10)
    bedroom(c,cam,tm); px,py=cam.to(-330,G0-600,0); glow(c,px,py,620*cam.zoom,'#7fc4ff',.50+.06*fbm(tm*8,1))
    bedman(c,cam,tm,dict(ua1=96,fa1=46,ha1=0,hand1='fist',ua2=88,fa2=52,hand2='fist',head=6,look=(.8,-.1),eye=.62+.1*math.sin(tm*3),brow=-.5,bags=1.,mood=-1.,prop1=phone(tm)))
    hx,hy=-372,G0-640; g=rng('chips8'); X=(-560,520)
    for i in range(18):   # tonight's arrows
        t0=t8[1]+.05+i*.13; v=(tm-t0)/.42; 
        if v<0: continue
        a0=g.uniform(0,1); an=math.radians(-20-140*a0) if i%3 else math.radians(20+20*a0); d=g.uniform(520,900); ex,ey=hx+math.cos(an)*d,hy+math.sin(an)*d; sx,sy=hx,hy
        if v<1.5: e=e_out(clamp(v)); x,y=lerp(ex,hx+60*math.cos(an),e),lerp(ey,hy+60*math.sin(an),e); px,py=cam.to(x,y,-60); al=1-ss(1.1,1.5,v); chip(c,px,py,math.degrees(an)+180,.92*cam.zoom*(1+.12*math.exp(-abs(v-1)*9)),ICON[i%6],al)
    return dict(bloom=.85,exp=1.12,con=.24,warm=-.12,vig=(.5,.5,.92,.70,'#05071c'))
@shot(t8[7]-.10,t8[9]-.12)
def s46(c,cam,tm,lt,u):
    """the room turns on its side: lying down, he is still standing guard"""
    r_=e_io(clamp(lt/.55)); cam.roll=lerp(8,90,r_); cam.zoom=lerp(1.2,1.62,r_)*(1+.05*u); cam.x=lerp(-120,-298,r_); cam.y=lerp(90,G0-395,r_); hand_cam(cam,tm,.4,3); bedroom(c,cam,tm,fsp=11.); px,py=cam.to(-330,G0-640,0); glow(c,px,py,640*cam.zoom,'#7fc4ff',.55+.08*fbm(tm*8,1))
    dr=ss(.55,1.25,lt); bedman(c,cam,tm,dict(ua1=96,fa1=46,hand1='fist',ua2=88,fa2=52,hand2='fist',head=6+9*dr,look=(.8,-.1),eye=lerp(.55,.16,dr)+.35*max(0,math.sin(lt*6-3.6))*dr,brow=-.6,bags=1.,mood=-1.,mouth=.35*dr,prop1=phone(tm)))
    return dict(bloom=.85,exp=1.14,con=.24,warm=-.12,vig=(.5,.45,.88,.76,'#05071c'))
@shot(t8[9]-.12,t8[15]-.10)
def s47(c,cam,tm,lt,u):
    """same tiredness, five thousand years apart"""
    o=e_back(clamp(lt/.42)); nod=5*math.sin(tm*1.9); cut_=W/2; W2=W/2
    def side(ch,cm,left):
        if left: backdrop(ch,cm,sky(*SKD,seed=12)); plane(ch,cm,700,0,G0+60,hills(2,'#8a6a7a','#5a4a66'),1.4,paint=haze('#ffd0a0',.3)); k=alive(dict({**Actor.BASE,'lean':9+nod*.5,'head':13+nod,'eye':.30+.10*math.sin(tm*2.3),'brow':-.8,'mood':-1.2,'bags':1.,'ua1':40,'fa1':40,'hand1':'fist','prop1':lambda c_:at_draw(c_,sp_sword(),0,14,180-150,1.05)}),tm,1,.4); shot_actor(ch,cm,0,KINGOLD,0,-30,1.,rim=('#fff0c0',1.,0,-1),sh=.35,p=k)
        else: ch.clear(rgb('#0a0f24')); plane(ch,cm,500,-260,60,room(),1.2,paint=haze('#141d44',.2,(.62,.68,.95))); x,y=cm.to(-300,-330,0); glow(ch,x,y,520,'#7fc4ff',.5); k=alive(dict({**Actor.BASE,'flip':-1.,'lean':9+nod*.5,'head':13+nod,'eye':.30+.10*math.sin(tm*2.3),'brow':-.8,'mood':-1.2,'bags':1.,'ua1':46,'fa1':88,'hand1':'fist','ua2':40,'fa2':90,'hand2':'fist','prop1':phone(tm)}),tm,1,.4); shot_actor(ch,cm,0,MODERN,0,-30,1.,rim=('#a9dcff',1.,-1,-.6),mul=(.84,.94,1.10),sh=.35,p=k)
    z=lerp(1.30,1.42,u)
    for left in(True,False):
        c.save(); c.clipRect(S.Rect.MakeLTRB(0,0,W2,H) if left else S.Rect.MakeLTRB(W2,0,W,H)); c.translate((-1 if left else 1)*(1-o)*W2,0); cm=Cam(W,H,(-1 if left else 1)*(-1)*(W/4)/z+(24 if left else -24),-430,0,z,0); side(c,cm,left); c.restore()
    band(c,(W2,-20),(W2,H+20),34,GOLD,RED,'tri'); return dict(bloom=.7,exp=1.08,con=.24,warm=0,vig=(.5,.45,.95,.60,'#0a0818'),flash=.5*math.exp(-lt/.06))
@L_
def beamspr():
    def f(c): leather(c,sp([(-430,0),(-410,-16),(-200,-20),(0,-34),(200,-20),(410,-16),(430,0),(410,14),(200,12),(0,20),(-200,12),(-410,14)]),'#c98a2c',5,dot=(9,20,2.6)); rosette(c,0,-6,42,(GOLD,RED,GOLD),12); [rosette(c,x,0,20,(GOLD,RED),8) for x in(-412,412)]
    return make(-445,-60,445,40,1.2,f)
@L_
def pan(col='#c98a2c'):
    def f(c): leather(c,sp([(-170,0,1),(-150,40),(-80,78),(0,88),(80,78),(150,40),(170,0,1),(0,14)]),col,5,dot=(11,20,3)); band(c,(-166,4),(166,4),20,GOLD,RED,'dots')
    return make(-180,-14,180,100,1.3,f)
@shot(t8[15]-.10,t8[19]-.10)
def s48(c,cam,tm,lt,u):
    a,n,b=t8[15]-.02,t8[16]+.02,t8[17]-.02; ang=kf(tm,[(a,0),(a+.26,17,'out'),(a+.6,13,'io'),(n,13),(b-.02,6,'io'),(b+.24,-20,'out'),(b+.6,-15,'io'),(t8[19],-16)])*-1
    cam.zoom=kf(tm,[(a-.1,.84),(b,.88,'lin'),(b+.4,1.0,'io')]); cam.x=kf(tm,[(b-.1,0),(b+.5,170,'io')]); cam.y=kf(tm,[(b-.1,-150),(b+.5,-60,'io')]); hand_cam(cam,tm,.5,3); shake(cam,tm,a+.05,12); shake(cam,tm,b+.06,18); nt=ss(b-.05,b+.35,tm)
    sky2(c,cam,sky(*SKG),sky(*SKN,holes=150,seed=5),nt); x,y=cam.to(0,-300,900); rays(c,x,y,tm,26,0,1900,'#ffe9a0' if nt<.5 else '#8fa0ff',.16); stars(c,cam,tm,90,5,.8,nt) if nt>0 else None
    plane(c,cam,60,0,G0+20,column8(),1.); py=-520; cam.push(c,0); c.translate(0,py); c.rotate(ang); put(c,beamspr()); c.restore(); r=math.radians(ang)
    for sd in(-1,1):
        X,Y=sd*412*math.cos(r),py+sd*412*math.sin(r); sw=3*math.sin(tm*2.6+sd)+(ang*.25); cam.push(c,-10); c.translate(X,Y); c.rotate(sw)
        for q in(-150,0,150): c.drawLine(0,0,q,520,P(INK,1,8)); c.drawLine(0,0,q,520,P(GOLD,1,3.6))
        if sd<0:
            k=ss(n-.05,n+.5,tm); g=rng('pile')
            for i in range(26):   # gold: dropped in, then thrown off
                v=clamp((tm-a+.10-i*.006)/.16); r_=i/26; x=(g.random()-.5)*(260-200*r_); y=508-150*r_-g.random()*10; fl=clamp((tm-b-.02-.01*i)/.8); xx=x+fl*(-500+g.uniform(-300,500)); yy=lerp(-900,y,e_in(v))-1150*fl+1500*fl*fl
                with at(c,xx,yy,g.uniform(0,360)+fl*500,.82*(1-.0*k),.82*g.uniform(.45,1.)): put(c,coin(),haze('#8a8a8a',.35*k*(fl<=0),(1,1,1)))
        else:
            v=e_back(clamp((tm-b+.16)/.30)); 
            if v>0:
                with at(c,0,378-(1-v)*760,-24+3*math.sin(tm*2)): 
                    put(c,moon(230,.40),S.Paint(Alphaf=clamp(v*2)))
                    if v>.2: MODERN.draw(c,64,60,-90+16,.52,eye=0,mood=1.4,ua1=-8,fa1=138,ha1=0,ua2=-4,fa2=130,head=-6,th1=30,sh1=-46,th2=22,sh2=-40,t=tm)
        with at(c,0,520): put(c,pan())
        c.restore()
    return dict(bloom=lerp(.55,.9,nt),exp=lerp(.98,1.12,nt),con=.27,warm=lerp(.10,-.18,nt),vig=(.5,.45,.92,.70,mix('#6a1c06','#060a26',nt)),flash=hit(tm,b,.35,.07))
@L_
def column8():
    def f(c): leather(c,sp([(-40,-560,1),(40,-560,1),(30,-300),(34,-60),(80,-20,1),(210,0,1),(220,50,1),(-220,50,1),(-210,0,1),(-80,-20,1),(-34,-60),(-30,-300)]),'#a8661e',5,dot=(11,22,3)); band(c,(-34,-260),(34,-260),30,GOLD,RED,'tri'); band(c,(-200,24),(200,24),26,GOLD,RED,'dots')
    return make(-230,-570,230,60,1.1,f)
@L_
def leaf(n,s_,hl):
    """one strip of palm leaf with its line of the verse; hl = letters that will glow"""
    def f(c): leather(c,sp([(-470,-62,1),(-200,-68),(200,-64),(470,-60,1),(476,0),(470,62,1),(200,66),(-200,64),(-470,60,1),(-476,0)]),'#e2bd78',5,dot=None,shade=.35,light='#f8e2ae',deco=lambda c:[c.drawLine(-470,y,470,y+g_,P('#a8743a',.35,2.4)) for y,g_ in((-40,3),(-18,-2),(6,2),(30,-3),(46,2))]); [hole(c,x,0,11,True,'#3a1d0f') for x in(-405,405)]; text(c,s_,0,24,'TiroDevanagariSanskrit-Regular.ttf',68,'#3a1206',0)
    return make(-485,-80,485,80,1.8,f)
VERSE=('युक्ताहारविहारस्य','युक्तचेष्टस्य कर्मसु ।','युक्तस्वप्नावबोधस्य','योगो भवति दुःखहा ॥')   # Bhagavad Gita 6.17
@shot(t8[19]-.10,t8[31]-.10)
def s49(c,cam,tm,lt,u):
    a,b=t8[23]-.05,t8[27]-.05; cam.zoom=lerp(1.0,1.06,u); cam.y=lerp(-170,-150,u); hand_cam(cam,tm,.4,3); k=kf(tm,[(a,.5),(a+.4,.18,'io'),(b,.18),(b+.4,.82,'io'),(t8[31]-.3,.82),(t8[31],.5,'io')])   # 0 all night, 1 all day
    X=W*(1-k); ang=8*math.sin(tm*.9)
    c.save(); c.clipRect(S.Rect.MakeLTRB(0,0,X,H)); backdrop(c,cam,sky(*SKN,holes=150,seed=5)); stars(c,cam,tm,100,5,.9); c.restore(); c.save(); c.clipRect(S.Rect.MakeLTRB(X,0,W,H)); backdrop(c,cam,sky(*SKG)); c.restore()
    cx,cy=cam.to(0,-760,300); R=225*cam.zoom; c.save(); c.clipRect(S.Rect.MakeLTRB(0,0,X,H)); glow(c,cx,cy,520,'#b9c8ff',.5); 
    with at(c,cx,cy,0,R/210): put(c,moon(210))
    c.restore(); c.save(); c.clipRect(S.Rect.MakeLTRB(X,0,W,H)); rays(c,cx,cy,tm,26,0,1700,'#ffe9a0',.20); 
    with at(c,cx,cy,tm*8,R/210): put(c,disc(210))
    c.restore(); c.drawLine(X,0,X,H,P('#fff3c8',.9,7)); c.drawLine(X,0,X,H,P('#ffe08a',.35,30,blur=12)); hole(c,X,cy,16)
    for i,l in enumerate(VERSE):   # leaves slide in like a manuscript being opened
        v=e_back(clamp((lt-.06-.09*i)/.34),1.1); 
        if v<=0: continue
        lit=(i==2 and tm>a) or (i==3 and tm>t8[29]); y=-330+i*150; sc=1.0+.045*(1 if (i==2 and a<=tm) else 0)*ss(a,a+.25,tm); dim=(i<2)*ss(a-.1,a+.3,tm)
        plane(c,cam,-20*i,(1-v)*(1100 if i%2 else -1100),y+4*math.sin(tm*1.5+i),leaf(i,l,0),sc,1.2*math.sin(tm*1.1+i),paint=haze('#1a1230',.30*dim))
        if i==2:   # sleep glows, then waking
            px,py=cam.to(0,y,-40); wd=lambda q:width(q,'TiroDevanagariSanskrit-Regular.ttf',68); F_=wd(l); K_=cam.k(-40)*sc; w1,w2,w3=wd('युक्त'),wd('युक्तस्वप्ना'),wd('युक्तस्वप्नावबोध')
            for on,col,x0,x1 in((ss(a,a+.25,tm)*(1-ss(b-.1,b+.15,tm)),'#3f6fe0',w1,w2),(ss(b,b+.25,tm),'#e06a14',w2,w3)):
                if on>0: q=rrect(px+(x0-F_/2-7)*K_,py-52*K_,px+(x1-F_/2+5)*K_,py+50*K_,16); c.drawPath(q,P(mix('#ffffff',col,.42*on),1,blend='Multiply')); c.drawPath(q,P(col,on,6))
    tag(c,'BHAGAVAD GITA 6.17',W/2,1650,60,'#8c1f22',GOLD,clamp((lt-.35)/.2))
    return dict(bloom=.7,exp=1.03,con=.24,warm=0,vig=(.5,.45,.95,.60,'#0a0818'))
@shot(t8[31]-.10,A('c9',0)-.12)
def s50(c,cam,tm,lt,u):
    o=t8[32]; off=ss(o,o+.12,tm); cam.zoom=lerp(.98,1.10,e_io(u)); cam.x=lerp(-60,-90,u); cam.y=lerp(-60,40,e_io(u)); hand_cam(cam,tm,.4,3); L=1-off; bedroom(c,cam,tm,light=lerp(.35,1.,L),fsp=5.2,clk='10:30'); px,py=cam.to(-330,G0-600,0); glow(c,px,py,620*cam.zoom,'#7fc4ff',.5*L); mx,my=cam.to(-330,-760,200); beam(c,mx,my,8,1800,50,330,'#b9c8ff',.26*off)
    q=ss(o+.05,o+.6,tm); bedman(c,cam,tm,dict(ua1=lerp(96,-10,q),fa1=lerp(46,140,q),hand1='fist' if q<.3 else 'open',ua2=lerp(88,-6,q),fa2=lerp(52,136,q),hand2='open',head=lerp(6,-3,q),look=(.8,-.1),eye=.4*(1-q),brow=-.2,bags=lerp(1.,.3,q),mood=lerp(-.8,1.5,q),prop1=phone(tm) if q<.35 else None),light=lerp(.62,1.,L),q=q); motes(c,W,H,tm,34,4,'#cfdcff',.5*off)
    return dict(bloom=.85,exp=1.14,con=.22,warm=-.12,vig=(.5,.55,.90,.72,'#05071c'))

# ================================================================================================== c9  the world outside
t9=[A('c9',i) for i in range(29)]
@shot(A('c9',0)-.12,t9[7]-.10)
def s51(c,cam,tm,lt,u):
    v=e_io(u); cam.zoom=lerp(1.0,1.16,v); cam.z=lerp(-150,260,v); cam.y=-110; cam.x=lerp(-40,10,v); hand_cam(cam,tm,.5,3); b=ss(.15,.95,u)
    backdrop(c,cam,sky(('#fff0c0','#ffd98a','#f7b060'),'#ffffff')); x,y=cam.to(10,-120,1300); glow(c,x,y,1000,'#fff3d0',.6+.3*b); rays(c,x,y,tm,22,0,1500,'#fffbe8',.25)
    X=lerp(-190,60,e_io(clamp(u*1.05))); z=lerp(120,900,v); st=math.sin(tm*5.6); p=dict({**Actor.BASE,'th1':26*st+4,'th2':-26*st+4,'sh1':-10-24*max(0,-st),'sh2':-10-24*max(0,st),'ua1':-16*st,'ua2':16*st,'fa1':18,'fa2':18,'lean':5,'head':2+5*math.sin(tm*2),'t':tm,'wind':-.25,'eye':.8})
    for v_,z_,col,h in((1,1150,'#6a4a4a',(20,-60,360,560)),(2,620,'#3a2a3a',(0,-60,430,660))):
        if z_==620: shot_actor(c,cam,z,KINGOLD,X,20-9*abs(st),1.,rim=('#fff6d8',1.,1,-.8),mul=(.42,.32,.36),sh=.2,p=p)
        plane(c,cam,z_,0,0,rockframe(v_,col,h,edge='#fff0c0'),cover_(cam,z_,1700,1.2),paint=haze('#ffcf8a',.20 if z_>1000 else .04))
    beam(c,x,y,24,1900,120,520,'#fff0c8',.24*b); beam(c,x,y,-20,1900,100,460,'#fff0c8',.20*b); plane(c,cam,-240,0,0,soft('rockframe',7,3,'#1c1420',(0,-40,520,860)),cover_(cam,-240,1700,1.05)); motes(c,W,H,tm,50,3,'#fff3d0',.7)
    return dict(bloom=1.0,exp=1.0+.12*b,con=.24,warm=.05,vig=(.5,.45,.92,.72,'#1a0c10'),flash=ss(.86,1.,u)*.55,flashc='#fff6dc')
VILL=('MAN','MAN2','QUEEN','CHILD','FRIEND')
@L_
def tinyhut(v):
    def f(c): leather(c,rrect(-90,-110,90,0,3),('#c98a52','#b9704a','#d0a060')[v],4,dot=(9,18,2.4)); arch(c,0,0,54,80,'#3a1a18','#ffb84a',5); leather(c,sp([(-130,-100,1),(-70,-170),(0,-204,1),(70,-170),(130,-100,1),(0,-116)]),('#8a5a2c','#7a4a2c','#6a4a2a')[v],4,dot=(9,16,2.4),deco=lambda c:[c.drawLine(-130+i*22,-100,i*2-12,-204,P(INK,.4,3)) for i in range(13)])
    return make(-140,-215,140,10,1.4,f)
def folk(c,cam,z,x,y,h,i,tm,look=1,jump=0.,face=1):
    """a tiny villager: hop, wave, stare up"""
    nm=VILL[i%5]; up=(i*7+int(tm*2.2+i*.37))%3; key=f'v{up}'; kw=(dict(ua1=150,fa1=20,ua2=-20,hand1='palm',head=-24,look=(.3,-1.),mouth=.6,mood=1),dict(ua1=60,fa1=70,ua2=-50,fa2=-20,hand1='open',head=-28,look=(.3,-1.),mouth=.8),dict(ua1=20,fa1=30,ua2=-20,head=-26,look=(.3,-1.),mouth=.3))[up]
    if nm=='QUEEN': kw={k:v for k,v in kw.items()}
    s_=mini(nm,key,.30,**kw); A_=globals()[nm]; sc=h/(1150*A_.scale) ; hop=abs(math.sin(tm*6+i*1.3))*h*.16*jump; plane(c,cam,z,x,y-470*A_.scale*sc-hop,s_,sc*face,2.5*math.sin(tm*5+i),sy=sc)
@shot(t9[7]-.10,t9[15]-.10)
def s52(c,cam,tm,lt,u):
    """they look like ordinary people, until the camera finds his feet"""
    k=t9[11]-.06; cam.zoom=kf(tm,[(t9[7]-.1,3.3),(k-.35,2.9,'lin'),(k+.30,.80,'io'),(t9[15],.76,'lin')]); cam.y=kf(tm,[(t9[7]-.1,372),(k-.35,366,'lin'),(k+.30,-20,'io'),(t9[15],-36)]); cam.x=kf(tm,[(t9[7]-.1,-150),(k-.35,-90,'lin'),(k+.30,0,'io')]); cam.roll=kf(tm,[(k-.35,0),(k,3,'io'),(k+.35,0,'io')]); hand_cam(cam,tm,.35 if tm<k-.3 else .7,3)
    backdrop(c,cam,sky(('#8fc4d8','#cfe0c8','#ffe2a0','#f7b868'),'#fff6d8',seed=14)); x,y=cam.to(260,-560,1700); plane(c,cam,1700,260,-560,disc(200),1.3,tm*5); 
    for i,(z,x,y,v,s_) in enumerate(((1300,-560,-520,1,1.3),(1200,480,-250,2,1.2),(900,-420,-60,0,1.0))): plane(c,cam,z,x+30*math.sin(tm*.3+i),y,cloud(v,'#fff6e0','#f0c8a0'),s_,paint=haze('#ffe8b8',.25))
    plane(c,cam,1000,0,G0+40,hills(2,'#7a9a5a','#4a6a4a'),1.2,paint=haze('#ffe8b8',.35)); plane(c,cam,60,0,G0+16,groundstrip('#a8783a'),1.)
    for i in range(12): g=rng('fr',i); plane(c,cam,40-6*i,-620+i*112+g.uniform(-26,26),G0+14,(tinyhut(i%3) if i%2 else tree(i%3,'#4d8a3c','#7fb04a')),.42 if i%2 else .20)
    st=ss(k-.2,k+.5,tm); p=alive(dict({**Actor.BASE,'ua1':lerp(14,54,st),'fa1':lerp(18,96,st),'ha1':20*st,'hand1':'open','ua2':-14,'fa2':24,'lean':6+5*st,'head':13+4*st,'look':(.4,.95),'eye':1.12,'browy':1.3,'brow':-.6,'mood':-.2,'mouth':.4*st}),tm,2,.9); p.update(wind=-.2); shot_actor(c,cam,0,KINGOLD,30,-30,1.,rim=('#fff6d8',1.,.2,-1),sh=.35,p=p)
    for i in range(15):
        g=rng('fk',i); x=-520+i*74+g.uniform(-14,14); 
        if -60<x<120 and i%2: x+=170
        folk(c,cam,-30-4*i,x,G0+20+g.uniform(0,40),128+g.uniform(-10,16),i,tm,jump=.4+.8*st,face=1 if x<30 else -1)
    if tm<k-.2: 
        for i in range(3): folk(c,cam,-60,-230+i*92,G0+40,96,i,tm,jump=.2,face=1)
    return dict(bloom=.6,exp=1.0,con=.25,warm=.04,vig=(.5,.45,.92,.58,'#3a1c0c'),zoomblur=.03*math.exp(-((tm-k)/.14)**2))
@shot(t9[15]-.10,t9[20]-.10)
def s53(c,cam,tm,lt,u):
    """one of them, in the palm of his hand"""
    b=t9[17]-.05; cam.zoom=kf(tm,[(t9[15]-.1,1.36),(t9[20],1.58,'lin')]); cam.x=lerp(110,130,u); cam.y=lerp(-420,-440,u); cam.roll=lerp(-2,1,u); hand_cam(cam,tm,.6,3)
    backdrop(c,cam,sky(('#8fc4d8','#cfe0c8','#ffe2a0','#f7b868'),'#fff6d8',seed=14)); plane(c,cam,1300,-300,-300,cloud(1,'#fff6e0','#f0c8a0'),1.3,paint=haze('#ffe8b8',.25)); plane(c,cam,1000,0,G0+40,hills(2,'#7a9a5a','#4a6a4a'),1.2,paint=haze('#ffe8b8',.35))
    q=lerp(0,1,ss(t9[15],t9[15]+.3,tm)); p=alive(dict({**Actor.BASE,'ua1':44,'fa1':74,'ha1':-28,'hand1':'open','ua2':-10,'fa2':20,'lean':7,'head':6-7*q,'look':(.95,.35),'eye':1.12,'browy':1.2+.5*q,'brow':-.7,'mood':-.1,'mouth':.35*q}),tm,2,.5); p.update(wind=-.2); shot_actor(c,cam,0,KINGOLD,-60,-30,1.,rim=('#fff6d8',1.,.2,-1),sh=.35,p=p)
    # his palm: where the forearm really ends
    u1,f1=math.radians(p['ua1']-p['lean']),math.radians(p['ua1']+p['fa1']-p['lean']); l=math.radians(p['lean']); sx,sy=96*math.cos(l)+292*math.sin(l),96*math.sin(l)-292*math.cos(l); ex,ey=sx+150*math.sin(u1),sy+150*math.cos(u1); hx,hy=ex+136*math.sin(f1),ey+136*math.cos(f1); hx+=-60+34; hy+=-30-34
    s_=dict(ua1=150,fa1=20+20*math.sin(tm*12),ua2=-30,fa2=40,hand1='palm',head=-20,look=(.6,-.7),mouth=.7,mood=1.2,t=tm); shot_actor(c,cam,-20,MAN,hx,hy-470*.185-6*abs(math.sin(tm*7)),.185,rim=('#fff6d8',1.,0,-1),sh=.2,flip=-1,p={**Actor.BASE,**s_})
    if tm<b+.1:   # the question itself
        a=e_back(clamp((tm-t9[15]+.05)/.25)); px,py=cam.to(260,-760,-60)
        if a>0:
            with at(c,px,py,8*math.sin(tm*3),a): text(c,'?',0,90,'Baloo2-XB.ttf',300,'#ffc93c',12,'#3a120a')
    else:
        a=clamp((tm-b)/.2); 
        with at(c,W/2,360,-3,lerp(1.6,1.,e_out(a))): tag(c,'PART 2',0,0,150,'#8c1f22',GOLD,1.) 
    return dict(bloom=.6,exp=1.0+hit(tm,b,.25,.1),con=.25,warm=.04,vig=(.5,.45,.92,.60,'#3a1c0c'),zoomblur=.03*hit(tm,b,1,.1))
@L_
def bigbell():
    def f(c): c.drawLine(0,-900,0,0,P(INK,1,26)); c.drawLine(0,-900,0,0,P('#c98a2c',1,15)); leather(c,sp([(-60,-10),(60,-10),(104,90),(136,250),(210,350,1),(-210,350,1),(-136,250),(-104,90)]),GOLD,7,dot=(16,28,4.4)); band(c,(-138,236),(138,236),38,RED,GOLD,'dots'); rosette(c,0,140,60,(HOLE,RED,GOLD),14)
    return make(-220,-905,220,360,1.1,f)
@shot(t9[20]-.10,t9[23]-.10)
def s54(c,cam,tm,lt,u):
    """small people, big bell"""
    b=t9[20]+.10; b2=t9[21]+.06; cam.zoom=lerp(.94,1.02,u); cam.y=-20; hand_cam(cam,tm,.6,3); shake(cam,tm,b,12); shake(cam,tm,b2,12)
    backdrop(c,cam,sky(*SKT,seed=7)); x,y=cam.to(0,-300,700); rays(c,x,y,tm,24,0,1800,'#ffd27a',.20); plane(c,cam,60,0,G0+16,groundstrip('#8a3a2a'),1.)
    a=sum(15*math.exp(-(tm-t_)*1.5)*math.sin((tm-t_)*8.5) for t_ in(b,b2) if tm>=t_); gx,gy=cam.to(0,-480,0); glow(c,gx,gy,700,'#ffd27a',.35+.3*max(hit(tm,b,1,.2),hit(tm,b2,1,.2)))
    for t_ in(b,b2,b2+.45):   # rings of sound
        q=(tm-t_)/.75
        if 0<=q<1: c.drawCircle(gx,gy,(150+620*e_out(q))*cam.zoom,P('#ffe9a8',.8*(1-q),16*(1-q)+3)); c.drawCircle(gx,gy,(150+620*e_out(q))*cam.zoom+12,P(INK,.5*(1-q),3))
    cam.push(c,0); c.translate(0,-1500); c.rotate(a); c.translate(0,820); put(c,bigbell()); cl=-a*1.5; c.translate(0,250); c.rotate(cl); c.drawLine(0,0,0,150,P(INK,1,16)); c.drawLine(0,0,0,150,P('#a8661e',1,9)); c.drawCircle(0,160,34,P('#a8661e')); c.drawCircle(0,160,34,P(INK,1,6)); hole(c,0,160,9)
    c.restore(); r_=.5+.5*math.sin((tm-b)*8.5); 
    for i in range(7): folk(c,cam,-40,-360+i*120,G0-6+10*(i%2),250,i,tm,jump=1.1,face=1 if i<3 else -1)
    pr=max(0,1-abs(tm-b2-.02)/.10)*.10; px,py=W/2,1010
    with at(c,px,py,0,(1-pr)*e_back(clamp((lt-.02)/.25))): c.drawPath(rrect(-330,-64,330,92,34),P('#000000',.45,blur=14)); leather(c,rrect(-320,-74+pr*60,320,74,32),'#c81e24',6,dot=(15,24,3.8),tex=.8); text(c,'SUBSCRIBE',-34,28,'Baloo2-XB.ttf',84,'#ffffff',6); c.save(); c.translate(250,2); c.rotate(a*1.4); c.drawPath(sp([(-30,22,1),(-23,2),(-19,-18),(0,-34),(19,-18),(23,2),(30,22,1)]),P('#fff3cf')); c.drawPath(sp([(-30,22,1),(-23,2),(-19,-18),(0,-34),(19,-18),(23,2),(30,22,1)]),P(INK,1,4)); c.drawCircle(0,30,8,P('#fff3cf')); c.restore()
    return dict(bloom=.75,exp=1.02+hit(tm,b,.2,.12)+hit(tm,b2,.15,.12),con=.26,warm=.06,vig=(.5,.45,.92,.68,'#1a0610'))
@L_
def tower():
    def f(c):
        leather(c,rrect(-330,-1180,330,470,6),'#2b3568',6,dot=(16,30,3.4),deco=lambda c:[c.drawLine(-330,y,330,y,P(INK,.45,5)) for y in range(-1080,470,190)]); leather(c,rrect(-370,-1230,370,-1170,8),'#3a467e',5,dot=(12,24,3)); leather(c,rrect(150,-1390,270,-1226,6),'#3a467e',5,dot=(12,24,3)); c.drawLine(-200,-1230,-200,-1400,P(INK,1,10)); c.drawLine(-240,-1360,-160,-1360,P(INK,1,8)); c.drawLine(-230,-1320,-170,-1320,P(INK,1,8)); leather(c,rrect(-80,290,80,470,8),'#1c2247',5)
    return make(-380,-1410,380,480,.95,f)
@shot(t9[23]-.10,D+1)
def s55(c,cam,tm,lt,u):
    """one by one the lights go out; the last window is yours. Then the coin that began it all"""
    e=t9[28]; cam.zoom=kf(tm,[(t9[23]-.1,.92),(e,1.02,'io')]); cam.y=kf(tm,[(t9[23]-.1,-330),(e,-400,'io')]); cam.x=kf(tm,[(t9[23]-.1,-30),(e,20,'io')]); hand_cam(cam,tm,.4,3)
    backdrop(c,cam,sky(*SKN,holes=150,seed=5)); stars(c,cam,tm,120,7,.8); mx,my=cam.to(280,-960,1500); glow(c,mx,my,460,'#b9c8ff',.55); plane(c,cam,1500,280,-960,moon(230),1.25)
    for i,(z,x,s_) in enumerate(((900,-560,.8),(860,600,.72),(560,-640,.95),(520,680,.9))): plane(c,cam,z,x,G0-470*s_+160,tower(),s_,paint=haze('#1a2157',.35+z/3000,(.75,.78,1.)))
    plane(c,cam,40,0,G0-470,tower(),1.); W_=[(x,y) for y in range(7) for x in range(4)]; g=rng('lights',3); order=g.permutation(len(W_)); last=9; order=[o for o in order if o!=last]+[last]; T0,T1=t9[23]+.15,e+.12
    for n,o in enumerate(order):
        x,y=W_[o]; X=-240+x*160; Y=G0-470-1120+y*190; off=lerp(T0,T1,(n/(len(order)-1))**.85) if o!=last else T1; on=1. if tm<off else 0.; px,py=cam.to(X,Y,40); k=cam.k(40); 
        if n%7==6 and o!=last: on=0.
        r_=S.Rect.MakeLTRB(px-46*k,py-10*k,px+46*k,py+116*k); c.drawRect(r_,P('#0c1230' if not on else ('#ffc14a' if o%3 else '#8fd0ff'))); 
        if on: c.drawRect(r_,P('#ffffff',1,shader=lin((px,py),(px,py+116*k),['#fff3c0' if o%3 else '#dff2ff','#ffb03c' if o%3 else '#5aa8f0']))); glow(c,px,py+50*k,130*k,'#ffc14a' if o%3 else '#7fc4ff',.30)
        if on and (o%3==0 or o==last): c.save(); c.clipRect(r_,S.ClipOp.kIntersect,True); q=join(circ(px+6*k,py+62*k,17*k),oval(px+6*k,py+118*k,30*k,42*k)); c.drawPath(q,P('#141a3c')); c.drawPath(rrect(px-24*k,py+66*k,px-14*k,py+88*k,2),P('#ffffff')); c.restore()
        c.drawRect(r_,P(INK,1,5*k)); c.drawLine(px,py-10*k,px,py+116*k,P(INK,1,4*k))
    plane(c,cam,-60,0,G0+20,groundstrip('#1c2247'),1.); v=clamp((tm-(D-.62))/.62)
    if v>0: z=e_in(v); sz=lerp(.5,27.,z**1.6); x,y=lerp(mx,W*.30,ss(0,.7,v)),lerp(my,H*.62,e_in(v)); 
    if v>0:
        with at(c,x,y,20*v,sz*max(.25,abs(math.cos(5.2*(1-v)))),sz): put(c,coin() if sz<4 else blurred_coin(3))
    return dict(bloom=.85,exp=1.12,con=.24,warm=-.12+.3*ss(.5,1.,v),vig=(.5,.45,.92,.70,'#05071c'))
def overlay(c,tm,sh,p):
    for a,b,s,x,y,z,col,*sub in TAGS:
        if a<=tm<b: tag(c,s,x,y,z,col,GOLD,clamp((tm-a)/.22),sub=sub[0] if sub else None)
    CAPS.draw(c,W,tm)
if __name__=='__main__': import film_short as F; main(F)
