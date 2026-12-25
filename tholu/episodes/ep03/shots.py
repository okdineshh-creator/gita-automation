import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../../draw')
from extra import *
E=Episode(__file__); N,T,G=E.new,E.t,E.tag; M='MODERN'; J=lambda x,a=6:(lambda t:x+jit(t+x*.01,a))
def leaf1(s,y=-930,k=.70): return lambda c,cm,t,lt,u: plane(c,cm,-80,20,y,longleaf(s,True),k,1.5*math.sin(t*1.4))
# 1
N('c1:you','c1:you#2','herd',[A(M,0,'sleepy shock@c1:wake',sc=.95)],'push','mid',fx='dust',hit='c1:up',mood='war'); G('WHERE AM I?',-1,'c1:you#2',y=250,size=92)
N('c1:you#2','c1:but','herdclose',[A(M,-20,'shock arms@c1:mahabharata',sc=.66)],'pull','full',fx='dust',hit='c1:mahabharata',mood='war'); G('MAHABHARATA','c1:mahabharata','c1:but',y=330,size=110)
N('c1:but','c1:you#3','pink',[A(M,0,'stand up@c1:wait')],'push','mid',hit='c1:wait',mood='gold')
N('c1:you#3','c2:0','sun',[A('ARJUNA',-190,'weapon',prop='bow',sc=1.02),A(M,300,'think sad@c1:arjuna',face='left',sc=.64)],'push','full',fx='halo',hit='c1:arjuna',mood='gold'); G('NOT YOU','c1:not','c2:0',y=330,col='#2f5f9a')
# 2
cx=go(E,('c2:no',-40),('c2:no#2',1500))
N('c2:no','c2:no#2','camp',[A(M,-330,'point sad@c2:chariot',sc=.8)],'right','full',fx='dust leaves',draw=lambda c,cm,t,lt,u:chariot(c,cm,t,cx(t),z=20,sc=1.1,spin=t*400),mood='run')
N('c2:no#2','c2:nobody','sky',[A(M,0,'think shock@c2:armor')],'push','mid',hit='c2:armor',mood='gold')
N('c2:nobody','c2:you','camp',[A(M,0,'arms sad@c2:name',sc=.85)],'left','full',fx='dust',draw=lambda c,cm,t,lt,u:army(c,cm,t,[(-150,5)],y0=G0+240,hz='#a0506a',march=1.4),mood='sad'); G('NAME: ???','c2:your','c2:you',y=360,size=100,col='#1f6a6c')
N('c2:you','c2:and','mint',[A(M,-20,'stand weapon@c2:spear',prop='spear')],'push','full',hit='c2:spear',mood='run')
N('c2:and','c3:0','herdclose',[A(M,0,'weapon shock@c2:wall',prop='spear',sc=.6,y=10)],'push','full',fx='dust',hit='c2:elephants',mood='war')
# 3
N('c3:around','c3:in','camp',[A(M,0,'stand look@c3:people' if 0 else 'stand arms@c3:people',sc=.5,y=40)],'rise','wide',fx='dust',hit='c3:million',mood='war'); G('4,000,000 PEOPLE','c3:four','c3:in',y=420,size=110)
N('c3:in','c3:almost#2','cosmos',[A(M,0,'up shock@c3:days',sc=.8,y=30)],'still','full',draw=lambda c,cm,t,lt,u:bigclock(c,W*.5,H*.33,270+12*math.sin(t*10),t,30),mood='holy',hit='c3:eighteen'); G('18 DAYS','c3:eighteen','c3:almost#2',y=1260,size=120,col='#1f6a6c')
tg=T('c3:gone')-.5; LIT={37,58,91,114,140,171,203,222,247,268,290}
def ginti(c,cm,t,lt,u):
    for i in range(320):
        x=W*.5+(i%16-7.5)*60; y=430+(i//16)*46; q=ss(0,.6,t-tg-(i*37%100)/160); on=i in LIT
        if on: glow(c,x,y,46+10*math.sin(t*5+i),'#fff3a0',.85*q)
        c.save(); c.translate(x,y-(0 if on else 60*q)); c.scale(.10,.10); put(c,soldier(i),P('#ffffff',1 if on else max(0,1-1.05*q))); c.restore()
N('c3:almost#2','c4:0','lilac',[],'still','full',draw=ginti,hit='c3:gone',mood='sad')
# 4
N('c4:first','c4:sun','sun',[A('BHISHMA',-40,'stand tell@c4:rules',talk=True)],'push','full',draw=leaf1('THE RULES'),hit='c4:rules',mood='calm')
N('c4:sun','c4:empty','camp',[A('KARNA',-250,'weapon calm@c4:stop',prop='sword',sc=.9),A('FRIEND2',250,'weapon calm@c4:stop',prop='sword',face='left',sc=.9)],'pull','full',fx='dust',hit='c4:stop',mood='calm'); G('1. NO NIGHT FIGHTS','c4:goes','c4:empty',y=330,size=84)
N('c4:empty','c4:he','sky',[A('DURYO',-240,'raise_ calm@c4:not',prop='sword',sc=.92),A(M,250,'arms',face='left',sc=.86)],'push','full',hit='c4:not',mood='calm'); G('2. NO EMPTY HANDS','c4:hands','c4:he',y=330,size=84)
rx=go(E,('c4:he',-60),('c5:0',430))
N('c4:he','c5:0','mint',[A('MAN2',rx,'stand',run_=2.6,sc=.82),A('FRIEND',-330,'point calm@c4:let',prop='spear',sc=.9)],'left','full',fx='leaves dust',hit='c4:running',mood='run'); G('3. LET THEM RUN','c4:running','c5:0',y=330,size=84)
# 5
N('c5:sounds','c5:soon','pink',[A(M,0,'calm talk@c5:right',talk=True)],'push','mid',mood='gold')
tb=T('c5:breaking')
def toot(c,cm,t,lt,u):
    d=max(0,t-tb)
    for s in(-1,1):
        c.save(); x,y=cm.to(s*d*330,-600+700*d*d,-60); c.translate(x,y); c.rotate(s*d*40+(2*math.sin(t*22) if d==0 else 0)); k=cm.k(-60); c.scale(k,k); c.clipRect(S.Rect.MakeLTRB(-900 if s<0 else 0,-300,0 if s<0 else 900,300)); put(c,longleaf('THE RULES',True)); c.restore()
N('c5:soon','c6:0','lilac',[A('ASURA2',-270,'raise_',prop='sword',sc=.80),A(M,130,'up shock@c5:breaking',sc=.8)],'push','full',draw=toot,fx='dust',hit='c5:breaking',mood='war')
# 6
N('c6:so','c6:your','cave',[A(M,J(0,3),'sad',prop='spear')],'push','mid',mood='sad')
N('c6:your','c6:then','herd',[A(M,J(0,8),'weapon shock@c6:shaking',prop='spear',sc=1.15,y=-60)],'still','full',fx='dust',hit='c6:shaking',mood='dark')
N('c6:then','c6:arjuna','mint',[A(M,-60,'think point@c6:him',sc=.95)],'right','mid',fx='leaves',mood='calm')
N('c6:arjuna','c6:and','rath',[A('ARJUNA',20,'weapon',prop='bow',y=-150,sc=.95)],'rise','full',fx='rays dust',hit='c6:arjuna',mood='gold'); G('ARJUNA','c6:arjuna','c6:and',y=330,size=120,col='#2f5f9a')
N('c6:and','c7:0','dusk',[A('ARJUNA',J(0,7),'sad shock@c6:shaking#2',prop='bow')],'push','mid',fx='dust',hit='c6:too',mood='sad')
# 7
N('c7:nobody','c8:0','pink',[A(M,-150,'talk arms@c7:right',talk=True,sc=.95),A('CHILD',250,'shock',face='left',sc=1.25)],'push','full',hit='c7:part',mood='gold')
# 8
N('c8:you','c8:do','hall',[A('KINGOLD',-190,'tell up@c8:line',talk=True,sc=.92),A('CHILD',250,'pray',face='left',sc=1.3)],'push','full',mood='calm')
def shlok(c,cm,t,lt,u): verse(c,cm,['कर्मण्येवाधिकारस्ते','मा फलेषु कदाचन ।'],-960,-40,t)
N('c8:do','c8:but','cosmos',[A('KRISHNA',0,'bless',y=130,sc=.84)],'still','full',draw=shlok,mood='holy'); G('BHAGAVAD GITA 2.47','c8:do','c8:but',y=1310,size=46,col='#6a1a20')
N('c8:but','c8:not','sky',[A('KRISHNA',-170,'calm talk@c8:krishna',sc=.92),A('MAN',290,'think',face='left',sc=.8,mul=None) if 0 else A('CHILD',270,'think',face='left',sc=1.3)],'push','full',fx='halo',hit='c8:who',mood='holy'); G('TO WHO?','c8:who','c8:not',y=330,size=120,col='#1f6a6c')
N('c8:not','c8:to#3','sun',[A('KARNA',0,'fist raise_@c8:brave',prop='sword')],'rise','full',fx='rays',hit='c8:brave',mood='gold')
N('c8:to#3','c9:0','dusk',[A('ARJUNA',J(-235,6),'sad pray@c8:shaking',sc=.92),A('KRISHNA',235,'calm bless@c8:man#2',face='left',sc=.92)],'push','full',fx='dust',hit='c8:shaking',mood='sad')
# 9 the twist
N('c9:so','c9:it#2','lilac',[A(M,0,'think up@c9:never')],'push','mid',hit='c9:never',mood='holy')
N('c9:it#2','c9:and','camp',[A(M,J(-20,5),'sad',prop='spear')],'push','full',fx='dust',hit='c9:be#2',mood='sad'); G('BE SCARED…','c9:be#2','c9:and',y=330,size=110)
N('c9:and','c10:0','rath',[A('ARJUNA',20,'sad aim@c9:still',prop='bow',y=-150,sc=.95)],'rise','full',fx='rays leaves',hit='c9:still',mood='gold'); G('…DO IT ANYWAY','c9:still','c10:0',y=330,size=110,col='#2f7a4d')
# 10
tt=[T('c10:a')+.30*i for i in range(4)]
N('c10:eighteen','c10:yours','sun',[],'push','full',draw=lambda c,cm,t,lt,u:leafrow(c,cm,t,['ARJUNA','BHIMA','KRISHNA','ASHWATTHAMA'],-860,tt,230),fx='gold',hit='c10:big',mood='gold')
N('c10:yours','c10:but','sky',[A(M,0,'up sad@c10:not',sc=.86,y=20)],'push','full',draw=leaf1(''),hit='c10:not',mood='sad')
N('c10:but','c10:there','pink',[A(M,0,'sad stand@c10:like',prop='spear')],'push','mid',hit='c10:without',mood='holy')
N('c10:there','c11:0','herdclose',[A('KING',0,'weapon shock@c10:army',sc=.62,prop='sword',y=10)],'pull','full',fx='dust',hit='c10:no',mood='war')
# 11
N('c11:so','c11:do','herd',[A(M,0,'point weapon@c11:spear',sc=.95,talk=True,prop='spear')],'push','mid',fx='dust',hit='c11:elephants',mood='war')
N('c11:do','c11:or','mint',[A(M,0,'weapon raise_@c11:stay',prop='spear')],'rise','full',fx='rays',hit='c11:stay',mood='gold'); G('STAY?','c11:stay','c11:or',y=330,size=130,col='#2f7a4d')
zx=go(E,('c11:or',250),(E.D,-420))
N('c11:or',E.D+1,'herd',[A(M,zx,'stand',run_=2.8,face='left',sc=.85)],'pull','full',fx='dust leaves',hit='c11:run',mood='run'); G('OR RUN?','c11:run',E.D,y=330,size=130)
smooth(E); E.go()
