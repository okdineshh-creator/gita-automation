"""thumbnails for the sleep video, 1280x720: python thumb.py OUTDIR"""
import sys,cv2; from film_long import *
FB='Baloo2-XB.ttf'
def big(c,s,x,y,z,col,st='#0a0618',w=None):
    if w: z=int(min(z,z*w/max(1,width(s,FB,z))))
    for d,a in((26,.55),(14,.6)): text(c,s,x+4,y+8,FB,z,st,d,st,align=0,a=a)
    text(c,s,x,y,FB,z,col,15,st,align=0)
def shot_(fn,name,out,post):
    su=S.Surface.MakeRasterN32Premul(W,H); c=su.getCanvas(); c.clear(rgb('#000000')); p=fn(c); p['grain']=1.2; im=np.array(su.makeImageSnapshot().toarray(colorType=S.ColorType.kBGRA_8888_ColorType))[...,:3].copy(); im=finish(im,p,7)
    a=np.dstack([im,np.full((H,W),255,np.uint8)]).copy(order='C'); so=S.Surface(a,colorType=S.ColorType.kBGRA_8888_ColorType); post(so.getCanvas()); cv2.imwrite(f'{out}/{name}',cv2.resize(a[...,:3],(1280,720),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,93]); print(name)
def A1(c):
    cam=Cam(W,H); c.save(); c.translate(W,H); c.scale(1.34,1.34); c.translate(-W*.862,-H*.90); p=SC['cave'](c,cam,7.) or {}; c.restore(); return dict(p,exp=1.22,con=.30,vig=(.62,.5,.9,.62,'#04061a'))
def T1(c): big(c,'नींद नहीं',70,330,250,'#ffffff'); big(c,'आ रही?',70,590,290,'#ffd23c'); text(c,'गीता सुनो, सो जाओ',84,1010,FB,120,'#cfe8ff',13,'#0a0618',align=0); c.drawPath(cut(circ(960,170,62),circ(990,148,54)),P('#fff3c8')) if 0 else None
def A2(c):
    cam=Cam(W,H,20,-150,0,.80,0); t=5.; lcave(c,cam,t,0,1.); x,y=cam.to(-520,-420,200); glow(c,x,y,1250,'#ffb45a',.50); halo(c,cam,t,-520,-435,270,200,'#ffe0a0',1.); p=calm(dict({**Actor.BASE,'ua1':58,'fa1':50,'hand1':'palm','ua2':-14,'fa2':22,'mood':1.6,'head':4,'look':(.8,.5),'eye':.9,'wind':-.10}),t,2); shot_actor(c,cam,0,KRISHNA,-520,-30,1.02,rim=('#fff0c8',1.,.2,-1),sh=.4,p=p); lbed(c,cam,t); lmotes(c,t,60,5,'#ffe0b0',.7); return dict(bloom=.9,exp=1.16,con=.30,warm=.02,vig=(.45,.46,.95,.66,'#05061a'))
def T2(c): text(c,'वो सोता रहा...',890,200,FB,140,'#ffffff',14,'#0a0618',align=0); big(c,'कृष्ण ख़ुद आए',880,400,240,'#ffd23c',w=985); big(c,'आ गए',1130,560,190,'#ffd23c') if 0 else None
if __name__=='__main__': o=sys.argv[1]; shot_(A1,'thumbnail_A.jpg',o,T1); shot_(A2,'thumbnail_B.jpg',o,T2)
