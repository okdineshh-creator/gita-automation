"""Smallest working scene. Run inside an episode folder: ../.v/bin/python ../hello_scene.py -> /tmp/hello.png. Copy the class into film.py and add it to SCENES."""
import sys,os; sys.path[:0]=[os.getcwd(),os.path.join(os.path.dirname(os.path.abspath(__file__)),'moon'),os.path.join(os.path.dirname(os.path.abspath(__file__)),'engine')]
import film as F; from film import *
class S_Hello:
    t0,t1=0.,3.                                            # seconds on the film timeline
    def build(s):                                          # runs once: world, set, props, character, lights
        fog('#20264e',.045,3.,(.1,1,.12),'#a8566a',5.,0,9.); world('#0a0e24',.6)
        backdrop(sky(1000,900,[(0,'#080c26'),(.45,'#3a2a6a'),(.72,'#c05a60'),(.82,'#ff9a58'),(1,'#3a2450')],7,.7,'#141a40',[(.5,.70,.28,'#ffb070',.6)],1.,120),1.,120,z=20)
        gridmesh(120,120,lambda u,v:np.stack([(u-.5)*60,-6+v*70,.35*np.sin((u-.5)*9)*np.cos(v*7)],-1),toon('#4a3a5e','#0c1026',(0,1,.35),.6,-.1,.9,.6,.5))
        s.moon=moonball(5,V((6,60,22)),toon('#fff1cc','#4a3a6a',(-.6,-.4,.5),1.,-.4,.9,.3,.34,mid='#dba878',fg=False),3); s.p=box((.30,.22,.05),paper(2.4,stripes=120),(.55,.35,.36),(0,0,.3),.004); s.l=point((.5,.3,.7),14,'#ffb45a',.1)
        s.b=Boy(L=(.3,1,.4),rs=2.4,rim='#ffc88a'); s.key=sun((.2,-1,-.3),1.2,'#ff9a62',1.); s.dust=motes(60,(-2,-1.5,0),(2,4,2.4),.006,glow('#ffc98a',2.6),2)
    def update(s,t):                                       # called for every frame
        drift(s.dust,t,(0,0,.05),.1); p=act(t,[(0,1,P()),(1.,.5,P(AWE)),(2.,.4,UP,back)]); p['loc']=(0,0,.05); p['rz']=math.pi-.4; s.b.pose(t=t,**p)      # rz=pi: seen from behind
    def cam(s,t): u=ss(seg(t,0,3)); return dict(loc=V((lerp(.9,.2,u),lerp(-5.5,-4.2,u),1.2))+hand(t,.5),tgt=V((.2,2,1.4)),lens=35,f=2.8,focus=(0,0,1.))
    def post(s,t,cam): return dict(ray=dict(c=persp(cam,(6,60,22))[:2],st=.3,th=.6,L=.5),exp=1.08,bl=.5,th=1.05,line=.12)
if __name__=='__main__':
    import cv2; F.SCENES[:]=[S_Hello]; cv2.imwrite('/tmp/hello.png',np.hstack([F.render(t,360,640,8)[...,::-1] for t in (.5,1.8,2.6)]))
