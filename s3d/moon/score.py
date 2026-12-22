"""score.py: original score + sound design + voice mix, locked to the picture (120 BPM, bars at 1.5+2k s). Writes mix.wav"""
import sys,os; sys.path[:0]=[os.getcwd(),os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','engine')]
from syn import *
import soundfile as sf, sys
KS=('drum','bass','mus','lead','sfx','amb'); D={k:np.zeros((X,2),np.float64) for k in KS}; H={k:np.zeros((X,2)) for k in KS}; R_={k:np.zeros((X,2)) for k in KS}; DL=np.zeros((X,2)); KT=[]
def put(b,y,t,g=1.,pan=0.,hall=0.,room=0.,dly=0.):
    y=np.asarray(y,float)
    if y.ndim==1: a=(pan+1)*.785398; y=np.stack([y*np.cos(a),y*np.sin(a)],1)*1.25
    elif pan: y=y*np.array([1-max(0,pan),1+min(0,pan)])
    i=int(round(t*SR)); 
    if i<0: y=y[-i:]; i=0
    y=y[:X-i]*g; D[b][i:i+len(y)]+=y
    if hall: H[b][i:i+len(y)]+=y*hall
    if room: R_[b][i:i+len(y)]+=y*room
    if dly: DL[i:i+len(y)]+=y*dly
bar=lambda k:1.5+2.*k
def kk(t,v=1.): put('drum',kick(v),t,.92); KT.append((t,v))
def end(b,y,t,**k): put(b,y,t-len(y)/SR,**k)     # sound that finishes exactly at t
HK=(0,.25,.5,1.,1.25,1.5)      # the hook rhythm: da da DAA, da da DAA
LEN=(.24,.24,.48,.24,.24,.48)
def lead(t0,ms,v=1.,n0=0,n1=6,kind='cow',hall=.10,dly=.16):
    for i in range(n0,n1):
        m=ms[i]
        if m is None: continue
        ac=1.15 if i in(2,5) else .9
        if 'cow' in kind: put('lead',cow(m,LEN[i]+.10),t0+HK[i],.40*v*ac,-.08,hall*.6,.10,dly*.6)
        if 'san' in kind: put('lead',santoor(m,1.1),t0+HK[i],.44*v*ac,.22,hall,.05,dly)
        if 'sit' in kind: put('lead',sitar(m-12,.9,-1 if i in(2,5) else 0),t0+HK[i],.46*v*ac,-.25,hall,.05,dly)
        if 'bel' in kind: put('lead',bell(m+12,1.4,1.,1),t0+HK[i],.34*v*ac,.15,hall*1.6,.05,dly*1.3)
        if 'kal' in kind: put('lead',bell(m,1.2,1.,0),t0+HK[i],.50*v*ac,.10,hall,.10,dly)
def beat(t0,root,a=0,b=16,en=1.,dh=1.,hats=1.,br=(0,0,12,0,0,7)):
    for s in range(a,b):
        t=t0+s*.125
        if s in(0,4,8,12): kk(t,1.)
        if en>1 and s==14: kk(t,.7)
        if s in(4,12): put('drum',clap(),t,.60*en**.3,0,.05,.16)
        if s%2==0: put('drum',hat(.75 if s%4==2 else .5),t,.55*hats,.3)
        elif en>1: put('drum',hat(.30),t,.55*hats,-.3)
        if s%4==2: put('drum',hat(.6,op=True),t,.42*hats,.12)
        if dh:
            if s in(0,6,8,14): put('drum',dhol(.8 if s in(0,8) else .62),t,.42*dh,-.22,.04,.12)
            if s in(2,3,5,7,10,11,13,15): put('drum',dhol(.55 if s%2 else .75,False),t,.34*dh,.30,.04,.12)
    P=(0,3,6,8,11,14,16)
    for i,(p,q) in enumerate(zip(P,P[1:])):
        if a<=p<b: put('bass',b808(root+br[i]*(1 if br[i]!=12 else 0),(min(q,b)-p)*.125,1.,3.2,(.10,root+12) if br[i]==12 else None),t0+p*.125,.62)
def roll(t0,t1,v0=.2,v1=.8,div=.0625,f=snare,g=.5):
    t=t0
    while t<t1-1e-6: u=(t-t0)/(t1-t0); put('drum',f(v0+(v1-v0)*u**1.4),t,g,.15*np.sin(t*40),.05,.12); t+=div
def ost(t0,t1,ms,v=.2,st=.125,fc=4200):
    i=0; t=t0
    while t<t1-1e-6: put('mus',strings(ms[i%len(ms)],.135,1.,fc),t,v*(1.25 if i%4==0 else .85),0,.16,.05); i+=1; t+=st
# ---------------------------------------------------------------- 0.0  out of the Moon, into the window
put('sfx',boom(1.,2.6),0,.80,0,.12); put('drum',taiko(.9),0,.6,0,.3); put('mus',choir([50,57,62,65],1.5,.05,.9),0,.34,0,.6); put('mus',brass(38,.9,1.,1500,.02,.6),0,.22,0,.3)
for t,m,g in ((0,74,.9),(.25,77,.9),(.5,81,1.15)): put('lead',santoor(m,1.8),t,.62*g,.12,.35,0,.25); put('lead',bell(m,2.0),t,.30*g,-.2,.5,0,.25); put('lead',cow(m,.5),t,.20*g,0,.3)
put('sfx',whoosh(1.15,1800,260,.35,1.,.5,-.4),-.05,.75,0,.1); put('sfx',glitter(.9,1.,88,104,22),.02,.7,0,.4); put('sfx',thud(.6,64),1.02,.35,0,.1)
u_=np.linspace(0,1,400); w_=.13+.89*u_; q_=np.round(42*(1-sm(u_)))      # the day counter rewinds: one click a day
for i in np.nonzero(np.diff(q_))[0]: put('sfx',tick(.8,1500+1500*(q_[i]/42)),w_[i],.24,.35*np.sin(i*.4),.05,.1)
put('sfx',bell(81,.9,1.,1),1.02,.16,0,.3)
# ---------------------------------------------------------------- 1.0  sleepy room, lo-fi
LO=np.zeros((int(5.2*SR),2)); lo_=D['mus']; D['mus']=np.zeros((X,2)); sh=H['mus']; H['mus']=np.zeros((X,2))
for t,ch in ((1.5,(50,57,60,64,65)),(3.5,(46,53,57,62,65))):
    for i,m in enumerate(ch): put('mus',ep(m,1.9),t+.022*i,.30,(i-2)*.22,.10)
    for i,m in enumerate(ch[2:]): put('mus',ep(m,.9),t+1.25,.17,(i-1)*.25,.10)
for t,m in ((2.25,69),(2.5,72),(3.0,69),(4.25,65),(4.5,67)): put('mus',ep(m+12,.8),t,.16,.25,.2)
for t in (1.5,2.25,3.5,4.25): put('mus',lp(kick(.8,.3,120,48,1.4),900),t,.55)
for t in (2.5,4.5): put('mus',lp(clap(.7),2600),t,.40)
for i in range(14): put('mus',lp(hat(.5),5200),1.5+i*.25+(.035 if i%2 else 0),.45,.2)
y=lp(D['mus'][:int(5.2*SR)],3000); t=np.arange(len(y))/SR; pos=t+.0016*np.sin(tau*.9*t)+.0004*np.sin(tau*6.1*t); st=4.70; k=t>st; q=np.clip((t-st)/.24,0,1); pos=np.where(k,st+.24*(q-q*q/2),pos); w=np.stack([np.interp(pos*SR,np.arange(len(y)),y[:,c]) for c in(0,1)],1)*np.where(t<st+.24,1,0)[:,None]; w+=(lp(noise(len(t)),2500)*.004*sm((t-1.)/.6)*(t<st+.2))[:,None]
D['mus']=lo_; H['mus']=sh; put('mus',w,0,1.05,0,.06)
put('amb',crickets(4.0),1.0,.55); put('amb',lp(noise(int(4*SR)),260)*adsr(4.,.5,r=.2),1.0,.07)
for i in range(8): put('sfx',tick(.55,2500 if i%2 else 2050),1.0+i*.5,.42,-.45,.06,.2)
put('sfx',cloth(.6),2.40,.40,.1,0,.2); put('sfx',tick(.8,1500),2.22,.45,0,0,.2); put('sfx',bloop(.9,620,1240),3.06,.55,-.2,.05,.2)
for t in (3.42,3.62,3.98,4.2): put('sfx',tick(.35,3600),t,.45,-.2,0,.1)
put('sfx',scratch(1.),4.80,.62,0,0,.12); put('sfx',whoosh(.75,180,800,.6,1.,-.3,-.1),2.78,.30,0,.1)
# ---------------------------------------------------------------- 5.0  one paper
put('sfx',whoosh(.7,300,2200,.45,1.,-.5,.4),4.92,.42,0,.1); put('bass',b808(38,1.4,1.,1.5),5.0,.42); put('sfx',flutter(2.0,1.,8),5.15,.42,0,.05,.1); put('sfx',paper(.5,.16,.5),7.10,.50,0,0,.2); put('sfx',thud(.4,120),7.15,.30)
put('mus',pad([50,57,62,65],2.2,.4,.6,900),5.4,.26,0,.2); put('mus',pad([46,53,58,65],1.7,.3,.4,900),7.5,.26,0,.2)
lead(5.5,(74,74,77,76,74,69),.44,kind='kal',dly=.18); lead(7.5,(74,74,77,79,77,74),.44,kind='kal',dly=.18); put('lead',bell(86,2.,1.,1),6.27,.18,.2,.5,0,.2)
TB={0:'ge',3:'na',6:'ge',8:'na',10:'ti',12:'ge',14:'na',15:'ti'}
for b in (5.5,7.5):
    for s,k in TB.items():
        if b+s*.125<8.95: put('drum',tabla(k,.8),b+s*.125,.40,-.15 if k=='ge' else .25,.05,.15)
put('bass',b808(38,.9,1.,1.4),5.5,.38); put('bass',b808(34,.9,1.,1.4),7.5,.38)
# ---------------------------------------------------------------- 9.0  day one, two, three: the hook grows by one note each day
for i in range(8): put('sfx',tick(.6,2500 if i%2 else 2050),9.0+i*.5,.42,.4,.06,.2)
for t0,ms in ((9.0,(74,)),(10.5,(74,74)),(12.0,(74,74,77))):
    for i,m in enumerate(ms): put('lead',santoor(m,1.6),t0+i*.25,.62,.1,.25,.05,.22); put('lead',bell(m,1.2),t0+i*.25,.22,-.1,.3)
    put('bass',b808(38,.8,1.,1.4),t0,.40); put('mus',pad([50,57,62],1.3,.1,.5,700),t0,.22,0,.2)
for f in (9.25,10.75,12.25): put('sfx',paper(1.,.27),f-.005,.95,.05,.05,.2); put('sfx',bell(98,.6),f+.26,.14,0,.4)
for t in (10.42,11.90): put('sfx',tabla('ti',1.),t,.5,0,.05,.2); put('bass',b808(33,.28,1.,1.6),t,.30)
put('amb',crickets(.40),10.06,.45); put('amb',crickets(.30),11.62,.4)
put('sfx',whoosh(.85,500,3200,.5,1.,-.7,.7),9.72,.24,0,.2); put('sfx',whoosh(.7,3000,600,.5,1.,.7,-.7),11.44,.24,0,.2)
put('sfx',whoosh(.3,400,1900,.6,1.,0,.2),12.92,.45); put('sfx',thud(.9,82),13.03,.55,0,0,.15); put('sfx',scratch(.7),12.90,.35)
for t,l,g in ((12.95,1,1.),(13.33,1,.9),(13.42,0,.6),(13.50,0,.6),(13.58,1,.9),(13.70,0,.6),(13.80,1,1.),(13.92,0,.6),(14.0,0,.6),(14.08,0,.7),(14.15,1,1.),(14.30,0,.8)): put('drum',dhol(g,bool(l)),t,.46,-.2 if l else .3,.06,.2)
for t,m in ((12.95,38),(13.80,41),(14.15,44)): put('mus',brass(m,.20,1.,2400,.01,.06),t,.26,0,.15); put('mus',brass(m+12,.20,1.,2400,.01,.06),t,.18,0,.15)
# ---------------------------------------------------------------- 14.5  day seven, a book. wow.
put('sfx',whoosh(.4,1800,400,.3,1.,.3,-.3),14.42,.30); put('sfx',riffle(.42,30,58),14.50,.40,0,0,.12); put('sfx',thud(.6,100),14.98,.5,.0,0,.2); put('sfx',paper(.5,.14,.6),14.70,.5)
for i in range(6): put('sfx',tick(.6,2500 if i%2 else 2050),14.5+i*.5,.40,-.4,.06,.2)
put('sfx',thud(.9,86),15.68,.50,.3,0,.2); put('sfx',bell(93,1.4,1.,1),15.72,.20,.3,.5)
for t,m,d in ((15.0,50,.18),(15.25,45,.18),(15.5,50,.18)): put('mus',pluck(m,.5,.35),t,.40,-.1,0,.25)
for t,m,d in ((16.98,50,.20),(17.22,49,.30)): put('mus',lp(brass(m,d,1.,700,.03,.10),700+500*sm(tt(d)/d*2)),t,.55,0,.05,.25)
put('sfx',cloth(.3),16.56,.3,-.4,0,.2); put('sfx',thud(.5,70),17.27,.45,-.4,0,.2); put('sfx',cloth(.22),17.22,.35,-.4,0,.2)
# ---------------------------------------------------------------- 17.5  this is where everyone quits
end('sfx',suck(.45),17.52,g=.30); put('amb',wind(2.6,1.,330),17.4,.60); put('mus',pad([38,45,50,53],2.7,.35,.25,420),17.45,.62,0,.25); put('mus',choir([50,53],2.4,.5,.3,1.,1),17.55,.13,0,.5); put('sfx',boom(.6,2.2,36),17.5,.42)
put('mus',flute([(17.85,69,.55),(18.45,65,.42),(18.9,64,.35),(19.3,62,.45)],.8),17.85,.30,.1,.6)
for i in range(26): u=rng.random(); put('sfx',lightoff(.9,700+700*rng.random()),17.62+1.65*u,.10+.24*(1-u)*rng.random()+.05,rng.uniform(-.9,.9),.22)
for i in range(70): put('sfx',step(.8),17.6+2.3*rng.random(),.06+.05*rng.random(),rng.uniform(-1,1),.06)
for t in (19.02,19.45,19.88): put('sfx',step(1.),t,.42,.05,.05)
for t,g in ((18.0,.55),(19.0,.65),(19.5,.6)): put('drum',heart(g),t,.62)
put('sfx',bp(noise(int(.5*SR)),3800,1.)*(rng.random(int(.5*SR))<.004)*9,19.38,.35)
end('sfx',suck(.7),20.0,g=.6); end('sfx',rev(crash(1.,.9)),20.0,g=.45)
# ---------------------------------------------------------------- 20.0  DO NOT QUIT
put('sfx',thunder(1.,2.6),20.02,.95,0,.25); put('sfx',boom(1.,2.4,43),20.02,.95,0,.10); put('drum',taiko(1.),20.02,.95,0,.35)
for m in (33,45,52): put('mus',brass(m,1.25,1.,2700,.012,.25),20.02,.34,0,.35)
put('mus',choir([57,61,64,69],1.35,.03,.2),20.02,.42,0,.6); put('sfx',thunder(.6,1.4),20.46,.45,.4,.2); put('sfx',whoosh(.9,200,5200,.3,1.,-.2,.2),20.05,.6,0,.2)
for i in range(30): u=i/29; put('lead',bell(69+(0,4,7,10,12)[i%5]+12*int(u*2.2),.7),20.12+1.15*u**.8,.17,np.sin(i*2.1)*.8,.35)
for t in (20.5,20.75,21.0,21.125,21.25,21.3125,21.375): put('drum',taiko(.8,70,.6),t,.55,.1*np.sin(t*9),.15)
roll(20.75,21.42,.15,.9); end('sfx',riser(1.2,1.,57,81),21.46,g=.52,hall=.1)
# ---------------------------------------------------------------- 21.5  the drop
for t_ in (23.44,27.93,34.40): put('sfx',whoosh(.42,420,4600,.42,1.,-.4,.4),t_,.48,0,.12)
def hit(t,g=1.): put('sfx',crash(1.),t,.42*g,0,.12); put('sfx',boom(.9,1.8,45),t,.50*g)
hit(21.5); beat(21.5,26,en=1.); lead(21.5,(74,74,77,76,74,69),1.,kind='cow san')
put('sfx',riffle(.8,24,52),21.62,.52,0,0,.12); put('sfx',clink(1.),22.44,.62,.35,.08,.2); put('mus',pad([50,57,62,65],2.,.05,.1,2200),21.5,.20,0,.1)
beat(23.5,34,0,8,en=1.2); lead(23.5,(74,74,77,None,None,None),1.,kind='cow san'); put('mus',pad([46,53,58,62],1.,.05,.03,2200),23.5,.20,0,.1); put('sfx',crash(.7,1.4),23.5,.30)
put('sfx',riffle(.78,26,84,1.,1.25),23.74,.80,-.1,0,.15); f=tt(.78); put('sfx',np.sin(tau*np.cumsum(330*2**(1.9*(f/.78)**1.4))/SR)*adsr(.78,.05,r=.03),23.74,.10,0,.1)
# gag: the beat stops dead. silence, fridge hum, the fall
put('sfx',scratch(.8),24.44,.34); put('amb',(np.sin(tau*100*tt(1.5))+.4*np.sin(tau*200*tt(1.5))+.12*lp(noise(int(1.5*SR)),500))*adsr(1.5,.05,r=.1),24.5,.055); put('sfx',whoosh(.34,500,2400,.5,1.,.1,-.2),24.48,.40)
put('sfx',thud(1.,74),24.94,.75,-.1,0,.25); put('sfx',thud(.6,96),25.14,.45,-.1,0,.25); 
for t,f_ in ((24.99,2100),(25.05,2650),(25.13,1900),(25.24,3000)): put('sfx',clink(.7,f_),t,.30,.45,.05,.2)
for i,s in enumerate((0,.125,.1875,.25,.3125,.375,.4375)): put('drum',dhol(.7+.05*i,i%3==0),25.5+s,.60,-.2+.1*i,.05,.15)
roll(25.625,25.98,.3,.9,.0625); end('sfx',riser(.6,1.,64,88),25.98,g=.42); end('sfx',suck(.5),25.98,g=.35)
# ---------------------------------------------------------------- 26.0  through the city: up a whole tone
hit(26.0,1.15); put('drum',taiko(1.),26.,.7,0,.2); beat(25.5,28,4,16,en=1.4); lead(25.5,(76,76,79,78,76,83),1.,2,6,kind='cow san'); ost(26.0,28.0,(64,71,76,71),.20); put('mus',choir([52,59,64,67],1.6,.03,.15),26.,.24,0,.35)
put('sfx',riffle(1.2,30,95,1.,1.3),25.95,.55); put('sfx',whoosh(1.5,240,2600,.55,1.,-.5,.6),25.95,.62,0,.12); put('amb',wind(2.4,1.,600,.8),26.4,.55); put('sfx',flutter(1.3,1.,13),26.2,.25,-.4)
for t in (27.05,27.28): put('sfx',bloop(.4,900,1300),t,.0)
# ---------------------------------------------------------------- 28.0  above Everest
beat(27.5,24,0,16,en=1.4); hit(28.0,1.1); lead(27.5,(76,76,79,81,79,76),.75,kind='cow san'); ost(28.0,29.5,(60,67,72,67),.20); put('mus',choir([48,55,60,64,67],1.5,.06,.1),28.,.28,0,.45); put('sfx',thud(1.,60),28.18,.4); put('sfx',lp(whoosh(.9,300,1300,.25,1.),1800),28.12,.55)
put('lead',flute([(28.0,83,.45),(28.5,84,.22),(28.75,83,.22),(29.0,79,.45)],.9),28.0,.13,.15,.45,0,.2)
beat(29.5,31,0,12,en=1.4,br=(0,0,12,0,0,0)); ost(29.5,30.5,(62,67,71,67),.21); ost(30.5,31.0,(62,66,69,74),.24); put('mus',choir([55,62,67,71],1.,.03,.1),29.5,.28,0,.45); put('mus',choir([50,57,62,66,69],.5,.03,.05),30.5,.32,0,.5); put('sfx',crash(.8),29.5,.34)
put('lead',flute([(29.5,86,.45),(30.0,83,.22),(30.25,81,.22),(30.5,86,.40)],1.),29.5,.17,.15,.45,0,.2); lead(29.5,(79,79,83,None,None,None),.7,kind='san')
put('amb',wind(3.2,1.,700,.6),28.,.60); put('sfx',riffle(2.2,20,46,1.,.9),28.2,.22); roll(30.5,30.97,.2,1.,.0625); end('sfx',riser(1.,1.,62,90),30.98,g=.44); end('sfx',suck(.45),31.,g=.55)
# ---------------------------------------------------------------- 31.0  space: the world goes quiet
put('sfx',boom(.7,3.4,33),31.0,.55,0,.5); put('mus',pad([40,47,52,59],3.7,.25,.7,520),31.0,.52,0,.4); put('mus',pad([64,67,71,78],3.6,.9,.8,2600),31.0,.20,0,.7); put('mus',choir([64,71],3.2,.9,.8,1.,1),31.2,.12,0,.9)
for t,m in ((31.25,76),(31.75,76),(32.25,79),(33.0,78),(33.5,76),(34.0,83)): put('lead',bell(m,2.6),t,.36,.3*np.sin(t*3),.9,0,.35); put('lead',bell(m+12,2.0,1.,1),t,.10,-.3*np.sin(t*3),1.2,0,.35)
put('sfx',glitter(2.6,1.,96,112,26,(0,2,4,7,9,11)),31.3,.42,0,.8); put('drum',lp(heart(.7),120),32.0,.55); put('drum',lp(heart(.6),120),33.5,.5); end('sfx',riser(.7,1.,52,64),34.45,g=.20,hall=.2)
# ---------------------------------------------------------------- 34.5  half way
put('sfx',riffle(1.08,30,88,1.,1.2),34.46,.45,0,.1); f=tt(1.1); put('mus',np.stack([saw(82.41*2**(1.45*sm(f/1.1)),len(f)),saw(82.8*2**(1.45*sm(f/1.1)),len(f))],1)*(.25+.75*(np.sin(tau*8*f)>-.2))[:,None]*adsr(1.1,.03,r=.01)[:,None]*.5,34.46,.24,0,.15)
put('sfx',thud(1.,58),35.56,.95,0,.35); put('mus',brass(35,.5,1.,900,.01,.35),35.56,.40,0,.5); put('sfx',np.sin(tau*np.cumsum(330*np.exp(-tt(.7)*3.2))/SR)*adsr(.7,.004,r=.2)*np.exp(-tt(.7)*3),35.62,.20,0,.4)
for i in range(34): put('lead',bell(71+[0,2,3,5,7,8,10][i%7]+12*(i//7)*(1 if i<28 else 1)-(12 if i>27 else 0),.5),35.2+i*.022,.075+.0015*i,-.6+1.2*i/33,.5)
put('mus',pad([47,54,59],2.0,.4,.35,600),35.6,.42,0,.35); put('mus',pad([71,72],1.7,.5,.4,2400),35.8,.09,0,.8)
for i in range(8): put('sfx',tick(.6,1900 if i%2 else 1500),35.5+i*.25,.30,.3*(-1)**i,.25)
put('lead',flute([(36.3,71,.35),(36.75,72,.5)],.7),36.3,.22,.1,.8)
# ---------------------------------------------------------------- 37.5  one more day
for t,g in ((37.5,.9),(38.0,.95),(38.5,1.)): put('drum',heart(g),t,.80,0,.05)
put('mus',pad([83,84],1.25,.4,.10,3500,1.,.2)*(.6+.4*np.sin(tau*13*tt(1.25)))[:,None],37.5,.075,0,.5); put('amb',lp(noise(int(1.3*SR)),300)*adsr(1.3,.3,r=.08),37.45,.12)
put('sfx',paper(1.,.42,1.3),38.98,1.05,.15,.25,.15); put('sfx',bell(95,.8,1.,1),39.38,.18,.1,.6); end('sfx',suck(.34),39.5,g=.75); end('sfx',rev(crash(1.,.34)),39.5,g=.5)
# ---------------------------------------------------------------- 39.5  BOOM
T0=39.53; put('sfx',boom(1.15,4.2,38),T0,1.15,0,.18); put('sfx',boom(.8,2.2,62),T0,.55); put('sfx',thunder(1.,2.8),T0,.70,0,.3); put('sfx',crash(1.,3.2),39.5,.62,0,.25); put('drum',taiko(1.,55,1.5),T0,1.,0,.4)
for m in (28,40,47,52): put('mus',brass(m,1.9,1.,3000,.01,.4),39.5,.30,0,.35)
put('mus',choir([52,59,64,67,71,76],2.05,.02,.25),39.5,.60,0,.6); put('mus',choir([48,55,60,64,67,72],2.1,.06,.8),41.5,.34,0,.6)
for t,m,l in ((39.5,76,.5),(40.0,76,.5),(40.5,79,.95),(41.5,78,.5)):
    put('lead',cow(m,l),t,.46,-.1,.3,.05,.2); put('lead',cow(m-12,l),t,.26,.2,.2); put('lead',santoor(m,1.6),t,.50,.2,.4,0,.25); put('lead',strings(m+12,l,1.,6000,.02,.1),t,.16,0,.5); put('mus',brass(m-24,l*.9,1.,2200),t,.20,0,.3)
for t,v in ((39.53,1.),(40.25,.8),(40.5,0),(41.0,.9),(41.25,.8),(41.5,1.)):
    if v: kk(t,v)
for t in (40.5,41.5): put('drum',clap(1.),t,.75,0,.30,.2); put('drum',taiko(.8,80,.7),t,.5,0,.25)
for m,t,d,s in ((28,39.55,.95,None),(28,40.5,.5,(.1,40)),(31,41.0,.5,None),(24,41.5,.9,None)): put('bass',b808(m,d,1.,3.4,s),t,.78)
for t,l in ((40.0,0),(40.125,0),(40.25,1),(40.75,0),(40.875,0),(41.0,1),(41.125,0),(41.25,0),(41.3125,0),(41.375,0)): put('drum',dhol(.8,bool(l)),t,.42,-.3 if l else .35,.15,.1)
put('sfx',glitter(2.3,1.,86,108,90),39.6,.85,0,.6); put('sfx',flutter(2.6,1.,15),39.62,.42,0,.2); put('sfx',riffle(1.4,60,16,1.,.4),39.6,.30,0,.1); put('sfx',whoosh(1.3,4200,240,.08,1.,-.3,.3),39.56,.60,0,.2)
# ---------------------------------------------------------------- 42.0  on the Moon: the hook, slow and warm
put('mus',pad([48,55,60,64,71],1.7,.1,.5,1500),41.95,.34,0,.45); put('mus',pad([43,50,55,59,62,69],2.3,.25,.5,1700),43.45,.40,0,.45); put('mus',pad([50,57,62,66,69],1.6,.25,.6,1700),45.45,.40,0,.45)
for t0,ch in ((42.0,(48,55,64,67)),(43.5,(43,55,62,71)),(45.5,(50,57,66,69))):
    for i,m in enumerate(ch): put('mus',ep(m,2.2),t0+i*.125,.19,(i-1.5)*.25,.35,0,.1); put('mus',pluck(m+12,1.6,.4),t0+.5+i*.125,.13,(1.5-i)*.3,.35,0,.15)
for t,m,l in ((42.0,76,.45),(42.5,83,.9),(43.5,79,.45),(44.0,79,.45),(44.5,83,.45),(45.0,81,.45),(45.5,78,.40),(46.0,81,.9)): put('lead',bell(m,2.2),t,.21,.15,.6,0,.22)
put('lead',flute([(42.5,71,.85),(43.5,74,.42),(44.0,74,.40),(44.5,79,.75),(45.5,78,.42),(46.0,81,.80)],.85),42.5,.17,-.1,.6,0,.15)
for t in (42.0,43.5,45.5): put('drum',lp(kick(.7,.4,110,45,1.4),500),t,.50,0,.1); put('bass',b808({42.0:36,43.5:31,45.5:38}[t],1.4,1.,1.3),t,.36)
put('sfx',flutter(4.,1.,5),42.2,.12,0,.2); put('sfx',glitter(3.4,1.,91,110,20,(0,2,4,7,9,11)),42.3,.34,0,.7); put('amb',wind(5.,1.,500,.3),42.0,.10)
# ---------------------------------------------------------------- 46.5  and back to the first frame
end('sfx',riser(1.5,1.,50,74),48.,g=.42,hall=.05); end('sfx',rev(crash(1.,1.3)),48.,g=.42); end('sfx',suck(.55),48.,g=.60); put('sfx',whoosh(1.5,240,1800,.85,1.,.4,-.2),46.5,.50); end('mus',rev(choir([50,57,62,65],1.4,.02,1.2)),48.,g=.34)
roll(47.25,47.95,.08,.55,.0625,g=.32)
# ================================================================ mix
vo,_=sf.read('vo.wav'); vo=np.concatenate([vo,np.zeros(X-len(vo))]); a=np.sqrt(signal.fftconvolve(vo**2,np.ones(1200)/1200,'same').clip(0)); 
@nb.njit(cache=True)
def fol(x,at,re):
    y=np.empty_like(x); s=0.
    for i in range(len(x)): c=at if x[i]>s else re; s+=c*(x[i]-s); y[i]=s
    return y
e=np.clip(a/.10,0,1)**.6; e=np.roll(e,-1400); e=fol(e,1/(.018*SR),1/(.20*SR))
kd=np.zeros(X)
for t,v in KT: i=int(t*SR); n=int(.36*SR); u=np.arange(n)/SR; kd[i:i+n]=np.maximum(kd[i:i+n],v*np.minimum(1,u/.004)*np.exp(-np.maximum(0,u-.03)/.085))
Rm=mkir(.45,.004,7000,seed=4); Hl=mkir(2.6,.022,8500,seed=5)
DUCK=dict(drum=.42,bass=.30,mus=.68,lead=.62,sfx=.52,amb=.55); SC=dict(drum=0,bass=.62,mus=.55,lead=.28,sfx=.12,amb=.2); GN=dict(drum=.92,bass=.86,mus=1.0,lead=.92,sfx=.92,amb=1.)
_tl=np.arange(X)/SR; _st=lambda ks:np.interp(_tl,sum([[a,b-.03] for a,b,_ in ks],[]),sum([[g,g] for *_,g in ks],[]))
RIDE=dict(lead=_st(((0,1.3,1.85),(1.3,5,1.),(5,9,1.2),(9,13,1.4),(13,20,1.),(20,21.5,1.5),(21.5,31,2.7),(31,34.5,1.05),(34.5,39.5,1.15),(39.5,42,1.9),(42,46.5,1.),(46.5,60,1.4))),mus=_st(((0,21.5,1.),(21.5,31,1.75),(31,39.5,1.),(39.5,42,1.1),(42,60,1.))),drum=_st(((0,21.5,1.),(21.5,31,.80),(31,39.5,1.),(39.5,42,.86),(42,60,1.))))
dd=np.zeros((X,2)); 
for k,(dt,fb,pn) in enumerate(((.375,.42,-1),(.75,.30,1),(1.125,.19,-1),(1.5,.11,1))): i=int(dt*SR); q=lp(DL[:X-i],3800-500*k)*fb; dd[i:]+=q*np.array([1.25 if pn<0 else .45,1.25 if pn>0 else .45])
D['lead']+=hp(dd,300); H['lead']+=dd*.25
mus=np.zeros((X,2)); ST={}
for k in KS:
    y=D[k]+conv(H[k],Hl)*.62+conv(R_[k],Rm)*.75; g=(1-DUCK[k]*e)*(1-SC[k]*kd); y=y*(g*RIDE.get(k,1.))[:,None]*GN[k]
    if k in('mus','lead'): m=bp(y,2300,.55); y=y-m*(.58*e)[:,None]      # leave room for the voice
    ST[k]=y; mus+=y
# voice: centre, dry and close; space opens up on the big moments
sp=lambda ks:np.interp(np.arange(X)/SR,[a for a,_ in ks],[b for _,b in ks]); hv=sp([(0,.02),(4.9,.02),(5,.03),(17.4,.03),(17.6,.14),(19.9,.16),(20.0,.42),(21.4,.42),(21.5,.04),(25.9,.04),(26.0,.10),(27.9,.12),(28.0,.16),(30.9,.18),(31.0,.30),(34.4,.32),(34.5,.20),(37.4,.18),(37.5,.10),(39.4,.10),(39.5,.40),(41.5,.40),(42,.16),(46.4,.16),(46.6,.05),(48,.02)]); rv=sp([(0,.10),(17.4,.10),(17.6,.02),(21.4,.02),(21.5,.08),(25.9,.10),(26.1,.0),(48,.0)])
V2=np.stack([vo,vo],1); vv=V2*.98+conv(hp(V2*hv[:,None],250),Hl)*.60+conv(V2*rv[:,None],Rm)*.8; ec=np.zeros((X,2)); i=int(.375*SR); ec[i:]=lp(hp(V2[:X-i],400),2600)*sp([(0,0),(31.9,0),(32,.22),(34.3,.22),(34.4,0),(39.4,0),(39.5,.25),(41.4,.2),(41.6,0),(48,0)])[:X-i,None]; vv+=ec
out=mus*float(sys.argv[1] if len(sys.argv)>1 else .80)+vv; out[:X-N]+=out[N:]; out=out[:N]; wrapm=mus.copy(); wrapm[:X-N]+=wrapm[N:]
out=hp(out,28); 
@nb.njit(cache=True)
def comp(x,l,th,ra,at,re):
    g=np.empty(len(l)); s=0.
    for i in range(len(l)):
        d=20*np.log10(l[i]+1e-9)-th; t=0. if d<=0 else d*(1-1/ra); c=at if t>s else re; s+=c*(t-s); g[i]=10**(-s/20)
    return g
l=np.sqrt(signal.fftconvolve((out**2).mean(1),np.ones(2400)/2400,'same').clip(0)); out=out*comp(out,l,-13.5,1.9,1/(.012*SR),1/(.16*SR))[:,None]*1.25
def limit(x,c=.89,la=.004):
    from scipy.ndimage import maximum_filter1d,uniform_filter1d
    up=signal.resample_poly(x,4,1,axis=0); p=np.abs(up).max(1); p=p[:len(p)//4*4].reshape(-1,4).max(1); n=int(la*SR); g=np.minimum(1,c/np.maximum(maximum_filter1d(p,2*n+1),1e-9)); g=uniform_filter1d(g,n); g=np.minimum(g,1); r=fol(1-g,1.,1/(.09*SR)); return x[:len(g)]*(1-np.maximum(r,1-g))[:,None]
out=np.tanh(out*1.06)/1.0; sf.write('/tmp/pre.wav',out,SR,subtype='FLOAT')
import subprocess,re as _re
def lufs(p): r=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; r=r[r.rfind('Summary'):]; return float(_re.search(r'I:\s+(-?[\d.]+)',r)[1]),float(_re.search(r'Peak:\s+(-?[\d.]+)',r)[1]),float(_re.search(r'LRA:\s+([\d.]+)',r)[1])
L,_,_=lufs('/tmp/pre.wav'); g=db(-14.0-L)
for _ in range(3): y=limit(out*g); sf.write('mix.wav',y,SR,subtype='PCM_24'); L2,pk,lra=lufs('mix.wav'); g*=db(-14.0-L2)
sf.write('/tmp/m_only.wav',limit(wrapm[:N]*.8),SR); sf.write('/tmp/v_only.wav',vv[:N],SR); np.savez('/tmp/stems.npz',**{k:v[:N].astype(np.float32) for k,v in ST.items()},vo=vv[:N].astype(np.float32))
print('LUFS %.1f  true peak %.1f dB  range %.1f'%(L2,pk,lra),'len',len(y)/SR)
