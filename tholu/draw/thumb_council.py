"""THE THUMBNAIL FROM THE COUNCIL (25 Dec 2026): a man asleep, Krishna watching over him, one moon, four words.
python thumb_council.py OUT.png moon=A|B|C words=listen|close|just key=value ..."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from thumb_kit import *
import cast2, cast as CC
_mk1=CC.make; CC.make=lambda x0,y0,x1,y1,k,fn:_mk1(x0-80,y0-120,x1+80,y1+20,k,fn)  # bigger sprite boxes: the feather tips were cut flat
from cast import brow,mouth,tache,HEADS,earring
O=dict(moon='B',font='Anton-Regular.ttf',skin='#4d95de',words='listen',pil='#a82a28',bl='#5e1226',th=56.,hs=3.1,ks=2.0,king='kingyoung',kx=3455,ky=1640,x=2600,y=1400,kskin='#d29a60',mx=2960,my=850,mr=790,city=0.,ua=15.,fa=34.,mo=1.,px=3060,py=1730,ps=2.42,pl='#e0685a')
for a in sys.argv[2:]: k,v=a.split('=',1); O[k]=type(O[k])(v)
HEADS['krishna'].update(skin=O['skin'],blush='#a9d2ff'); KRISHNA.skin=O['skin']; KRISHNA.sash=('#f5b41e','#fff0b0'); KRISHNA.torso='sash'; KRISHNA.tcloth='#f7b51c'
def skinear(c,skin,dark,r=25,cols=(GOLD,RED,GOLD)):
    e=sp([(-34,-140),(-14,-152),(2,-132),(-6,-104),(-22,-92),(-34,-112)]); leather(c,e,mix(skin,dark,.12),4,shade=.30,tex=.7); c.drawPath(sp([(-24,-136),(-10,-134),(-16,-112)],False),P(INK,.8,3)); earring(c,-18,-74,r,cols)
def kcrown(c): CC.crown_krishna(c); skinear(c,O['skin'],'#0b2a66',26,(GOLD,VERM,GOLD))
HEADS['krishna']['crown']=kcrown
def garland(c,p,w):
    q=sp([(-60*w,-312),(-70,-200),(-46,-60),(0,14),(46,-60),(70,-200),(60*w,-318)],False); c.drawPath(q,P('#1d5a30',1,9))
    for i,(x,y,a) in enumerate(along(q,31)):
        col=('#f3a7b5','#fff0d6','#e2557b')[i%3]
        for k in range(6): r=math.radians(a+k*60); c.drawCircle(x+math.cos(r)*8,y+math.sin(r)*8,7.2,P(col)); c.drawCircle(x+math.cos(r)*8,y+math.sin(r)*8,7.2,P(INK,.9,1.8))
        c.drawCircle(x,y,5.2,P(GOLD)); c.drawCircle(x,y,2,P(HOLE))
KRISHNA.vana=garland
def goldband(c):
    """a low crown that stays on in bed: gold points, red stones, a row of pearls on the brow"""
    q=sp([(108,-184),(118,-214),(104,-262,1),(74,-232),(58,-240),(34,-304,1),(6,-246),(-14,-246),(-46,-296,1),(-62,-228),(-76,-214),(-120,-236,1),(-112,-186),(-92,-144),(-56,-186),(0,-206),(60,-204)]); leather(c,q,'#ffc62e',4.8,shade=.22,light='#fff3b8',tex=.5,deco=lambda c:c.drawPath(sp([(116,-206),(62,-226),(0,-229),(-60,-208),(-104,-166)],False),P('#c02a20',1,11)))
    for x,y,r in((74,-222,17),(30,-250,15),(0,-228,14),(-44,-246,14),(-60,-204,13),(-100,-200,11)): rosette(c,x,y,r,(HOLE,RED,GOLD),9)
    [(c.drawCircle(x,y,7.6,P(HOLE)),c.drawCircle(x,y,7.6,P(INK,1,2))) for x,y,_ in along(sp([(106,-188),(60,-206),(0,-208),(-56,-188),(-90,-148)],False),17)]
    skinear(c,O['kskin'],'#5a2408')
HEADS['kingbed']=dict(cap=1,skin=O['kskin'],crown=goldband,beard='#f8f3e8',hc='#efe7d8',blush='#c06a35',hl=1.25,curl=False)
HEADS['kingyoung']=dict(cap=1,skin=O['kskin'],crown=goldband,hc='#1a0d0b',blush='#c06a35',hl=1.15,curl=False)
def calmeye(c,x,y,s,w=10,lash=4,dip=22,col=None):
    """a sleeping eye the simple way: soft lid, one curve that dips a little, short lashes on the outer half"""
    with at(c,x,y,0,s):
        A=((-46,-6),(-24,dip),(26,dip+2),(50,-5))
        if col: q=S.Path(); q.moveTo(*A[0]); q.cubicTo(-22,-30,28,-31,*A[3]); q.cubicTo(*A[2],*A[1],*A[0]); q.close(); c.drawPath(q,P(col,.30)); q=S.Path(); q.moveTo(-38,-13); q.cubicTo(-20,-30,24,-31,43,-12); c.drawPath(q,P(INK,.50,3.4))
        q=S.Path(); q.moveTo(-54,-9); q.lineTo(*A[0]); q.cubicTo(*A[1],*A[2],*A[3]); c.drawPath(q,P(INK,1,w))
        for i in range(lash):
            t=.10+.52*i/(lash-1); B=lambda j:(1-t)**3*A[0][j]+3*(1-t)**2*t*A[1][j]+3*(1-t)*t*t*A[2][j]+t**3*A[3][j]; dx=(t-.62)*17; c.drawLine(B(0),B(1),B(0)+dx,B(1)+12,P(INK,1,4))
def shut(c,x,y,s,col,w=11,lash=5):
    """a sleeping eye: soft lid and one thick curve that dips in the middle"""
    with at(c,x,y,0,s):
        q=S.Path(); q.moveTo(-46,-6); q.cubicTo(-28,-40,30,-42,50,-4); q.cubicTo(28,32,-26,30,-46,-6); q.close(); c.drawPath(q,P(col)); q=S.Path(); q.moveTo(-46,-6); q.cubicTo(-28,-40,30,-42,50,-4); c.drawPath(q,P(INK,.6,3.6))
        A=((-54,-10),(-28,30),(28,32),(56,-8)); q=S.Path(); q.moveTo(*A[0]); q.cubicTo(*A[1],*A[2],*A[3]); c.drawPath(q,P(INK,1,w))
        for i in range(lash):
            t=.16+.68*i/(lash-1); B=lambda j:(1-t)**3*A[0][j]+3*(1-t)**2*t*A[1][j]+3*(1-t)*t*t*A[2][j]+t**3*A[3][j]; dx=(t-.5)*15; c.drawLine(B(0),B(1),B(0)+dx,B(1)+17,P(INK,1,5))
def kface(c,p):
    calmeye(c,48,-137,1.0,9,4,20,'#0b2a66'); brow(c,50,-172,.94,-2,1.,INK); mouth(c,88,-78,.98,0,p['mood'],'#b8323a')
KRISHNA.face=kface
def king(q,x,y,s,rot):
    old=O['king']!='kingyoung'
    with at(q,x,y,rot,-s,s):
        put(q,cast2.sp_head(O['king'])); calmeye(q,50,-135,.93,10.5,4,22,'#5a2408'); brow(q,50,-184,1.,-4,1.15,'#f2eadb' if old else INK); mouth(q,88,-78,.98,0,1.4,'#a04030')
        if O['mo'] and not old: m=sp([(114,-103,1),(92,-111),(64,-104),(38,-86),(16,-92,1),(34,-70),(66,-76),(98,-90)]); q.drawPath(m,P('#1c0e0a')); q.drawPath(m,P(INK,1,2.5))
        if old: tache(q,86,-97,.95,.35,1.35,'#f8f3e8',-1.5)
def bigmoon(c,x,y,r):
    [glow(c,x,y,r*k,col,a) for k,a,col in((2.5,.34,'#9db8ff'),(1.55,.60,'#fff0c4'))]; g=rng('cr',8); leather(c,circ(x,y,r),'#f7f0da',7,shade=.12,light='#ffffff',tex=.5,deco=lambda c:[c.drawCircle(x+a*r,y+b*r,s*r,P('#d6c79c',.42,blur=r*.012)) for a,b,s in((-.34,-.40,.20),(.36,.30,.24),(-.22,.52,.13),(.50,-.42,.11),(-.62,.10,.10),(.08,-.72,.08),(.14,.74,.09))])
    n=int(r*tau/64); [c.drawCircle(x+math.cos(tau*i/n)*r*.945,y+math.sin(tau*i/n)*r*.945,7.5,P('#b89a5c',.55)) for i in range(n)]
def night(c,cols=('#050a2a','#0a1846','#10296a','#163a86')):
    c.drawPaint(P(shader=lin((0,0),(0,H4),list(cols)))); g=rng('st',11)
    for i in range(64):
        x,y,r,a=g.random(4); x*=W4; y*=1560; z=2.2+4.6*r**3; c.drawCircle(x,y,z*4.5,P('#a9c2ff',.20+.2*a,blur=z*2.4)); c.drawCircle(x,y,z,P('#fff8e2',.5+.5*a))
    for x,y,z in((1330,150,30),(2300,120,24),(3700,110,26),(150,1330,26),(1120,1420,20),(1890,1420,24)):
        c.drawCircle(x,y,z*1.5,P('#bcd0ff',.35,blur=z*.8)); c.drawPath(sp([(x,y-z,1),(x+z*.16,y-z*.16),(x+z,y,1),(x+z*.16,y+z*.16),(x,y+z,1),(x-z*.16,y+z*.16),(x-z,y,1),(x-z*.16,y-z*.16)],k=.15),P('#fffbe8'))
def blanket(c,pts,col,edge='#f2b233'):
    q=sp(pts); b=q.getBounds()
    def d(c):
        for i,x in enumerate(range(int(b.left())-60,int(b.right())+60,230)): c.drawPath(sp([(x-90,b.top()-20),(x+30,b.centerY()),(x-40,b.bottom()+20)],False),P(INK,.30,13))
        for j,y in enumerate(range(int(b.top())+150,int(b.bottom())+40,190)): [rosette(c,x+(j%2)*150,y,24,('#d9822a','#ffe08a'),8,holes=False) for x in range(int(b.left())-300,int(b.right())+300,300)]
    leather(c,q,col,12,deco=d,light='#a8324a'); e=inset(q,30); c.drawPath(e,P(edge,1,44)); [hole(c,x,y,7.5,False,'#7a1420') for x,y,_ in along(e,46)]; c.drawPath(q,P(INK,1,12))
Y=('#ffe867','#ffb81c'); WH=('#ffffff','#f3ecd8')
WD=dict(ages=(('THE KING',150,520,480,WH),('WHO SLEPT',150,985,455,WH),('FOR AGES',150,1470,490,Y)),listen=(('JUST LISTEN',150,600,434,WH),('& SLEEP',150,1210,655,Y)),
 close=(('JUST CLOSE',150,470,370,WH),('YOUR EYES',150,850,410,WH),('& SLEEP',150,1330,545,Y)),
 just=(('JUST',150,500,430,WH),('LISTEN',150,935,470,WH),('& SLEEP',150,1430,515,Y)))
def bed(c,x0,y,col='#3b0d1e',edge='#f2b233'):
    leather(c,rrect(x0,y,W4+200,H4+200,60),col,11,light='#7a2038'); c.drawLine(x0+40,y+44,W4+200,y+44,P(edge,1,18)); [hole(c,x,y+44,6,False,'#7a1420') for x in range(x0+60,W4+60,46)]
def scene(c):
    night(c)
    if O['city']: palace(c,1050,1480,.62,.62,'#0d1f5c')
    kx,ky,ks=O['kx'],O['ky'],O['ks']; hx,hy=kx-104*ks,ky-442*ks
    if O['moon']=='A': bigmoon(c,hx+40,hy-30,540)
    elif O['moon']=='B': bigmoon(c,O['mx'],O['my'],O['mr'])
    else: bigmoon(c,3570,300,205)
    lit(c,layer(lambda q:KRISHNA.draw(q,kx,ky,0,ks,**{**Actor.BASE,'ua1':O['ua'],'fa1':O['fa'],'hand1':'open','ua2':-8,'fa2':16,'mood':1.5,'head':17,'lean':7,'wind':-.10,'flip':-1,'t':T0,'legs':False})),(('#fff0bf',1.,0,0,9),),(0,26,30,.45))
    k=O['hs']; th=math.radians(O['th']); ox,oy=-10*k,-130*k; nx=O['x']-(ox*math.cos(th)-oy*math.sin(th)); ny=O['y']-(ox*math.sin(th)+oy*math.cos(th))
    def B(q):
        bed(q,2300,2010); bigpillow(q,O['px'],O['py'],O['ps'],-4,O['pil'],'#ffe08a',O['pl']); king(q,nx,ny,k,O['th'])
        blanket(q,[(nx+330,2330),(nx+300,2120),(nx+200,1905),(nx+30,1738),(nx-300,1640),(1480,1592),(1020,1640),(620,1692),(380,1640),(210,1600),(40,1664),(-130,1800),(-180,2330)],O['bl'])
    lit(c,layer(B),(('#ffe2a8',.9,5,-9,3),),(0,30,40,.55))
if __name__=='__main__': render(sys.argv[1],scene,WD[O['words']],O['font'],wout=34,wcol='#071036',con=.30,sat=1.10,vig=.30,exp=1.04,bloom=.30)
