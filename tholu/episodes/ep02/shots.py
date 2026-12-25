import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,next(p for p in(H+'/../../tholu',H+'/../../draw') if os.path.exists(p+'/kit.py')))
from kit import *
E=Episode(__file__); U,N,T=E.use,E.new,E.t
# 1  he wakes, everyone is tiny
U(51,'c1:0','c1:3'); E.tag('SAB CHHOTE KYUN?',-1,'c1:7',y=200,size=84); U(52,'c1:3','c1:9',hit='c1:8'); U(53,'c1:9','c1:12')
def ped(c,cm,t,lt,u): plane(c,cm,-60,190,G0+18,tree(1,'#5a9a3c','#8fc04a'),.20+.012*math.sin(t*9)); x,y=cm.to(190,G0-60,-60); glow(c,x,y,150,'#fff0b0',.25)
N('c1:12','c1:14','day',[A('KINGOLD',-120,'bow',th1=8,th2=-8)],'push','full',draw=ped,look=30,hit='c1:13')
def gai(c,cm,t,lt,u): plane(c,cm,-60,210+18*math.sin(t*3),G0+4-6*abs(math.sin(t*7)),cow(),.42)
N('c1:14','c1:17','day',[A('KINGOLD',-140,'shock')],'swing','full',draw=gai,look=30,hit='c1:16')
N('c1:17','c2:0','cosmos',[A('KINGOLD',0,'think arms@c1:20')],'push','mid',hit='c1:20',mood='holy')
# 2  who he was
U(25,'c2:0','c2:3',mood='gold'); T_=E.tag; T_('MUCHUKUNDA','c2:2','c2:3',col='#1f6a6c'); U(29,'c2:3','c2:8',mood='war'); U(31,'c2:8','c2:9',mood='sad'); U(19,'c2:9','c2:15',mood='dark'); U(30,'c2:15','c3:0',mood='holy',hit='c2:18')
# 3  kaliyug = today
U(52,'c3:0','c3:9',mood='calm',mirror=True); N('c3:9','c3:12','gold',[A('KINGOLD',0,'think shock@c3:10')],'push','mid',hit='c3:10',mood='dark'); N('c3:12','c4:0','city',[],'rise','full',fx='bolt embers flash',hit='c3:12',mood='war',grade=dict(warm=.10,exp=1.0)); T_('KALIYUG','c3:12','c4:0',y=900,size=120)
# 4  what shrinks
def leaf_(c,cm,t,lt,u): plane(c,cm,-80,40,-930,longleaf('श्रीमद्भागवत',True),.70,1.5*math.sin(t*1.4))
N('c4:0','c4:9','palace',[A('RISHI',-150,'stand tell@c4:2 up@c4:8',talk=True)],'push','full',draw=leaf_,mood='calm')
W5=['c4:9','c4:10','c4:11','c4:12','c4:14']; N('c4:9','c5:0','red',[A('MAN2',0,'stand shock@c4:9 sad@c4:11 shock@c4:14',sc=step(E,W5,.74,1.08))],'pull','full',fx='rays',hit=W5,mood='war')
for a,b,s in zip(W5,W5[1:]+['c5:0'],('UMAR','TAAKAT','SACH','DAYA','YAADDASHT')): T_(s,a,b,y=560,size=130)
# 5  the mirror
U(45,'c5:0','c5:3',mood='night'); U(46,'c5:3','c5:6',mood='night')
def ghadi(c,cm,t,lt,u): bigclock(c,W*.5,H*.30,250+10*math.sin(t*20),t,24)
N('c5:6','c6:0','blue',[A('MODERN',0,'think shock@c5:11',y=60)],'push','full',draw=ghadi,mood='dark',hit='c5:11')
# 6  attention is a flame
a6,b6=T('c6:4'),T('c6:8')
def jyoti(c,cm,t,lt,u):
    k=lerp(1.,.16,ss(a6,b6,t)); plane(c,cm,-10,0,G0-30,lamp(),1.9); x,y=cm.to(0,G0-160,-10); glow(c,x,y-160*k,900*k+90,'#ffb45a',.55); flame(c,x,y,520*k*cm.zoom,230*k*cm.zoom,t,3)
N('c6:0','c7:0','room',[],'push','full',draw=jyoti,mood='sad',grade=dict(exp=.72,bloom=.9))
# 7  Arjuna asks
N('c7:0','c7:6','dusk',[A('ARJUNA',-235,'sad talk@c7:3',sc=.92),A('KRISHNA',245,'calm',face='left',sc=.92)],'push','full',fx='dust',mood='calm')
N('c7:6','c7:12','dusk',[A('ARJUNA',-40,'tell arms@c7:10',talk=True,wind=-1.1)],'left','mid',fx='leaves dust whip',mood='run',hit='c7:10'); N('c7:12','c8:0','violet',[A('ARJUNA',0,'raise_ shock@c7:14',talk=True,wind=-.9)],'rise','full',fx='leaves',mood='run')
# 8  Krishna answers
N('c8:0','c8:8','mathura',[A('KRISHNA',0,'calm bless@c8:3')],'push','full',fx='halo',mood='holy'); N('c8:8','c8:12','cosmos',[A('KRISHNA',0,'calm talk@c8:9',talk=True)],'push','mid',hit='c8:10',mood='holy')
def shlok(c,cm,t,lt,u): verse(c,cm,['अभ्यासेन तु कौन्तेय','वैराग्येण च गृह्यते ॥'],-930,-40,t)
N('c8:12','c8:18','cosmos',[A('KRISHNA',0,'bless',y=130,sc=.86)],'still','full',draw=shlok,mood='holy'); T_('BHAGAVAD GITA 6.35','c8:12','c8:18',y=1300,size=46,col='#6a1a20')
def spark(c,cm,t,lt,u): h=T('c8:19'); v=ss(h-.5,h,t); x,y=cm.to(lerp(520,205,v)+60*math.sin(t*6)*(1-v),lerp(-900,-640,v)+50*math.cos(t*7)*(1-v),-20); glow(c,x,y,210+90*(t>h)*math.exp(-(t-h)*3),'#ffd98a',.8); c.drawCircle(x,y,17,P('#ffffff'))
N('c8:18','c9:0','cosmos',[A('KRISHNA',-40,'bless raise_@c8:19',mood=1.4,brow=0,mouth=0)],'push','mid',draw=spark,hit='c8:19',mood='holy')
# 9  ten minutes
N('c9:0','c9:5','room',[A('MODERNW',0,'stand talk@c9:3')],'push','full',mood='night',hit='c9:3'); T_('10 MINUTE','c9:3','c9:5',y=520,size=130,col='#1f6a6c')
def ulta(c,cm,t,lt,u):
    h=T('c9:6'); q=kf(t,[(h-.05,0),(h+.22,180,'back')]); s=math.cos(math.radians(q))
    with at(c,W/2,H*.40,-8+4*math.sin(t*2),4.4*max(.04,abs(s)),4.4): phone(t,1. if s>0 else 0.)(c)
N('c9:5','c9:7','blue',[],'push','full',draw=ulta,hit='c9:6',mood='night')
mx=go(E,('c9:7',-150),('c9:9',330),('c9:10',330),('c9:12',-150),('c9:13',-150),('c9:15',340),('c9:16',340),('c9:17+.35',-150)); fl_=lambda t:1 if (mx(t+.02)>=mx(t)) else -1
def mann(c,cm,t,lt,u): 
    r_,b=run(t,3.1,1.); X=mx(t); Y=lerp(-660,G0-84,ss(-150,40,X)); x,y=cm.to(X,Y,-60); glow(c,x,y,230,'#ffd98a',.6); r_.update(t=t,flip=fl_(t),wind=-.7); shot_actor(c,cm,-60,MODERNW,X,Y-b*.3,.30,rim=('#fff6d8',1.,0,-1),mul=(1.2,1.1,.9),p={**Actor.BASE,**r_})
N('c9:7','c9:13','day',[A('MODERNW',-170,'think point@c9:10')],'still','full',draw=mann,mood='run',hit='c9:10'); N('c9:13','c9:18','green',[A('MODERNW',-170,'tired point@c9:15')],'still','full',draw=mann,mood='run',hit='c9:15'); N('c9:18','c10:0','gold',[A('MODERNW',0,'stand pray@c9:19')],'push','full',fx='halo rays',hit='c9:19',mood='holy')
# 10  your turn, and back to the start
U(38,'c10:0','c10:5',mood='dark',hit='c10:2'); N('c10:5','c10:8','heaven',[A('KINGOLD',0,'stand point@c10:6',talk=True)],'push','mid',hit='c10:6',mood='gold'); U(54,'c10:8','c10:10',mood='gold'); N('c10:10','c10:14','room',[A('MODERN',0,'think')],'push','full',mood='night')
def safed(c,cm,t,lt,u): c.drawRect(S.Rect.MakeWH(W,H),P('#fff8e6',.96*ss(E.D-.40,E.D-.05,t)))
N('c10:14',E.D+1,'day',[A('MODERNW',-235,'arms',sc=.9),A('MODERN',240,'tired',face='left',sc=.9)],'push','full',draw=safed,mood='gold'); T_('HAAN YA NAHI?','c10:16',E.D,y=520,size=110)
E.go()
