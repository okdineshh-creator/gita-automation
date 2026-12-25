import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../../draw')
from extra import *
E=Episode(__file__); E.FPS=60; T,G=E.t,E.tag; M='MODERN'; Z=lambda *a,**k: scene(E,*a,**k); up=lambda a,d=1.2:(lambda t:ss(T(a),T(a)+d,t))
GOLD_,ROSE,BLUE_,WHITE_='#ffb45a','#ff8a6a','#7fa8ff','#ffe0a0'
# 1 asleep at home, then a dawn that is not home
E.use(50,'c1:what','c1:in',mood='night')
_a,_b,_f=E.SHOTS[-1]
def bed(c,cm,t,lt,u):
    p=_f(c,cm,t,lt,u); glow(c,480,560,620+30*math.sin(t*1.5),'#8fb0ff',.38); glow(c,480,560,260,'#fff4d0',.30); motes(c,W,H,t*.5,30,3); return p
E.SHOTS[-1]=(_a,_b,bed)
Z('c1:in','c2:no','war',[A(M,0,'kneel lost@c1:mahabharata',sc=.92,wow='c1:mahabharata')],cam=((0,-120,1.30),(0,-240,1.0)),gl=(0,-420,GOLD_,1.2),mood='holy')
# 2 nothing you know
Z('c2:no','c2:just','dusk',[A(M,-20,'lost scared@c2:road')],cam=((-60,-430,1.45),(60,-430,1.55)),gl=(60,-520,ROSE,1.),mood='sad')
Z('c2:just','c3:you','herd',[A(M,-330,'wonder scared@c2:war',sc=.66,tremble=2)],cam=((0,-120,1.25),(0,-260,.90)),gl=(0,-420,GOLD_,1.1),fx='dust embers',mood='war')
# 3 someone sees you
Z('c3:you','c4:an','dusk',[A(M,-300,'lost',sc=.88,tremble=2,wow='c3:you'),A('OLD',285,'call stern@c3:hands',face='left',sc=.96,walk=(T('c3:you')-.4,T('c3:standing')+.6,620),says='O')],cam=((-40,-250,1.0),(10,-290,1.08)),gl=(120,-460,GOLD_,1.),mood='calm')
Z('c4:an','c4:what','dusk',[A('OLD',30,'stern',face='left')],cam=((30,-440,1.50),(0,-480,1.72)),gl=(0,-520,ROSE,1.1),mood='dark')
Z('c4:what','c5:i','dusk',[A(M,-20,'scared',tremble=2.5,sweat=up('c4:do'),wow='c4:say')],cam=((0,-460,1.58),(10,-490,1.78)),gl=(0,-520,BLUE_,.75),mood='dark')
# 4 you answer
Z('c5:i','c6:lost','dusk',[A(M,-250,'scared lost@c5:lost',sc=.92,tremble=2.5,sweat=.9,says='Y'),A('OLD',290,'stern kind@c5:lost',face='left',sc=.96)],cam=((-20,-340,1.06),(-40,-350,1.12)),gl=(-160,-460,BLUE_,.75),mood='sad')
Z('c6:lost','c7:he','dusk',[A(M,-305,'lost wonder@c6:everyone',sc=.88),A('OLD',265,'chuckle kind@c6:everyone offer@c6:take',face='left',sc=.96,says='O',prop='spear')],cam=((40,-320,1.08),(0,-290,1.0)),gl=(80,-460,GOLD_,1.15),mood='calm')
# 5 the weight
Z('c7:he','c8:but','war',[A(M,-60,'holdup down@c7:heavy holdup@c7:your',prop='spear',tremble=lambda t:1+4*ss(T('c7:hands'),T('c7:shaking'),t),sweat=up('c7:shaking'))],cam=(('c7:he',(0,-260,1.02)),('c7:heavy',(0,-330,1.16)),('c8:but',(20,-430,1.40))),gl=(0,-440,GOLD_,1.),mood='sad')
Z('c8:but','c9:scared','dusk',[A(M,-20,'scared down@c8:scared',tremble=4,sweat=1.,says='Y')],cam=((0,-450,1.55),(0,-480,1.70)),gl=(0,-520,BLUE_,.75),mood='sad')
Z('c9:scared','c10:across','dusk',[A(M,-330,'down wonder@c9:here',sc=.88,prop='spear',tremble=2),A('OLD',290,'kind call@c9:show',face='left',sc=.96,says='O')],cam=((40,-320,1.04),(0,-310,1.0)),gl=(100,-460,GOLD_,1.1),mood='calm')
# 6 the best there is
Z('c10:across','c11:he','rath',[A('ARJUNA',20,'brave',prop='bow',y=-150,sc=.92)],cam=(('c10:across',(0,-190,.80)),('c10:arjuna',(0,-330,1.02)),('c11:he',(20,-420,1.22))),gl=(20,-480,'#ffd060',1.5),fx='dust leaves',mood='gold'); G('ARJUNA','c10:arjuna','c11:he',y=300,size=110,col='#2f5f9a')
Z('c11:he','c12:look','dusk',[A(M,-250,'wonder',sc=.94,says='Y',prop='spear'),A('OLD',330,'stern',face='left',sc=.96)],cam=((-60,-380,1.18),(-90,-400,1.28)),gl=(-60,-480,GOLD_,1.),mood='calm')
Z('c12:look','c13:they','dusk',[A('OLD',20,'stern down@c12:hands',face='left',says='O')],cam=((10,-460,1.58),(0,-490,1.78)),gl=(0,-520,ROSE,1.),mood='dark')
# 7 his hands
bx=T('c13:slips')
def bow_falls(c,cm,t,lt,u):
    d=t-bx
    if d>0: k=min(d,.95); y=lerp(-300,G0-20,min(1,(k/.95)**2)); plane(c,cm,-30,250+60*k,y,sp_bow(),1.0,10+72*min(1,k/.95))
Z('c13:they','c13:just','rath',[A('ARJUNA',10,'brave holdup@c13:shaking',prop='bow',y=-150,sc=.95,tremble=lambda t:2+3.5*ss(T('c13:shaking')-.3,T('c13:shaking')+.3,t),sweat=up('c13:shaking'))],cam=((60,-460,1.45),(60,-480,1.58)),gl=(20,-500,ROSE,1.1),mood='sad')
Z('c13:just','c13:and','dusk',[A(M,-10,'wonder down@c13:yours',wow='c13:just')],cam=((0,-440,1.45),(0,-470,1.55)),gl=(0,-520,GOLD_,1.),mood='sad')
Z('c13:and','c14:my','rath',[A('ARJUNA',10,'holdup down@c13:slips',prop='bow',drop='c13:slips',y=-150,sc=.95,tremble=5,sweat=1.)],cam=(('c13:and',(60,-400,1.24)),('c13:slips',(60,-330,1.08)),('c14:my',(40,-300,1.04))),gl=(20,-500,ROSE,1.1),draw=bow_falls,mood='sad')
Z('c14:my','c15:and','dusk',[A('ARJUNA',-20,'down scared@c14:mouth sad@c14:do',tremble=4,sweat=.8,tear=up('c14:mouth'),says='A')],cam=((0,-440,1.46),(10,-480,1.68)),gl=(0,-520,BLUE_,1.),mood='sad')
# 8 the driver turns round
Z('c15:and','c16:your','rath',[A('ARJUNA',-215,'sad',y=-150,sc=.80,tremble=2.5,tear=.8),A('KRISHNA',210,'calm serene@c15:around',y=-150,sc=.82,turn='c15:around',face='left')],cam=((30,-300,1.02),(110,-380,1.22)),gl=(200,-460,'#ffd870',1.5),fx='dust leaves',mood='holy')
def shlok(c,cm,t,lt,u):
    k=ss(T('c16:never')-.2,T('c16:never')+.8,t)
    if k>.01: verse(c,cm,['कर्मण्येवाधिकारस्ते','मा फलेषु कदाचन ।'],-960-60*(1-k),-40,t)
Z('c16:your','c16:result+1.5','cosmos',[A('KRISHNA',0,'serene bless@c16:never',y=70,sc=.94,says='K')],cam=(('c16:your',(0,-360,1.26)),('c16:never',(0,-300,1.0)),('c16:result+1.5',(0,-300,1.03))),gl=(0,-330,'#ffd870',.9),draw=shlok,mood='holy'); G('BHAGAVAD GITA 2.47','c16:never','c16:result+1.3',y=530,size=46,col='#6a1a20')
Z('c16:result+1.5','c17:you','dusk',[A('ARJUNA',-10,'sad calm@c16:result+2.4',wow='c16:result+1.3',tear=.9)],cam=((0,-440,1.42),(0,-470,1.52)),gl=(0,-500,'#ffd870',1.3),mood='holy')
# 9 who it was for
Z('c17:you','c17:but','sabha',[A('KINGOLD',-235,'kind',sc=.92),A('CHILD',240,'wonder',face='left',sc=1.3)],cam=((0,-260,1.06),(0,-290,1.14)),gl=(0,-420,GOLD_,1.),mood='calm')
Z('c17:but','c17:it#2','gold',[A('KARNA',0,'brave',prop='sword')],cam=((-30,-300,1.10),(20,-340,1.20)),gl=(0,-440,WHITE_,.8),mood='gold')
Z('c17:it#2','c18:so','dusk',[A('ARJUNA',-260,'kneel',sc=.88,tremble=3,tear=.9),A('KRISHNA',260,'serene',face='left',sc=.92)],cam=((0,-260,1.0),(-20,-300,1.12)),gl=(120,-450,'#ffd870',1.3),fx='dust leaves',mood='holy')
# 10 your turn
Z('c18:so','c19:you','dusk',[A(M,-330,'down wonder@c18:will',sc=.88,prop='spear',tremble=1.5,wow='c18:run'),A('OLD',290,'kind stern@c18:will',face='left',sc=.96,says='O')],cam=((0,-320,1.0),(0,-340,1.07)),gl=(120,-470,GOLD_,1.),mood='calm')
Z('c19:you','c20:i\'m','herdclose',[A(M,-300,'wonder holdup@c19:spear down@c19:hands',prop='spear',sc=.72,y=10,tremble=lambda t:1.5+3*ss(T('c19:hands'),T('c19:shaking'),t),sweat=1.)],cam=(('c19:you',(0,-280,1.0)),('c19:elephants',(30,-300,1.06)),('c19:spear',(-190,-280,1.50)),("c20:i'm",(-200,-270,1.72))),gl=(-100,-420,ROSE,.8),fx='dust embers',mood='war')
Z("c20:i'm",'c21:and','war',[A(M,-20,'scared down@c20:but brave@c20:stay',prop='spear',tremble=lambda t:3.5*(1-ss(T('c20:but'),T('c20:stay'),t)),sweat=lambda t:1-ss(T('c20:but'),T('c20:stay'),t),says='Y')],cam=(("c20:i'm",(0,-450,1.55)),('c20:but',(0,-460,1.60)),('c20:stay',(0,-330,1.12)),('c21:and',(0,-300,1.04))),gl=(0,-460,'#ffd060',1.5),fx='dust embers',mood='gold')
Z('c21:and',E.D+1,'war',[A(M,-270,'brave wonder@c21:you',prop='spear',sc=.86),A('OLD',280,'stern kind@c21:what',face='left',sc=.90,wow='c21:and')],cam=((0,-310,1.06),(0,-240,.92)),gl=(0,-460,GOLD_,1.4),fx='dust leaves',mood='holy')
soft_cuts(E); E.go()
