"""WORLDS: moving sets built from the leather pieces. Each draws itself for a camera and a moment."""
from film import *
G0=440.   # ground line of a full shot (screen y 1400)
def mul3(a,b,u): return tuple(lerp(x,y,u) for x,y in zip(a,b))
def sky2(c,cam,a,b,u,**k):
    """cross-dissolve between two skies"""
    if u<1: backdrop(c,cam,a,**k)
    if u>0:
        if u<1: c.saveLayerAlpha(None,int(255*clamp(u)))
        backdrop(c,cam,b,**k)
        if u<1: c.restore()
def hb(s,sig):
    """copy of a sprite smeared sideways (speed)"""
    m=sig*3; w,h=s.r.width()*s.k,s.r.height()*s.k; su=S.Surface.MakeRasterN32Premul(int(w+2*m),int(h)); c=su.getCanvas(); c.clear(0); c.drawImage(s.img,m,0,SAMP,S.Paint(ImageFilter=S.ImageFilters.Blur(sig,.1)))
    return Spr(su.makeImageSnapshot().withDefaultMipmaps(),S.Rect.MakeXYWH(s.r.left()-m/s.k,s.r.top(),int(w+2*m)/s.k,int(h)/s.k),s.k)
@functools.lru_cache(None)
def soft(name,sig,*a): return blurred(globals()[name](*a),sig)
@functools.lru_cache(None)
def fast(name,sig,*a): return hb(globals()[name](*a),sig)
@functools.lru_cache(None)
def mini(actor,h=300,bg=1.6,**kw): pass
MINI={}
def mini(name,key,k=.5,**kw):
    """a puppet frozen in one pose as a light sprite (crowds, tiny people)"""
    if (name,key) not in MINI: A=globals()[name]; MINI[(name,key)]=make(-560,-900,560,560,k,lambda c:A.draw(c,0,0,**kw))
    return MINI[(name,key)]
DUST='#d9a868'
def puff(c,x,y,u,r=120,col=DUST,n=9,seed=0,a=.8,spread=1.):
    """a burst of dust: leather scallops that swell and thin out"""
    if not 0<=u<1: return
    g=rng('puff',seed)
    for i in range(n):
        an=math.pi*(1+(i+.5)/n)+g.uniform(-.2,.2); d=e_out(u)*r*(1.2+g.random()*1.4)*spread; s=r*(.28+.45*g.random())*(.4+.9*e_out(u)); px,py=x+math.cos(an)*d,y+math.sin(an)*d*.55; k=a*(1-u)**1.2
        c.drawCircle(px,py,s,P(col,k*.75)); c.drawCircle(px,py,s,P(INK,k*.5,3)); c.drawCircle(px,py,s*.6,P(mix(col,'#ffffff',.3),k*.5))
def rays(c,x,y,t,n=24,r0=0,r1=1700,col='#ffe08a',a=.20,sp=.12):
    for i in range(n):
        b=tau*i/n+t*sp; w=tau/n*.5; c.drawPath(poly([(x+math.cos(b)*r0,y+math.sin(b)*r0),(x+math.cos(b)*r1,y+math.sin(b)*r1),(x+math.cos(b+w)*r1,y+math.sin(b+w)*r1),(x+math.cos(b+w)*r0,y+math.sin(b+w)*r0)]),P(col,a))
def impact(c,x,y,u,r=520,col='#fff3c4',n=17,seed=0):
    """starburst cut out of the scene"""
    if not 0<=u<1: return
    g=rng('imp',seed); pts=[]
    for i in range(n*2): a=tau*i/(n*2)+g.uniform(-.05,.05); R=r*(e_out(min(1,u*3))*(1. if i%2 else .34)*g.uniform(.75,1.25)); pts.append((x+math.cos(a)*R,y+math.sin(a)*R))
    q=poly(pts); k=1-ss(.45,1,u); c.drawPath(q,P('#e2571e',k)); c.drawPath(q,P(INK,k,7))
    m=S.Matrix.Translate(x,y); m.preScale(.66,.66); m.preTranslate(-x,-y); q2=S.Path(); q.transform(m,q2); c.drawPath(q2,P('#ffc23c',k)); m=S.Matrix.Translate(x,y); m.preScale(.36,.36); m.preTranslate(-x,-y); q3=S.Path(); q.transform(m,q3); c.drawPath(q3,P(col,k))
def slash(c,x,y,r,a0,a1,w,col='#fff1c0',al=1.):
    """sword arc"""
    pts=[(x+math.cos(math.radians(lerp(a0,a1,i/12)))*r,y+math.sin(math.radians(lerp(a0,a1,i/12)))*r) for i in range(13)]; inn=[(x+math.cos(math.radians(lerp(a0,a1,i/12)))*(r-w*math.sin(math.pi*i/12)),y+math.sin(math.radians(lerp(a0,a1,i/12)))*(r-w*math.sin(math.pi*i/12))) for i in range(13)]
    q=sp([(p[0],p[1],1 if i in(0,12) else 0) for i,p in enumerate(pts)]+[(p[0],p[1]) for p in inn[1:-1][::-1]]); c.drawPath(q,P(col,al*.35,blur=16)); c.drawPath(q,P(col,al)); c.drawPath(q,P('#b0601c',al*.7,3))
# ================================================================== the golden heaven (and its night)
SKG=(('#f3bf5c','#ec9a3a','#d4702a','#8f3a1c'),'#ffe9a8'); SKN=(('#0b0f2e','#1a2157','#33306f','#5a3f7a'),)
@L_
def heaven_city(): return city('#f0b860','#f7d58a','#fff0b0','#c9702a',.7)
def devlok(c,cam,t,n=0.,cl=1.,suny=-420,moonr=230,far=True):
    M=mul3((1,1,1),(.34,.40,.78),n); sky2(c,cam,sky(*SKG),sky(*SKN,holes=150,seed=5),n)
    x,y=cam.to(0,suny,1500); 
    if n<1: rays(c,x,y,t,26,0,1900,'#ffe9a0',.20*(1-n)); cam.push(c,1500); c.translate(0,suny); c.rotate(t*5); c.save(); put(c,disc(430),haze('#fff0c0',.12) if n==0 else S.Paint(Alphaf=1-n)); c.restore(); c.restore()
    if far:
        cam.push(c,1250); c.translate(0,560); c.scale(1.25,1.25); put(c,heaven_city(),haze(mix('#f0a848','#2a2a66',n),.40,M)); c.restore()
    for i,(z,x,y,v,s) in enumerate(((900,-620,60,1,1.3),(820,640,-60,2,1.25),(560,-520,330,0,1.2),(480,560,380,1,1.2),(300,-60,520,2,1.35))):
        plane(c,cam,z,x+math.sin(t*.25+i)*26,y+math.sin(t*.5+i*2)*10,cloud(v,'#fff3d6','#f6b98a'),s*cl,paint=haze(mix('#ffe2a0','#2a2a66',n),clamp(z/2400),M))
def heaven_floor(c,cam,t,n=0.,y=G0+20,front=True):
    M=mul3((1,1,1),(.36,.42,.80),n)
    for i,(z,x,v,s) in enumerate(((120,-420,0,1.35),(110,430,2,1.35),(60,0,1,1.5))): plane(c,cam,z,x,y+math.sin(t*.6+i)*6,cloud(v,'#fff3d6','#f6b98a'),s,paint=haze('#ffe2a0' if n<.5 else '#2a2a66',.05,M))
    if front:
        for i,(z,x,v) in enumerate(((-420,-470,1),(-460,470,2))): plane(c,cam,z,x+math.sin(t*.4+i)*20,y+190,soft('cloud',10,v,'#fff3d6','#f6b98a'),1.35,paint=haze('#ffe2a0',0,M))
def goldrain(c,cam,t,n=0.,seed=0,num=90,front=True,back=True,spd=1.,face=None,area=(1700,2700),zs=(-620,900),a=1.):
    """coins; n turns every coin into a star"""
    g=rng('gr',seed,num); X=g.uniform(-.5,.5,num)*area[0]; Y=g.uniform(0,1,num); Z=np.sort(g.uniform(zs[0],zs[1],num))[::-1]; V=g.uniform(.8,1.25,num); R=g.uniform(0,tau,num); Q=g.uniform(4,9,num); s=coin()
    for i in range(num):
        z=Z[i]
        if (z<0 and not front) or (z>=0 and not back): continue
        sx=1+max(0,-z)/900; y=((Y[i]+t*spd*V[i]*.62)%1.)*area[1]-area[1]/2; k=cam.k(z); px,py=cam.to(X[i]*sx,y,z); r=44*k
        if not(-r*1.4<py<cam.H+r*1.4 and -r*1.4<px<cam.W+r*1.4): continue
        if face and ((px-face[0])/face[2])**2+((py-face[1])/face[3])**2<1: continue
        q=math.cos(R[i]+t*Q[i]*spd)
        if n<1:
            b=-z/430 if z<0 else z/1000; pa=haze('#ffdf98',clamp(z/2600),(1.10-.22*(q<0),)*3); pa.setAlphaf(clamp((1-n)*a))
            with at(c,px,py,math.degrees(R[i])*.6,k*max(.12,abs(q)),k): put(c,s if b<.4 else blurred_coin(round(min(b,1.5)*5)),pa)
        if n>0: w=.55+.45*math.sin(t*3+R[i]*5); c.drawCircle(px,py,r*.55,P('#ffe9b0',.28*n*w,blend='Plus')); c.drawCircle(px,py,max(1.6,r*.10),P('#fffdf0',n))
# ================================================================== Mathura and the war plain
SKB=(('#5a0f1c','#9c1f22','#c8401f','#8a1c1c'),)
SKR=(('#4a1020','#94221f','#d2502a','#f5a44c'),'#ffb060'); SKM=(('#0a0c26','#231a4e','#6a2f5c','#c8643a'),)
def army(c,cam,t,rows,y0=560,dy=0,hz='#7a2420',w=170,march=0.,sc=.8,side=0,k0=0.):
    """rows of soldiers: rows=[(depth,count)] far to near"""
    for r,(z,n) in enumerate(rows):
        cam.push(c,z)
        for i in range(-n,n+1):
            x=i*w+(r%2)*w*.5; b=abs(math.sin(t*3.2*march+i*1.7+r))*14*march
            if abs(cam.to(x,y0,z)[0]-cam.W/2)>cam.W*.5+130*cam.k(z): continue
            with at(c,x,y0+dy-b,math.sin(t*1.6+i+r)*1.2,sc*(1 if side==0 and i<=0 or side>0 else -1),sc): put(c,soldier((i*7+r*3)%3),haze(hz,clamp(k0+z/1900)))
        c.restore()
def torches(c,cam,t,pts):
    for i,(x,y,z,h) in enumerate(pts): px,py=cam.to(x,y,z); k=cam.k(z); glow(c,px,py-h*k*.5,h*k*2.6,'#ff8a2c',.42+.1*fbm(t*9,i)); flame(c,px,py,h*k,h*k*.52,t,i)
# ================================================================== the long run
RSKY=((('#ffe9b0','#f9bd66','#ef8f4c'),'#fff3c8'),(('#4a1f4e','#c2463e','#f6a24a'),'#ffd08a'),(('#080c26','#17205a','#3a3478'),))
@L_
def ridge(v,a,b): return hills(v,a,b,2600,560,.7)
def runworld(c,cam,t,tod=0.,near=True,mid=True):
    """endless land with parallax; cam.x is the distance run, tod 0 day 1 dusk 2 night"""
    s=[sky(*RSKY[0]),sky(*RSKY[1]),sky(*RSKY[2],holes=170,seed=9)]; i=min(1,int(tod)); u=tod-i; q=Cam(cam.W,cam.H,0,cam.y,cam.z,cam.zoom,cam.roll); sky2(c,q,s[i],s[i+1],u)
    M=mul3((1,1,1),(1.0,.62,.52),clamp(tod)) if tod<1 else mul3((1.0,.62,.52),(.30,.36,.74),tod-1); H=mix(mix('#ffd99a','#c8503c',clamp(tod)),'#20245e',clamp(tod-1))
    sx,sy=cam.W*.62,cam.H*(.24+.20*clamp(tod/1.2)-cam.y*.0001)
    if tod<1.35:
        with at(c,sx,sy,t*6,cam.zoom**.3): put(c,disc(170,('#fff6d0','#ffd86a','#f3a02e') if tod<.6 else ('#ffe0a0','#ff9a3c','#d9481e')),S.Paint(Alphaf=clamp((1.35-tod)*4)))
    if tod>1.2:
        u=ss(1.2,1.8,tod); mx,my=cam.W*.30,cam.H*(.34-.16*u); glow(c,mx,my,330,'#b9c8ff',.45*u)
        with at(c,mx,my,-14,cam.zoom**.3): put(c,moon(120),S.Paint(Alphaf=u))
    def rep(z,step,fn,y,sc,sp0=0,hzk=2600,seed=0):
        k=cam.k(z); half=cam.W/2/k+step; i0=int((cam.x-half)//step); i1=int((cam.x+half)//step)
        cam.push(c,z)
        for j in range(i0,i1+1):
            g=rng('rep',seed,j); s=fn(j,g); 
            if s is None: continue
            with at(c,(j+.5)*step+g.uniform(-.25,.25)*step*(seed!=0),y,0,sc*(1 if j%2 else -1),sc): put(c,s,haze(H,clamp(z/hzk),M))
        c.restore()
    rep(1900,2300,lambda j,g:ridge(1+j%2,'#b9684a','#7c4038'),330,1.15); rep(1000,2300,lambda j,g:ridge(3+j%2,'#7f7a3a','#4a5230'),400,.9)
    cam.push(c,420); c.drawRect(S.Rect.MakeLTRB(cam.x-3000,G0+30,cam.x+3000,G0+2600),haze_paint(mix(mix('#c98a44','#a04a2e',clamp(tod)),'#1c1f4c',clamp(tod-1)))); c.restore()
    if mid: rep(520,760,lambda j,g:(tree(j%3,'#4d8a3c','#7fb04a') if j%3 else palm(0)),G0+34,.92,seed=1); rep(230,620,lambda j,g:(bush(j%3) if g.random()<.8 else None),G0+26,1.,seed=2)
    gy=cam.to(0,G0,0)[1]; c.save(); cam.push(c,0); c.drawRect(S.Rect.MakeLTRB(cam.x-2400,G0-6,cam.x+2400,G0+2000),P(mix(mix('#d79a4e','#b35432',clamp(tod)),'#262a62',clamp(tod-1)))); st=74; i0=int((cam.x-1300)//st)
    for j in range(i0,i0+int(2700/st)): x=j*st; hole(c,x,G0+16,4.2,True,mix(HOLE,'#8fa0ff',clamp(tod-1)*.6)); g=rng('gr',j); c.drawPath(sp([(x,G0+50+g.random()*180),(x+30,G0+42+g.random()*180),(x+70,G0+56+g.random()*180)],False),P(INK,.35,4))
    c.drawLine(cam.x-2400,G0-6,cam.x+2400,G0-6,P(INK,1,6)); c.restore(); c.restore()
def runfront(c,cam,t,tod=0.,a=1.):
    """things that whip past the lens"""
    M=mul3((.55,.45,.40),(.14,.16,.34),clamp(tod/2)); z=-640; k=cam.k(z); step=1500; half=cam.W/2/k+900; cam.push(c,z)
    for j in range(int((cam.x-half)//step),int((cam.x+half)//step)+1):
        g=rng('rf',j); q=fast('palm',26) if j%2 else fast('bush',22,j%3)
        with at(c,(j+.5)*step+g.uniform(-300,300),G0+(230 if j%2 else 200),0,1.15): p=haze('#000000',.25,M); p.setAlphaf(a); put(c,q,p)
    c.restore()
def haze_paint(col): return P(col)
@L_
def bush(v):
    g=rng('bush',v)
    def f(c):
        q=None
        for i in range(6): x=-150+i*60; r=62+g.uniform(-10,22)+(20 if 1<i<4 else 0); p_=circ(x,-r*.62,r); q=p_ if q is None else join(q,p_)
        q=cut(q,rrect(-400,4,400,200,1)); leather(c,q,('#4f7f38','#8a8a34','#6c7a34')[v],4,dot=(10,18,2.6),deco=lambda c:[c.drawPath(sp([(-200+i*40,10),(-180+i*40,-60),(-190+i*42,-130)],False),P('#e9b63f' if i%2 else INK,.6,4)) for i in range(11)]); [rosette(c,g.uniform(-140,140),g.uniform(-110,-30),14,(VERM,GOLD,HOLE),7) for _ in range(5)]
    return make(-270,-190,270,20,1.1,f)
# ================================================================== the cave
SKC=(('#060818','#10173e','#232a66'),)
def cover_(cam,z,w,base=1.12): return max(base,(1240/cam.k(z)+abs(cam.x)*1.1)/w)
def cave(c,cam,t,lit=0.,front=True,moonb=1.,back='#4a4788',warm='#ff8a3a',sl=True):
    backdrop(c,cam,sky(*SKC,holes=90,seed=3)); mx,my=cam.to(120,-560,1500); glow(c,mx,my,420,'#b9c8ff',.5*moonb)
    if moonb>0: cam.push(c,1500); c.translate(120,-560); put(c,moon(210)); c.restore()
    for v,z,col,h in ((1,620,back,(20,-160,430,620)),(2,300,'#35326c',(0,-60,500,730))): plane(c,cam,z,cam.x*.5,0,rockframe(v,col,h,edge='#8fb4ff' if v==1 else None),cover_(cam,z,1700),paint=haze(warm,.22*lit*(1 if v==2 else .6)))
    if sl: plane(c,cam,40,0,G0-6,cavefloor(),1.); 
def cavefront(c,cam,t,lit=0.): plane(c,cam,-330,0,0,soft('rockframe',7,3,'#141230',(0,-40,520,860)),cover_(cam,-330,1700,1.05),paint=haze('#ff7a2a',.10*lit))
@L_
def cavefloor():
    def f(c): leather(c,sp([(-1100,0,1),(-760,-18),(-300,-6),(100,-20),(560,-8),(1100,-16,1),(1100,900,1),(-1100,900,1)]),'#2b2858',5,dot=(16,30,3.2),deco=lambda c:[c.drawPath(sp([(x,y),(x+80,y-22),(x+180,y+6)],False),P(INK,.5,5)) for y in range(60,900,70) for x in range(-1050+(y//70%2)*110,1050,230)])
    return make(-1110,-40,1110,900,.8,f)
def bedrock(c,cam,t,x=250,y=250,who=None,cover=1.,br=1.,pose_=None,sc=.92,head=1,Z=0,blank='#d9822a',mul=None):
    """the stone bed with the sleeping king (head to the right). cover 1 = blanket over his head"""
    cam.push(c,Z); c.translate(x,y); put(c,slab('#4a4580',1080))
    with at(c,300,-84,-4): put(c,pillow('#8d2f3a'))
    b=math.sin(t*1.5)*br; A=who or KINGOLD; ps=dict(eye=0,ua1=4,fa1=8,ua2=2,fa2=6,th1=2,sh1=0,th2=-2,sh2=0,head=-6,hand1='open',sway=0,legs=True,flip=-1); ps.update(pose_ or {}); bags=ps.pop('bags',.8)
    with at(c,-40,-150-b*2,90,sc,sc): c.save(); A2=A.sash; A.sash=None; A.draw(c,0,0,0,1.,bags=bags,**ps); A.sash=A2; c.restore()
    if cover>0: 
        with at(c,-20,-150,0,1.,1+.05*b): put(c,bigblanket(blank)); 
    c.restore()
@L_
def bigblanket(col):
    def f(c):
        q=sp([(-470,70,1),(-486,10),(-440,-60),(-300,-92),(-120,-96),(60,-142),(200,-128),(300,-150),(400,-196),(486,-160),(540,-60),(556,60,1),(300,92),(60,72),(-200,90)])
        def d(c):
            for i in range(-16,19): c.drawPath(sp([(i*32-30,-220),(i*32,-60),(i*32-18,110)],False),P(INK,.30,4))
            for j,y in enumerate(range(-190,80,44)):
                for i in range(-10,11): rosette(c,i*58+(j%2)*29,y,13,('#ffe08a',col),7,holes=False)
        leather(c,q,col,5.5,deco=d,dot=(13,22,3.2)); e=inset(q,16); c.save(); c.clipRect(S.Rect.MakeLTRB(-620,18,620,140)); c.drawPath(e,P('#8c1f22',1,26)); [hole(c,x,y,3.6,False) for x,y,_ in along(e,21)]; c.drawPath(q,P(INK,1,5.5)); c.restore()
    return make(-510,-230,580,130,1.4,f)
def moonbeam(c,cam,t,a=.5,x=120,y=-560,ang=-8): px,py=cam.to(x-60,y-300,500); beam(c,px,py,ang,1900,60,420,'#a9bcff',a*(.9+.1*fbm(t*.7,3)))

@L_
def groundstrip(col):
    def f(c): leather(c,sp([(-1500,0,1),(-900,-10),(-300,2),(300,-10),(900,4),(1500,-6,1),(1500,900,1),(-1500,900,1)]),col,5,dot=(16,30,3.2),deco=lambda c:[c.drawPath(sp([(x,y),(x+60,y-14),(x+150,y+4)],False),P(INK,.42,5)) for y in range(60,900,64) for x in range(-1450+(y//64%2)*110,1450,240)])
    return make(-1510,-30,1510,900,.62,f)
@L_
def helmspr(v): return make(-190,-460,200,-150,1.4,lambda c:helm(c,*(('#3b2140','#b0352a','#c98f2c'),('#2b2b1c','#8c2a24','#b9862c'),('#23303e','#b0502a','#b9862c'))[v]))
