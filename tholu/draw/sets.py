"""SETS: the worlds. Every piece is punched leather; build once as a sprite, place on depth planes."""
from cast import *
L_=functools.lru_cache(None)
def blurred(s,sig):
    """out-of-focus copy of a sprite, stored small"""
    k=min(1.,3./max(sig,.1)); w,h=s.r.width()*s.k,s.r.height()*s.k; m=sig*3; W,H=int((w+2*m)*k)+1,int((h+2*m)*k)+1
    su=S.Surface.MakeRasterN32Premul(W,H); c=su.getCanvas(); c.clear(0); c.scale(k,k); c.drawImage(s.img,m,m,SAMP,S.Paint(ImageFilter=S.ImageFilters.Blur(sig*k,sig*k)))
    return Spr(su.makeImageSnapshot().withDefaultMipmaps(),S.Rect.MakeXYWH(s.r.left()-m/s.k,s.r.top()-m/s.k,W/k/s.k,H/k/s.k),s.k*k)
@L_
def sky(cols,rays=None,ry=.42,seed=1,w=1700,h=2500,holes=0,band_=0):
    """backdrop hide: dyed gradient, faint sun-ray cuts, pin holes"""
    def f(c):
        c.drawPaint(P(shader=lin((0,0),(0,h),list(cols))))
        if rays:
            x,y=w/2,h*ry
            for i in range(28):
                a=tau*i/28; b=tau*(i+.5)/28; c.drawPath(poly([(x,y),(x+math.cos(a)*3000,y+math.sin(a)*3000),(x+math.cos(b)*3000,y+math.sin(b)*3000)]),P(rays,.13))
            for r in range(5):
                R=300+r*190; n=18+r*7
                for i in range(n): a=tau*(i+.5*(r%2))/n; c.drawCircle(x+math.cos(a)*R,y+math.sin(a)*R,5+r,P(rays,.34))
        c.drawPaint(P('#ffffff',.85,blend='Multiply',shader=mshader(1.7)))
        g=rng('sky',seed)
        for _ in range(holes): x,y=g.uniform(0,w),g.uniform(0,h*.72); r=g.choice([1.6,2.2,3.2],p=[.55,.32,.13]); c.drawCircle(x,y,r*3.2,P('#ffe9b0',.16)); c.drawCircle(x,y,r,P('#fff3cf',.9))
    return make(-w/2,-h/2,w/2,h/2,.75,f)
@L_
def cloud(v,a,b,edge=INK):
    """swirl cloud from old miniatures"""
    g=rng('cl',v); n=5+v%3; W=520+60*(v%3)
    def f(c):
        q=rrect(-W/2,-10,W/2,70,38); cs=[]
        for i in range(n): u=(i+.5)/n; r=(62+46*math.sin(math.pi*u)+g.uniform(-8,14)); cs.append((-W/2+W*u,8-r*.35,r)); q=join(q,circ(*cs[-1]))
        leather(c,q,a,4,dot=(10,17,2.6),shade=.35)
        for x,y,r in cs:
            for k,cl in((.72,b),(.46,a),(.24,b)): c.drawCircle(x,y,r*k,P(cl)); c.drawCircle(x,y,r*k,P(edge,.8,2.6))
            c.drawPath(sp([(x+r*.8,y+10),(x+r*.55,y+r*.6),(x-r*.2,y+r*.62),(x-r*.62,y+10)],False),P(edge,.6,3))
        for i in range(int(W/30)): hole(c,-W/2+30+i*30,54,3,False)
    return make(-W/2-130,-190,W/2+130,110,1.4,f)
@L_
def disc(r,cols=('#fff2c4','#ffd25e','#f09a2c'),n=24,face=False):
    """sun or moon medallion"""
    def f(c):
        for i in range(n): a=tau*i/n; x,y=math.cos(a),math.sin(a); px,py=-y,x; c.drawPath(poly([(x*r*.98+px*r*.11,y*r*.98+py*r*.11),(x*r*1.28,y*r*1.28),(x*r*.98-px*r*.11,y*r*.98-py*r*.11)]),P(cols[2])); c.drawPath(poly([(x*r*.98+px*r*.11,y*r*.98+py*r*.11),(x*r*1.28,y*r*1.28),(x*r*.98-px*r*.11,y*r*.98-py*r*.11)]),P(INK,.7,3))
        leather(c,circ(0,0,r),cols[1],4,dot=(r*.09,r*.17,r*.022),shade=.15,light=cols[0]);
        for k,m in((.74,16),(.5,12)):
            c.drawCircle(0,0,r*k,P(cols[2],.8,r*.03)); [c.drawCircle(math.cos(tau*i/m)*r*k*.88,math.sin(tau*i/m)*r*k*.88,r*.035,P(cols[2],.9)) for i in range(m)]
        rosette(c,0,0,r*.36,(cols[2],cols[0],cols[1]),14)
    return make(-r*1.35,-r*1.35,r*1.35,r*1.35,1.3,f)
@L_
def moon(r,cr=0.):
    def f(c):
        q=circ(0,0,r) if not cr else cut(circ(0,0,r),circ(r*cr,-r*.12,r*.92)); leather(c,q,'#f3ead0',3.6,dot=(r*.09,r*.16,r*.022),shade=.16,light='#ffffff')
        if not cr: [c.drawCircle(x*r,y*r,s*r,P('#cfc3a0',.55)) for x,y,s in((-.3,-.25,.17),(.25,.1,.22),(-.1,.42,.12),(.42,-.38,.09))]
    return make(-r*1.1,-r*1.1,r*1.1,r*1.1,1.6,f)
@L_
def hills(v,a,b,w=2600,h=560,k=.8,style='scallop'):
    """overlapping scalloped rocks (the way old scrolls draw mountains)"""
    g=rng('hill',v)
    def f(c):
        for row in range(3):
            y0=70+row*120; n=9+row*2; col=mix(a,b,row/2)
            for i in range(-1,n+1):
                x=(i+.5+(row%2)*.5)*w/n-w/2; r=w/n*(.62+.18*g.random()); hh=r*(1.05+.5*g.random())*(1.25-row*.2)
                q=sp([(x-r,y0+420,1),(x-r*.95,y0+60),(x-r*.6,y0-hh*.55),(x+g.uniform(-.1,.1)*r,y0-hh),(x+r*.6,y0-hh*.55),(x+r*.95,y0+60),(x+r,y0+420,1)]); leather(c,q,col,4,dot=(12,22,2.6),shade=.45)
                for s in(.72,.5): c.drawPath(sp([(x-r*s,y0+40),(x-r*s*.7,y0-hh*.5*s),(x,y0-hh*s),(x+r*s*.7,y0-hh*.5*s),(x+r*s,y0+40)],False),P(INK,.4,3))
    return make(-w/2,-260,w/2,h,k,f)
@L_
def tree(v,leaf,leaf2,trunk='#5b3320'):
    g=rng('tree',v)
    def f(c):
        q=sp([(-34,0,1),(-22,-160),(-46,-330),(-20,-420),(0,-330),(26,-430),(44,-330),(24,-160),(40,0,1)]); leather(c,q,trunk,4,dot=(9,20,2.4))
        q=None; cs=[]
        for i in range(9): a=tau*i/9; cs.append((math.cos(a)*150+g.uniform(-14,14),-590+math.sin(a)*128,104+g.uniform(-8,14)))
        cs.append((0,-590,150))
        for x,y,r in cs: q=circ(x,y,r) if q is None else join(q,circ(x,y,r))
        def d(c):
            for i in range(240):
                x,y=g.uniform(-270,270),g.uniform(-850,-340); a=g.uniform(0,360)
                with at(c,x,y,a): o=sp([(0,-19,1),(9,0),(0,19,1),(-9,0)]); c.drawPath(o,P(leaf2 if i%3 else '#e9b63f')); c.drawPath(o,P(INK,.75,2))
        leather(c,q,leaf,4.5,deco=d,dot=(11,20,2.8))
        for i in range(8): rosette(c,g.uniform(-200,200),g.uniform(-740,-450),17,(GOLD,VERM,HOLE),8)
    return make(-300,-860,300,20,1.1,f)
@L_
def palm(v=0,leaf='#2f6f4a',trunk='#6a4024'):
    def f(c):
        q=sp([(-20,0,1),(-8,-240),(16,-520),(34,-516),(14,-240),(24,0,1)]); leather(c,q,trunk,4); [c.drawLine(-14+i*1.4,-30-i*26,20+i*.6,-36-i*26,P(INK,.6,3)) for i in range(18)]
        for a in(-168,-140,-108,-72,-40,-12):
            with at(c,24,-516,a): o=sp([(0,-10),(120,-42),(260,8,1),(120,14),(0,10)]); leather(c,o,leaf,3.6,dot=(8,16,2)); [c.drawLine(30+i*24,-20,18+i*24,12,P(INK,.6,2.4)) for i in range(9)]
        for x,y in((14,-500),(36,-496),(25,-482)): c.drawCircle(x,y,15,P('#8a4a22')); c.drawCircle(x,y,15,P(INK,1,3))
    return make(-270,-800,320,20,1.1,f)
def arch(c,x,y,w,h,col,glow=None,n=7):
    """cusped doorway"""
    q=S.Path(); q.moveTo(x-w/2,y); q.lineTo(x-w/2,y-h*.58); r=w/n*.62
    pts=[(x-w/2+w*i/n,y-h*.58-math.sin(math.pi*i/n)**.8*h*.42) for i in range(n+1)]
    for a,b in zip(pts,pts[1:]): q.quadTo((a[0]+b[0])/2,(a[1]+b[1])/2-r*.9,b[0],b[1])
    q.lineTo(x+w/2,y); q.close(); c.drawPath(q,P(col));
    if glow: c.drawPath(q,P(shader=lin((x,y-h),(x,y),['#fff6d2',glow,mix(glow,'#7a2c10',.35)])))
    c.drawPath(q,P(INK,1,3.4)); return q
def dome(c,x,y,r,col,g=GOLD):
    q=sp([(x-r,y,1),(x-r*1.08,y-r*.5),(x-r*.62,y-r*1.12),(x-r*.1,y-r*1.42),(x,y-r*1.75,1),(x+r*.1,y-r*1.42),(x+r*.62,y-r*1.12),(x+r*1.08,y-r*.5),(x+r,y,1)]); leather(c,q,col,4,dot=(r*.11,r*.2,max(2.,r*.026)),deco=lambda c:[c.drawPath(sp([(x+i*r*.3,y+4),(x+i*r*.36,y-r*.6),(x,y-r*1.6)],False),P(INK,.5,3)) for i in range(-3,4)])
    band(c,(x-r*1.02,y-3),(x+r*1.02,y-3),r*.2,g,RED,'tri'); c.drawLine(x,y-r*1.7,x,y-r*2.2,P(INK,1,7)); c.drawLine(x,y-r*1.7,x,y-r*2.2,P(g,1,3.6)); c.drawCircle(x,y-r*1.9,r*.11,P(g)); c.drawCircle(x,y-r*1.9,r*.11,P(INK,1,2.6)); c.drawPath(sp([(x-r*.1,y-r*2.12),(x,y-r*2.42,1),(x+r*.1,y-r*2.12)]),P(g))
@L_
def city(a='#8a4f78',b='#c06a4c',g=GOLD,win='#ffc14a',k=.95):
    """Mathura: towers, domes, lit windows"""
    r_=rng('city')
    def f(c):
        def tower(x,w,h,col,d=1):
            leather(c,rrect(x-w/2,-h,x+w/2,60,6),col,4,dot=(9,20,2.5));
            for j in range(int((h-90)/120)):
                y=-h+118+j*120; n=max(1,int(w/76))
                for i in range(n): arch(c,x-w/2+(i+.5)*w/n,y,min(44,w/n*.62),74,'#2a1220',win if r_.random()<.8 else None,5)
                band(c,(x-w/2,y+22),(x+w/2,y+22),13,g,RED,'dots')
            band(c,(x-w/2-10,-h+8),(x+w/2+10,-h+8),24,g,RED,'tri')
            if d: dome(c,x,-h-4,w*.42,mix(col,g,.35))
        for x,w,h,m in((-820,150,430,.1),(-640,190,610,.5),(640,190,590,.6),(830,150,410,.2),(-430,170,500,.9),(430,170,520,.0)): tower(x,w,h,mix(a,b,m))
        for x,w,h,m in((-215,190,740,.3),(215,190,740,.3)): tower(x,w,h,mix(a,b,m))
        tower(0,300,900,mix(a,b,.7))
        for x in range(-960,980,84): leather(c,sp([(x-36,-150,1),(x-36,-196),(x,-232,1),(x+36,-196),(x+36,-150,1)]),mix(a,'#e0a060',.35),3.6)
        leather(c,rrect(-1000,-170,1000,80,4),mix(a,'#e0a060',.25),4.5,deco=lambda c:[c.drawLine(-1000,y,1000,y,P(INK,.4,3)) for y in(-110,-50,10)]+[c.drawLine(x+(j%2)*50,-170+j*60,x+(j%2)*50,-110+j*60,P(INK,.4,3)) for j in range(4) for x in range(-1000,1000,100)]); band(c,(-1000,-160),(1000,-160),20,g,RED,'dots')
    return make(-1010,-1420,1010,90,k,f)
@L_
def gate(open_=0.):
    def f(c):
        for s in(-1,1): leather(c,rrect(s*250-90,-900,s*250+90,40,6),'#9c5560',4.5,dot=(10,20,2.8)); [arch(c,s*250,-700+j*230,84,150,'#2a1220','#ffb84a',5) for j in range(3)]; [band(c,(s*250-90,-650+j*230),(s*250+90,-650+j*230),22,GOLD,RED,'tri') for j in range(3)]; dome(c,s*250,-900,78,'#c0803c')
        q=cut(rrect(-190,-980,190,40,4),sp([(-150,60,1),(-150,-420),(-120,-560),(-60,-650),(0,-720,1),(60,-650),(120,-560),(150,-420),(150,60,1)])); leather(c,q,'#b4664c',4.5,dot=(11,20,2.8)); band(c,(-190,-960),(190,-960),34,GOLD,RED,'tri'); rosette(c,0,-830,62,(GOLD,RED,PEACOCK),14); [rosette(c,x,-830,30,(GOLD,GREEN),10) for x in(-118,118)]; dome(c,0,-980,120,'#d49a48')
    return make(-360,-1290,360,60,1.1,f)
@L_
def soldier(v=0):
    a,b=(('#3a1c22','#8c2a24'),('#2c1a2e','#6e2f4a'),('#331f1a','#a04a26'))[v%3]
    def f(c):
        c.drawLine(74,-330,60,240,P(INK,1,13)); c.drawLine(74,-330,60,240,P('#8a5a2c',1,7)); leather(c,sp([(76,-440,1),(96,-370),(75,-324),(54,-370)]),'#e6d6ae',3,tex=0)
        for x in(-28,28): leather(c,sp([(x-20,60),(x+20,60),(x+16,222),(x+34,238),(x-18,238),(x-16,222)]),a,3.6,tex=0)
        leather(c,sp([(-62,-128),(0,-148),(62,-128),(56,0),(74,92,1),(0,108),(-74,92,1),(-56,0)]),b,4,dot=(9,16,2.4),deco=lambda c:[c.drawLine(-80,y,80,y,P(INK,.5,3)) for y in range(-100,100,24)])
        leather(c,sp([(-34,-150),(34,-150),(44,-200),(62,-214),(38,-236),(26,-262),(-30,-262),(-42,-200)]),'#7a4030',3.6,tex=0); c.drawPath(oval(20,-214,11,7),P('#fff3cf')); c.drawCircle(23,-214,5,P(INK)); leather(c,sp([(-48,-226),(44,-226),(30,-290),(0,-330,1),(-32,-290)]),a,3.6,dot=(8,13,2.2),tex=0); band(c,(-48,-230),(46,-230),13,GOLD,RED,'dots')
        leather(c,circ(-34,-30,62),mix(b,'#e0a040',.5),4,dot=(9,15,2.8)); rosette(c,-34,-30,32,(GOLD,a,GOLD),10); q=sp([(58,-112),(80,-80),(74,-30),(58,-36)],False); c.drawPath(q,P(INK,1,28)); c.drawPath(q,P('#7a4030',1,20))
    return make(-120,-450,120,250,1.2,f)
@L_
def banner(col='#a01f1f',col2=GOLD):
    def f(c): c.drawLine(0,0,0,-620,P(INK,1,14)); c.drawLine(0,0,0,-620,P('#8a5a2c',1,8)); leather(c,sp([(4,-600,1),(120,-580),(230,-606),(330,-540,1),(230,-486),(120,-470),(4,-440,1)]),col,4,dot=(10,18,2.8)); rosette(c,110,-526,40,(col2,INK,col2),12)
    return make(-20,-640,350,10,1.1,f)
@L_
def rockframe(v,col,hole_=(0,-40,330,560),w=1700,h=2500,k=.62,teeth=True,edge=None):
    """cave wall with an irregular opening: stack several at different depths"""
    g=rng('rock',v); cx,cy,rx,ry=hole_
    def f(c):
        n=26; pts=[]
        for i in range(n): a=tau*i/n-math.pi/2; m=1+g.uniform(-.13,.13)+(.12 if i%2 else -.04); pts.append((cx+math.cos(a)*rx*m,cy+math.sin(a)*ry*m,1 if i%3==0 else 0))
        o=sp(pts); q=cut(rrect(-w/2,-h/2,w/2,h/2,1),o)
        if teeth:
            for i in range(7): x=cx-rx*.85+rx*1.7*i/6; L=g.uniform(70,230)*(1.2-abs(i-3)*.12); y=cy-ry*.98+abs(i-3)*ry*.10; q=join(q,sp([(x-34,y-60,1),(x-14,y+L*.5),(x,y+L,1),(x+16,y+L*.45),(x+36,y-60,1)]))
        def d(c):
            for i in range(120):
                x,y=g.uniform(-w/2,w/2),g.uniform(-h/2,h/2); r=g.uniform(40,130); c.drawPath(sp([(x-r,y+r*.3),(x-r*.4,y-r*.4),(x+r*.5,y-r*.3),(x+r,y+r*.35)],False),P(INK,.35,4))
        leather(c,q,col,6,deco=d,dot=(16,30,3.4),shade=.35)
        if edge: c.drawPath(o,P(edge,.55,16,blur=9)); c.drawPath(o,P(edge,.9,4))
    return make(-w/2,-h/2,w/2,h/2,k,f)
@L_
def slab(col='#3a3560',w=1150):
    def f(c):
        leather(c,sp([(-w/2,0,1),(-w/2+30,-46),(-w*.2,-58),(w*.18,-50),(w/2-26,-60),(w/2,0,1),(w/2-50,170,1),(-w/2+60,176,1)]),col,5,dot=(13,26,3),deco=lambda c:[c.drawPath(sp([(-w/2+i*130,-60),(-w/2+30+i*130,60),(-w/2+10+i*130,190)],False),P(INK,.4,4)) for i in range(9)]); band(c,(-w/2+26,-6),(w/2-26,-6),24,mix(col,'#c9a86a',.45),mix(col,'#ffe0a0',.6),'tri')
    return make(-w/2-10,-80,w/2+10,190,1.2,f)
@L_
def pillow(col='#a92c22'):
    def f(c): leather(c,sp([(-120,-10),(-104,-62),(0,-72),(104,-62),(120,-10),(104,34),(0,42),(-104,34)]),col,4.5,dot=(11,17,3)); [rosette(c,x,-14,22,(GOLD,INDIGO,GOLD),10) for x in(-62,0,62)]
    return make(-130,-90,130,60,1.4,f)
@L_
def blanket(col='#2f6f73',edge=GOLD,st='#e8b44a',L=560):
    def f(c):
        q=sp([(-L*.5,20,1),(-L*.5,-70),(-L*.3,-126),(0,-118),(L*.25,-104),(L*.42,-128),(L*.5,-60),(L*.54,30,1),(L*.2,58),(-L*.2,50)])
        def d(c):
            for i in range(-12,13): c.drawPath(sp([(i*30-20,-150),(i*30,-20),(i*30-14,80)],False),P(INK,.35,4))
            for j,y in enumerate(range(-110,70,38)):
                for i in range(-10,11): x=i*56+(j%2)*28; rosette(c,x,y,12,(st,col),7,holes=False)
        leather(c,q,col,5,deco=d,dot=(12,20,3)); e=inset(q,14); c.save(); c.clipRect(S.Rect.MakeLTRB(-L,8,L,80)); c.drawPath(e,P(edge,1,22)); [hole(c,x,y,3.2,False) for x,y,_ in along(e,19)]; c.drawPath(q,P(INK,1,5)); c.restore()
    return make(-L*.5-20,-150,L*.54+20,80,1.3,f)
@L_
def coin(r=44):
    def f(c):
        leather(c,circ(0,0,r),'#f4b52e',4,tex=0,shade=.2,light='#fff3b8'); c.drawCircle(0,0,r*.82,P('#b8751a',1,3)); [c.drawCircle(math.cos(tau*i/16)*r*.82,math.sin(tau*i/16)*r*.82,r*.05,P('#fff0b0')) for i in range(16)]; rosette(c,0,0,r*.5,('#e09a1e','#ffe27a','#c67f16'),8)
    return make(-r*1.1,-r*1.1,r*1.1,r*1.1,2.,f)
def coins(c,cam,t,n=70,seed=0,spd=1.,zs=(-520,700),area=(1500,2600),stop=None,gold=None,x0=0,y0=0,near=True):
    """gold rain with depth; each coin tumbles about its own axis"""
    g=rng('coins',seed,n); X=g.uniform(-.5,.5,n)*area[0]; Y=g.uniform(0,1,n); Z=np.sort(g.uniform(zs[0],zs[1],n))[::-1]; V=g.uniform(.8,1.25,n); R=g.uniform(0,tau,n); Q=g.uniform(4,9,n); s=coin()
    for i in range(n):
        if not near and Z[i]<-60: continue
        y=((Y[i]+t*spd*V[i]*.62)%1.)*area[1]-area[1]/2; ph=R[i]+t*Q[i]; k=cam.k(Z[i]); px,py=cam.to(x0+X[i],y0+y,Z[i])
        if not(-120<py<cam.H+120): continue
        q=math.cos(ph); b=abs(Z[i])/420 if Z[i]<0 else Z[i]/900
        with at(c,px,py,math.degrees(R[i])*.6,k*max(.10,abs(q)),k): put(c,s if b<.45 else blurred_coin(round(min(b,1.4)*5)),haze('#ffd98a',clamp(Z[i]/2200),(1.12-.25*(q<0),)*3))
@L_
def blurred_coin(n): return blurred(coin(),n*3.2)
@L_
def lamp():
    def f(c): leather(c,sp([(-70,-10,1),(-30,-4),(40,-4),(88,-20,1),(56,30),(14,46),(-26,44),(-58,26)]),'#c98a2c',4.5,dot=(9,15,2.6)); leather(c,sp([(-14,40),(22,40),(46,74,1),(-38,74,1)]),'#a8661e',4)
    return make(-90,-40,110,90,1.6,f)
def flame(c,x,y,h,w,t,seed=0,pal=('#b3201f','#ee6a1e','#ffc23c','#fff3b8'),lean=0.):
    """leather flame: nested tongues that waver"""
    for i,col in enumerate(pal):
        k=1-.23*i; H,W=h*k*(1+.10*fbm(t*5+i,seed)),w*k; s1,s2,s3=(fbm(t*4+j*3.1+i*.7,seed+j)*W*.34 for j in range(3)); q=sp([(x-W*.5,y-H*.06),(x-W*.46+s1*.3,y-H*.34),(x-W*.20+s2*.6+lean*.3,y-H*.62),(x+s3+lean,y-H,1),(x+W*.16+s2*.5+lean*.4,y-H*.60),(x+W*.46+s1*.3,y-H*.32),(x+W*.5,y-H*.06),(x,y+H*.05)]); c.drawPath(q,P(col)); c.drawPath(q,P('#4a0e08',.8 if i==0 else .35,max(1.5,w*.018)))
def glow(c,x,y,r,col,a=.6): c.drawCircle(x,y,r,P('#ffffff',1,blend='Plus',shader=rad((x,y),r,[rgb(col,a),rgb(col,a*.42),rgb(col,0)],[0,.35,1])))
def beam(c,x,y,ang,L,w0,w1,col,a):
    with at(c,x,y,ang): c.drawPath(poly([(-w0,0),(w0,0),(w1,L),(-w1,L)]),P('#ffffff',1,blend='Plus',shader=lin((0,0),(0,L),[rgb(col,a),rgb(col,a*.35),rgb(col,0)],[0,.5,1])))
def embers(c,W,H,t,n=60,seed=0,col='#ffb347',up=1.,x=(0,1),y=(0,1),a=1.,size=1.):
    g=rng('emb',seed,n)
    for i in range(n):
        a0,b0,v,r,ph=g.random(5); L=1.8+v*2.2; u=((t+ph*L)%L)/L; px=(x[0]+(x[1]-x[0])*a0)*W+math.sin(t*2+ph*9)*34*u+fbm(t*.8+i,5)*50*u; py=(y[1]-(y[1]-y[0])*(b0*.3+u*.95))*H if up>0 else (y[0]+(y[1]-y[0])*(b0*.3+u*.95))*H
        k=math.sin(math.pi*u)**.7*a; s=(1.6+3.6*r)*size; c.drawCircle(px,py,s*3.2,P(col,.16*k,blend='Plus')); c.drawCircle(px,py,s,P(mix(col,'#ffffff',.5),.95*k,blend='Plus'))
def motes(c,W,H,t,n=40,seed=0,col='#ffe9b8',a=.5):
    g=rng('mote',seed,n)
    for i in range(n): x,y,r,ph,v=g.random(5); px=(x*W+math.sin(t*.35*(1+v)+ph*9)*60+t*12*(v-.5))%W; py=(y*H-t*16*(.4+v))%H; s=2+7*r*r; c.drawCircle(px,py,s,P(col,a*(.25+.75*(.5+.5*math.sin(t*1.3+ph*20)))*(1 if s<4 else .35),blur=0 if s<4 else 3,blend='Plus'))
def tag(c,s,x,y,size=54,a=RED,b=GOLD,u=1.,font='YatraOne-Regular.ttf',sub=None):
    """name plate: stitched leather strap that unrolls (u 0..1)"""
    if u<=0: return
    w=width(s,font,size)+size*1.5; h=size*1.62; e=e_back(clamp(u)) if u<1 else 1.
    with at(c,x,y,(1-clamp(u))*-6,max(.02,e),lerp(.6,1,clamp(u))):
        q=sp([(-w/2,-h/2,1),(0,-h/2-4),(w/2,-h/2,1),(w/2+size*.42,-h*.18),(w/2+size*.2,0,1),(w/2+size*.42,h*.18),(w/2,h/2,1),(0,h/2+4),(-w/2,h/2,1),(-w/2-size*.42,h*.18),(-w/2-size*.2,0,1),(-w/2-size*.42,-h*.18)])
        c.drawPath(q,P('#000000',.45,blur=12)); leather(c,q,a,4.5,dot=(size*.17,size*.3,size*.05),tex=.8); text(c,s,0,size*.33,font,size,HOLE,3)
        if sub: text(c,sub,0,h*.5+size*.62,'Baloo2-XB.ttf',size*.5,'#ffffff',5)
