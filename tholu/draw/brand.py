"""channel picture (800x800) and banner (2560x1440, everything important inside the middle 1546x423): python brand.py OUTDIR"""
import sys,cv2; import film_long as FL; from film_long import *; import cast2; from cast2 import *
FB='Baloo2-XB.ttf'
def save(su,p,name,size,q=93):
    im=np.array(su.makeImageSnapshot().toarray(colorType=S.ColorType.kBGRA_8888_ColorType))[...,:3].copy(); im=finish(im,dict(p,grain=.8),3); return im
def over(im,f):
    a=np.dstack([im,np.full(im.shape[:2],255,np.uint8)]).copy(order='C'); s_=S.Surface(a,colorType=S.ColorType.kBGRA_8888_ColorType); f(s_.getCanvas()); return a[...,:3]
def picture(o):
    n=1200; su=S.Surface.MakeRasterN32Premul(n,n); c=su.getCanvas(); cam=Cam(n,n,0,-430,0,1.75,0); backdrop(c,cam,sky(('#0c1440','#1c2a72','#3a3f9a'),'#8fb0ff',seed=15)); x,y=cam.to(0,-430,0); glow(c,x,y,760,'#ffb45a',.55); cam.push(c,0); c.translate(0,-440); put(c,disc(262)); c.restore()
    p={**Actor.BASE,'ua1':20,'fa1':30,'ua2':-12,'fa2':18,'mood':1.7,'head':0,'look':(.4,0),'eye':.95,'t':1.}; shot_actor(c,cam,0,KRISHNA,-6,-26,1.,rim=('#fff0c8',1.,.2,-1),sh=.45,p=p)
    cv2.imwrite(o+'/channel_picture.jpg',cv2.resize(save(su,dict(bloom=.6,exp=1.08,con=.28,vig=(.5,.45,.95,.55,'#05081c')),'',0),(800,800),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,94])
def banner_(o):
    BW,BH=2560,1440; su=S.Surface.MakeRasterN32Premul(BW,BH); c=su.getCanvas(); cam=Cam(BW,BH,0,-330,0,.62,0); backdrop(c,cam,sky(SK_N,seed=5)); lstars(c,cam,3.,260,9); mx,my=cam.to(0,-900,1900); glow(c,mx,my,520,'#b9c8ff',.4)
    plane(c,cam,1500,0,G0-120,lhills(1,'#2f3270','#1c1f4c'),2.4,paint=haze('#3a3f8a',.28)); cam.push(c,0); leather(c,rrect(-3200,G0-250,3200,G0+2400,4),'#1b1d4a',6,dot=(18,34,4)); c.restore()
    for nm,x,kw,fl in(('HANUMAN',-1520,dict(ua1=42,fa1=92,ua2=40,fa2=92,hand1='palm',hand2='palm',head=6),1),('KRISHNA',-1010,dict(ua1=62,fa1=60,hand1='palm',mood=1.6),1),('KINGOLD',1010,dict(ua1=48,fa1=92,hand1='palm',ua2=42,fa2=92,hand2='palm',head=6,eye=.7),-1),('SHIVA',1530,dict(ua1=54,fa1=30),-1)):
        p={**Actor.BASE,**kw,'t':1.,'flip':fl}; 
        if nm=='SHIVA': hold(p,1,sp_trishul(),.86)
        if nm=='KRISHNA': halo(c,cam,1.,x,-660,270,120,'#ffe0a0',1.)
        shot_actor(c,cam,0,getattr(cast2,nm),x,G0-250-292+16,.92,rim=('#ffe6c0',1.,.3*fl,-1),mul=(.92,.92,1.04),sh=.4,p=p)
    im=save(su,dict(bloom=.7,exp=1.06,con=.24,warm=-.05,vig=(.5,.5,.98,.55,'#04061a')),'',0)
    def T(c): text(c,'BhagavadGita Chronicles',BW/2,680,'YatraOne-Regular.ttf',74,'#ffd86a',9,'#0a0618'); text(c,'हर रात एक कहानी, जो मन हल्का कर दे',BW/2,764,FB,50,'#ffffff',7,'#0a0618'); text(c,'Kahani: roz 7:30 PM   |   Gita suno, so jao: Wed + Sun 9 PM',BW/2,834,FB,34,'#bfe0ff',6,'#0a0618')
    cv2.imwrite(o+'/channel_banner.jpg',over(im,T),[cv2.IMWRITE_JPEG_QUALITY,92])
if __name__=='__main__': picture(sys.argv[1]); banner_(sys.argv[1]); print('ok')
