import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../../draw')
from extra import *
E=Episode(__file__); N,T,G=E.new,E.t,E.tag; M='MODERNW'; Bl=dict(eye=.05); KD='DHRIT'
def D(x=0,do='stand',**k): return A(KD,x,do,**{'eye':.05,**k})
def eyes(c,cm,t,lt,u,x=0,y=-560,k=1.):
    for i,s in enumerate((-1,1)): px,py=cm.to(x+s*95,y+16*math.sin(t*2+i),-40); glow(c,px,py,190*k,'#fff0a0',.7); eye(c,px,py,1.75*k,1. if (t%2.6)>.14 else .1,(math.sin(t*1.7)*.8,0))
# 1
N('c1:here','c1:your#2','sun',[A(M,0,'stand arms@c1:new',talk=False)],'push','mid',fx='gold',hit='c1:job',mood='gold'); G('YOUR NEW JOB',-1,'c1:your#2',y=250,size=96)
N('c1:your#2','c1:he','hall',[D(0,'stand')],'rise','full',fx='rays',hit='c1:king',mood='gold'); G('YOUR BOSS','c1:boss','c1:he',y=330,size=110,col='#5a2f86')
N('c1:he','c1:and','lilac',[D(0,'stand')],'push','mid',hit='c1:blind',mood='calm')
N('c1:and','c1:you','camp',[A('DURYO',-260,'weapon tired@c1:dying',prop='sword',sc=.8),A('KING',20,'weapon sad@c1:dying',prop='sword',sc=.8),A('FRIEND',290,'weapon tired@c1:dying',prop='sword',face='left',sc=.8)],'left','full',fx='dust',hit='c1:dying',mood='sad')
N('c1:you','c2:0','hallR',[A(M,-250,'stand shock@c1:tell',sc=.88),D(220,'stand',face='left',sc=.95)],'push','full',hit='c1:tell',mood='gold')
# 2
N('c2:not','c2:he','sky',[A('DURYO',0,'stand')],'push','mid',mood='calm')
def sau(c,cm,t,lt,u):
    a=T('c2:hundred')-.35
    for i in range(100):
        q=e_back(clamp((t-a-i*.006)/.25)); x=W*.5+(i%10-4.5)*98; y=430+(i//10)*96
        if q>.02: c.save(); c.translate(x,y-6*abs(math.sin(t*5+i))); c.scale(.10*q,.10*q); ACTORS['DURYO' if i%3 else 'KING'].draw(c,0,0,t=t+i); c.restore()
N('c2:he','c3:0','pink',[],'still','full',draw=sau,hit='c2:hundred',mood='gold'); G('100 SONS','c2:hundred','c3:0',y=300,size=130)
# 3
N('c3:in','c3:called','camp',[A(M,-40,'think up@c3:job')],'right','full',fx='dust',mood='calm')
N('c3:called','c3:he','mint',[A('SANJAY',0,'stand pray@c3:sanjay')],'push','mid',fx='halo',hit='c3:sanjay',mood='holy'); G('SANJAY','c3:sanjay','c3:he',y=330,size=130,col='#1f8a8c')
def hanko(c,cm,t,lt,u): pass
sx=go(E,('c3:he',-160),('c4:0',140))
mix_world('drive','day',lambda c,cm,t:chariot(c,cm,t,sx(t),z=70,sc=1.10,spin=t*320))
N('c3:he','c4:0','drive',[D(lambda t:sx(t)-90,'stand',y=-150,sc=.72),A('SANJAY',lambda t:sx(t)+130,'weapon',y=-150,sc=.72)],'right','full',fx='leaves dust',hit='c3:chariot',mood='run')
# 4
N('c4:before','c4:do','hallR',[A('VYAS',-250,'stand tell@c4:asked',sc=.92),D(230,'stand',face='left',sc=.95)],'push','full',mood='calm'); G('VYASA','c4:wise','c4:do',y=330,size=110,col='#7a2c1e')
N('c4:do','c4:the#3' if 0 else 'c4:the#3','cosmos',[A('VYAS',0,'tell',talk=True,y=130,sc=.86)],'push','full',draw=eyes,fx='',hit='c4:eyes',mood='holy')
N('c4:the#3','c4:i','lilac',[D(0,'stand shock@c4:no')],'push','mid',hit='c4:no',mood='sad'); G('NO.','c4:no','c4:i',y=330,size=170)
N('c4:i','c4:just','dusk',[D(0,'sad')],'pull','full',fx='dust',mood='sad')
N('c4:just','c5:0','hallR',[D(-230,'point',sc=.92,talk=True),A('SANJAY',260,'stand shock@c4:tell',face='left',sc=.88)],'push','full',hit='c4:tell',mood='calm')
# 5
N('c5:so','c5:day','cosmos',[A('SANJAY',0,'arms shock@c5:magic',y=130,sc=.86,fade=None)],'push','full',draw=eyes,hit='c5:magic',mood='holy'); G('MAGIC EYES','c5:magic','c5:day',y=1310,size=80,col='#1f8a8c')
N('c5:day','c5:or','day',[A('SANJAY',0,'point',sc=.9)],'left','full',fx='leaves',mood='gold')
N('c5:or','c5:hidden','night',[A('SANJAY',0,'point',face='left',sc=.9)],'right','full',fx='dust',mood='night',hit='c5:night')
def chupa(c,cm,t,lt,u): plane(c,cm,-60,-10+30*math.sin(t*3),G0+40,bush(0),1.5)
N('c5:hidden','c5:he#3','forest',[A('CHILD',0,'laugh',y=-70,sc=1.3),A('SANJAY',-330,'point',sc=.85)],'push','full',draw=chupa,hit='c5:open',mood='calm')
def soch(c,cm,t,lt,u):
    x,y=W*.66,H*.24; q=e_back(clamp((t-T('c5:people'))/.3))
    for a,b,r in((x-150,y+230,16),(x-110,y+175,28)): c.drawCircle(a,b,r*q,P('#fffdf4')); c.drawCircle(a,b,r*q,P(INK,1,5))
    if q>.02: cl=oval(x,y,230*q,130*q); c.drawPath(cl,P('#fffdf4')); c.drawPath(cl,P(INK,1,7)); [put_coin(c,x+dx*q,y+8*math.sin(t*4+dx),q) for dx in(-110,0,110)]
def put_coin(c,x,y,q): c.save(); c.translate(x,y); c.scale(1.05*q,1.05*q); put(c,coin()); c.restore()
N('c5:he#3','c6:0','pink',[A('KING',60,'think',sc=.95),A('SANJAY',-340,'up',sc=.7)],'push','full',draw=soch,hit='c5:thinking',mood='gold')
# 6
N('c6:and','c6:so','sun',[A('SANJAY',0,'stand arms@c6:never')],'swing','full',fx='leaves',hit='c6:never',mood='run')
N('c6:so','c7:0','room',[A(M,0,'tired sad@c6:sick')],'push','mid',hit='c6:sick',mood='night'); G('SICK LEAVE: 0','c6:even','c7:0',y=330,size=100)
# 7
hx=go(E,('c7:then',-420),('c7:bhishma',160))
N('c7:then','c7:bhishma','camp',[A('SANJAY',hx,'stand',run_=2.6,sc=.85)],'left','full',fx='dust leaves',mood='run')
for a,b,w,wd,cl,wh in(('c7:bhishma','c7:drona','BHISHMA','sky','#5a6a8a','c7:fallen'),('c7:drona','c7:karna','DRONA','mint','#2f7a5a','c7:dead'),('c7:karna','c7:and','KARNA','sun','#c9572c','c7:dead#2')): N(a,b,wd,[A(w,0,f'stand tired@{wh}',sc=.95)],'push','full',hit=wh,mood='sad'); G(w,a,b,y=330,size=120,col=cl)
def kam(c,cm,t,lt,u):
    a=T('c7:more')
    for i in range(100):
        k=(i*37)%100; q=ss(0,.5,t-a-k*.008) if k>12 else 0; x=W*.5+(i%10-4.5)*98; y=430+(i//10)*96
        c.save(); c.translate(x,y-70*q); c.scale(.10,.10)
        if q<.98: c.saveLayerAlpha(None,int(255*(1-q))); ACTORS['DURYO' if i%3 else 'KING'].draw(c,0,0,t=t+i); c.restore()
        c.restore()
N('c7:and','c7:until','pink',[],'still','full',draw=kam,hit='c7:more',mood='sad')
N('c7:until','c8:0','dusk',[A('DURYO',0,'stand tired@c7:duryodhana',prop='mace')],'push','full',fx='dust',hit='c7:duryodhana',mood='sad'); G('DURYODHANA','c7:duryodhana','c8:0',y=330,size=110)
# 8
N('c8:you','c8:but','hallR',[A('SANJAY',-250,'pray shock@c8:shoot',sc=.88),D(230,'raise_ stand@c8:messenger',face='left',sc=.95)],'push','full',hit="c8:shoot",mood='gold'); G("DON'T SHOOT!","c8:shoot",'c8:but',y=330,size=110)
N('c8:but','c9:0','lilac',[A('SANJAY',0,'stand sad@c8:feels')],'push','mid',hit='c8:feels',mood='sad')
# 9
N('c9:here','c9:from','mint',[A('SANJAY',0,'talk up@c9:nobody',talk=True)],'push','full',fx='leaves',hit='c9:nobody',mood='calm')
N('c9:from','c9:krishna','camp',[A('SANJAY',-120,'stand think@c9:heard',sc=.9)],'right','full',fx='dust',mood='calm')
N('c9:krishna','c9:today','rath',[A('KRISHNA',150,'calm bless@c9:talking',face='left',y=-150,sc=.80),A('ARJUNA',-130,'pray',y=-150,sc=.80)],'push','full',fx='halo leaves',hit='c9:krishna',mood='holy')
N('c9:today','c10:0','cosmos',[A('KRISHNA',0,'bless',y=130,sc=.86)],'still','full',draw=lambda c,cm,t,lt,u:plane(c,cm,-60,0,-800,longleaf('भगवद्गीता',True),.80,1.4*math.sin(t*1.3)),hit='c9:gita',mood='holy')
# 10
N('c10:and','c10:every','hallR',[A('SANJAY',-240,'pray',sc=.9),D(230,'sad',face='left',sc=.95)],'push','full',mood='calm')
def shlok(c,cm,t,lt,u): verse(c,cm,['संस्मृत्य संस्मृत्य','हृष्यामि च मुहुर्मुहुः ॥'],-960,-40,t)
N('c10:every','c10:i#2','cosmos',[A('SANJAY',0,'pray',y=130,sc=.86)],'still','full',draw=shlok,mood='holy'); G('BHAGAVAD GITA 18.76','c10:every','c10:i#2',y=1310,size=46,col='#6a1a20')
N('c10:i#2','c11:0','sun',[A('SANJAY',0,'arms laugh@c10:again')],'rise','full',fx='halo gold',hit=['c10:happy','c10:again'],mood='gold')
# 11
N('c11:worst','c11:and','lilac',[A('SANJAY',0,'tired')],'push','mid',mood='sad')
def jyot(c,cm,t,lt,u): x,y=cm.to(150,-520,-30); glow(c,x,y,330+30*math.sin(t*4),'#ffe08a',.8); c.save(); c.translate(x,y); c.scale(.9,.9); c.rotate(t*30); put(c,disc(70)); c.restore()
N('c11:and','c11:bad','night',[A('SANJAY',-60,'think calm@c11:good')],'push','full',draw=jyot,hit='c11:good',mood='holy')
N('c11:bad','c11:before','city',[A(M,0,'tired',walk=60)],'right','full',mood='night',hit='c11:bad')
N('c11:before','c12:0','room',[A(M,-40,'think calm@c11:good#2')],'push','full',draw=jyot,hit='c11:good#2',mood='holy')
# 12
N('c12:now','c12:how','pink',[A('SANJAY',0,'point',talk=True)],'push','mid',mood='gold')
N('c12:how',E.D+1,'hallR',[A(M,-250,'think shock@c12:last',sc=.88),D(220,'stand point@c12:job',face='left',sc=.95)],'push','full',hit='c12:last',mood='gold'); G('HOW MANY DAYS?','c12:days',E.D,y=330,size=104)
smooth(E); E.go()
