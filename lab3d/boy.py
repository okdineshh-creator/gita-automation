"""The boy: an ordinary kid sculpted in the channel's silhouette style (topknot, big glowing eyes, gold outline)."""
from look import *; from sculpt import *
SKIN='#24110f'; CLOTH='#131735'; HAIR='#0a070c'
def ik(a,b,l1,l2,hint):
    a,b,hint=V(a),V(b),V(hint); d=b-a; L=clamp(d.length,abs(l1-l2)+1e-4,(l1+l2)*.9995); u=d.normalized() if d.length>1e-6 else V((0,0,-1)); b=a+u*L
    c=(l1*l1+L*L-l2*l2)/(2*l1*L); h=(hint-u*hint.dot(u)); h=h.normalized() if h.length>1e-6 else V((0,1,0)); return a+u*l1*c+h*l1*math.sqrt(max(0,1-c*c)),b
def frame(z,xh):
    z=V(z).normalized(); x=V(xh); x=(x-z*x.dot(z)); x=x.normalized() if x.length>1e-6 else V((1,0,0)); y=z.cross(x); return Matrix((x,y,z)).transposed()
class Boy:
    def __init__(s,res=1.,rim='#ffc76e',rs=2.6,L=(.4,.7,.5),rp=5.,rim2=None,rs2=0.,L2=(-1,0,.2),scarf='#c8401c',base=SKIN,cloth=CLOTH,eye=.95,amb=.22,hs=.74,fog=True,scarf_glow=.22,step=.0115,hstep=.0042):
        k=dict(rim=rim,rp=rp,L=L,amb=amb,rim2=rim2,rs2=rs2,L2=L2,fog=fog); s.k=k; s.hs=hs; s.root=empty(); s.hd=empty((0,0,0),s.root); s.hd.rotation_mode='QUATERNION'; s.step=step/res; s.hstep=hstep/res; s.cache={}
        me=lambda m:(lambda d:(d.materials.append(m),d)[1])(bpy.data.meshes.new('b'))
        s.mskin=ink(base,rs=rs,idv=.30,rough=.42,**k); s.mhair=ink(HAIR,rs=rs*1.05,idv=.45,rough=.35,**k); s.mcloth=ink(cloth,rs=rs*.9,idv=.60,rough=.8,sheen=.4,bump=.25,**k); s.mscarf=ink(scarf,rs=rs*.7,idv=.80,rough=.75,sheen=.5,bump=.3,**k)
        s.skin=obj(me(s.mskin),parent=s.root); s.clothes=obj(me(s.mcloth),parent=s.root); s.ring=obj(me(s.mscarf),parent=s.root); s.tail=obj(me(s.mhair),parent=s.root); s.scarf=obj(me(s.mscarf),parent=s.root)
        s.face=obj(None,parent=s.hd,name='face') if False else None; s.heads={}; s.hairs={}
        s.fo=obj(me(s.mskin),parent=s.hd); s.ho=obj(me(s.mhair),parent=s.hd)
        w=glow('#fff3dc',eye,.95); d=ink('#050308',rim='#ffb648',rs=.0,idv=.9,rough=.15,fog=False); gd=glow('#d9831c',.42,.9); hl=glow('#ffffff',7.,.0); s.eyes=[]
        for i in (-1,1):
            e=empty((i*.066,-.106,.008),s.hd); e.rotation_mode='QUATERNION'; ball(.0555,w,sc=1,sub=4,parent=e); r=empty((0,0,0),e); r.rotation_mode='QUATERNION'
            ball(.0300,gd,(0,-.0468,0),(1,.40,1.),3,r); ball(.0258,d,(0,-.0492,0),(1,.42,1.),3,r); g=ball(.0078,hl,(.009,-.0588,.011),1,2,r); ball(.0036,hl,(-.009,-.0588,-.009),1,2,r); s.eyes.append((e,r,g))
        ln=glow('#d8a868',.30,.0); s.brows=[tube([(0,0,0)]*4,.0062,ln,s.hd,rad=[.55,1,.9,.3]) for _ in 'ab']; s.lip=tube([(0,0,0)]*7,.0042,ln,s.hd,rad=[.3,.8,1,1,1,.8,.3]); s.rimm=tube([(0,0,0)]*14,.0042,ln,s.hd,cyc=True); s.inn=obj(me(ink('#3a0a0c',rim='#a8321c',rs=.25,idv=.33,fog=False)),parent=s.hd); s.teeth=box((.052,.012,.013),glow('#fff0d8',.8,.0),parent=s.hd,bev=.005)
        st=ink('#ffb84a',rim='#ffe0a0',rs=3,idv=.97,rough=.2,fog=False); s.studs=[ball(.012,glow('#ffc258',1.6),(i*.158,.018,-.062),1,2,s.hd) for i in (-1,1)]
    # ---- head ----
    def head_prims(s,lid=(1,1),jaw=0.,mw=.032,mo=0.,cheek=0.):
        j=jaw*.05; P=[ell((0,.02,.045),(.150,.172,.165)),ell((0,-.045,-.05-j*.35),(.116,.122,.142+j*.3),.07),ell((0,-.116,-.150-j),(.046,.042,.036),.055),cap((0,-.155,.022),(0,-.208,-.046),.0125,.0205,.03)]
        for i in (-1,1): P+=[ell((i*.017,-.180,-.053),(.0155,.018,.0125),.012),ell((i*.072,-.098,-.060+cheek*.012),(.05,.05+cheek*.006,.046),.05),ell((i*.149,.022,-.018),(.017,.036,.050),.012,(0,0,i*.35)),cap((i*.028,-.156,.060),(i*.112,-.118,.064),.014,.012,.035)]
        P+=[ell((0,-.166,-.093-j*.1),(.036,.017,.0105),.014),ell((0,-.160,-.113-j*.85),(.031,.017,.0115),.014),cap((0,.035,-.09),(0,.05,-.22),.062,.062,.05)]
        for i in (-1,1): P+=[ell((i*.066,-.106,.008),.0615,.012)]
        for i,o in zip((-1,1),lid):
            if o>.02: P+=[ell((i*.071,-.172,.006),(.0475,.075,max(.001,.0345*o)),.006,(0,-i*.12,i*.30),1)]
        if mo>.01: P+=[ell((0,-.170,-.103-j*.45),(mw,.050,.034*mo+.002),.010,None,1)]
        return P
    def head(s,lid=(1,1),jaw=0.,mw=.032,mo=0.,cheek=0.):
        q=lambda x,n=12: round(x*n)/n; key=(q(lid[0]),q(lid[1]),q(jaw),round(mw,3),q(mo),q(cheek,3))
        if key in s.heads: return s.heads[key]
        P=s.head_prims((key[0],key[1]),key[2],key[3],key[4],key[5]); lo,hi=(-.19,-.26,-.30),(.19,.24,.24); d=field(P,lo,hi,s.hstep); v,f,n,_=marching_cubes(d,0.,spacing=(s.hstep,)*3); s.heads[key]=(v+np.array(lo),f[:,::-1],n,d,lo); 
        if len(s.heads)>40: s.heads.pop(next(iter(s.heads)))
        return s.heads[key]
    def proj(s,h,x,z,off=.004):
        d,lo,st=h[3],h[4],s.hstep; i=int(round((x-lo[0])/st)); k=int(round((z-lo[2])/st)); c=d[clamp(i,0,d.shape[0]-1).__int__(),:,clamp(k,0,d.shape[2]-1).__int__()]; w=np.nonzero(c<0)[0]
        if not len(w): return V((x,-.14,z))
        a=w[0]; y=a if a==0 else a-1+c[a-1]/(c[a-1]-c[a]+1e-9); return V((x,lo[1]+y*st-off,z))
    def hair_prims(s,mess=1.):
        R=random.Random(5); C=V((0,.022,.050)); A=(.163,.178,.170)
        def on(th,ph,o): return C+V(((A[0]+o)*math.sin(th)*math.sin(ph),-(A[1]+o)*math.sin(th)*math.cos(ph),(A[2]+o)*math.cos(th)))
        P=[ell((0,.034,.062),(.158,.170,.162)),ell((0,.085,-.03),(.138,.112,.125),.05),ell((0,-.215,-.075),(.165,.150,.180),.02,None,1),ell((0,-.17,.02),(.10,.075,.085),.02,None,1)]
        def clump(th0,ph0,th1,ph1,r,lift=.010,flick=.012,n=4):
            pts=[on(lerp(th0,th1,i/n),lerp(ph0,ph1,(i/n)**1.3),lift*math.sin(3.14*min(1,i/n*1.05))*1.1+flick*(i/n)**3) for i in range(n+1)]
            for i in range(n): ra=r*(1-(i/n)**1.7)+.0014; rb=r*(1-((i+1)/n)**1.7)+.0014; P.append(cap(pts[i],pts[i+1],ra,rb,.007 if i else .012))
        for i in range(15):   # fringe swept to one side
            u=i/14; ph=lerp(-1.05,.95,u); clump(.42+.1*R.random(),ph*.55+.25,1.20+.13*R.random()+.10*abs(ph)**2,ph-.22-.1*R.random(),.023+.006*R.random(),.012,.016+.012*R.random())
        for sd in (-1,1):
            for i in range(9): ph=sd*lerp(1.10,2.05,i/8); clump(.5,ph*.8,1.48+.22*R.random()+(.14 if i==1 else 0),ph+.08*sd,.022+.005*R.random(),.010,.012+.012*R.random())
        for i in range(17): ph=lerp(2.05,4.23,i/16); clump(.55,ph,1.95+.35*R.random(),ph+R.uniform(-.12,.12),.024+.006*R.random(),.012,.018+.02*R.random())
        for i in range(11): ph=R.uniform(0,6.283); clump(.15+.2*R.random(),ph,.75+.35*R.random(),ph+.3,.018,.018,.028+.022*R.random(),3)   # loose crown strands
        K=V((0,.098,.236)); P+=[cap((0,.08,.18),K-V((0,.004,.026)),.034,.026,.02),ell(K+V((0,.012,.030)),(.056,.056,.049),.004)]
        for i in range(9):
            a=i/9*6.283; q=K+V((math.cos(a)*.03,.012+math.sin(a)*.03,.055)); d=V((math.cos(a)*.8,math.sin(a)*.8+.35,.55+.5*R.random())).normalized(); m=q+d*.040; P+=[cap(q,m,.013,.009,.008),cap(m,m+(d+V((0,.3,-.5))).normalized()*.040,.009,.0014,.004)]
        for i in range(5): a=lerp(-1.4,1.4,i/4); P+=[cap(K+V((math.sin(a)*.052,-.040+.02*abs(a),.012)),K+V((math.sin(a+.5)*.030,-.030,.076)),.010,.006,.006)]
        return P
    # ---- pose ----
    def pose(s,loc=(0,0,0),rz=0.,scale=1.,quat=None,pel=(0,0,.80),prot=(0,0,0),chest=(0,0,0),head=(0,0,0),hL=None,hR=None,cL=.25,cR=.25,pL=None,pR=None,eL=(-.6,.5,-.6),eR=(.6,.5,-.6),fL=(-.085,0,.05),fR=(.085,0,.05),kL=(-.1,-1,.1),kR=(.1,-1,.1),tL=(0,-1,0),tR=(0,-1,0),
             lid=(1,1),look=(0,0),jaw=0.,mo=0.,mw=.032,smile=.3,brow=0.,ang=0.,cheek=0.,wind=0.,t=0.,tailv=None,world_hands=False,scarf_dir=(.25,1,.1),scarf_len=.75,neck=0.):
        s.root.location=loc; s.root.rotation_mode='QUATERNION'; s.root.rotation_quaternion=quat if quat is not None else Euler((0,0,rz)).to_quaternion(); s.root.scale=(scale,)*3
        Rp=Euler(prot).to_matrix(); p=V(pel); Rc=Rp@Euler(chest).to_matrix(); mid=p+Rp@V((0,0,.14)); ch=mid+Rc@V((0,0,.20)); nb=ch+Rc@V((0,.012,.128)); Rh=Rc@Euler(head).to_matrix(); hc=nb+Rc@V((0,0,.050+neck))+Rh@V((0,-.030*s.hs/.74,.165*s.hs))
        s.hd.location=hc; s.hd.scale=(s.hs,)*3; s.hd.rotation_quaternion=Rh.to_quaternion(); s.hc=hc; s.Rh=Rh; s.ch=ch; s.Rc=Rc
        hp_=[]; sk=[cap(nb-Rc@V((0,0,.06)),hc+Rh@V((0,.040*s.hs,-.12*s.hs)),.050,.044)]; cl=[cap(p,mid,.124,.106),cap(mid,ch,.106,.118,.06),ell(ch+Rc@V((0,.0,.045)),(.138,.092,.086),.06,None,0,Rc),cap(nb-Rc@V((0,0,.045)),nb-Rc@V((0,0,.012)),.070,.058,.03)]
        for i,h,c,pn,el in ((-1,hL,cL,pL,eL),(1,hR,cR,pR,eR)):
            sh=ch+Rc@V((i*.158,.008,.072)); h=V(h) if h is not None else sh+Rc@V((i*.07,-.05,-.44)); e,h=ik(sh,h,.240,.228,Rc@V(el)); cl+=[ell(sh,.054,.045),cap(sh,e,.047,.050,.030)]; d=(h-e).normalized(); cl+=[cap(e,e+d*.055,.051,.057,.010)]
            sk+=[cap(e,h,.036,.0265,.0),ell(e,.038,.02)]; M=frame(d if pn is None or len(pn)==2 else pn[1],(-i,0,0) if pn is None else pn[0]); q=[cap(h-(h-e).normalized()*.03,h,.033,.0300)]; s.handprims(q,h,M,c,i); hp_.append(q)
            if i<0: s.wL=h; s.ML=M
            else: s.wR=h; s.MR=M
        mids=[]
        for i,f,kn,to in ((-1,fL,kL,tL),(1,fR,kR,tR)):
            hp=p+Rp@V((i*.072,0,-.035)); k_,a=ik(hp,V(f)+V((0,0,.035)),.372,.368,V(kn)); cl+=[cap(hp,k_,.086,.062,.05),cap(k_,a+(k_-a)*.18,.062,.050,.03)]; sk+=[cap(k_,a,.045,.032,.0),cap(a-V((0,0,.012)),a+V(to).normalized()*.085-V((0,0,.018)),.036,.030,.02),ell(a+V(to).normalized()*.125-V((0,0,.021)),(.038,.038,.024),.03)]
            sk_=hp+(k_-hp)*.66; cl+=[cap(hp+V((0,0,.02)),sk_,.104,.128,.085)]; mids.append(sk_)
        c0=(mids[0]+mids[1])/2; cl.append(cap(p,p+(c0-p)*.92,.120,.142,.10))
        v,f,n=surf(cl,s.step*1.05); tomesh(s.clothes.data,v,f,n); A=[surf(sk,s.step)]+[surf(q,s.step*.42) for q in hp_]; o=np.cumsum([0]+[len(a[0]) for a in A]); tomesh(s.skin.data,np.concatenate([a[0] for a in A]),np.concatenate([a[1]+k for a,k in zip(A,o)]),np.concatenate([a[2] for a in A]))
        r=[]; R0=.088
        for a in range(8):
            for lay in range(3):
                q=[nb+Rc@V((math.cos(x)*(R0*(1.10-.07*lay)),math.sin(x)*(R0*(1.0-.06*lay)),-.034+.021*lay+.010*math.sin(x*2+.6+lay*1.9)-.022*math.sin(x+lay*.35))) for x in (a*.7854,(a+1)*.7854)]; r.append(cap(q[0],q[1],.0185,.0185,.010))
        r.append(ell(nb+Rc@V((.055,.055,-.02)),(.036,.034,.036),.02)); v,f,n=surf(r,s.step*.9); tomesh(s.ring.data,v,f,n)
        s.scarf_mesh(nb+Rc@V((.055,.075,-.02)),V(scarf_dir),scarf_len,wind,t); s.tail_mesh(hc,Rh,wind,t,tailv)
        # head + face
        H=s.head(lid,jaw,mw,mo,cheek); s.fo.data=s._cached('f',H,s.mskin); 
        if 'h' not in s.hairs: v,f,n=surf(s.hair_prims(),s.hstep*1.15); m=bpy.data.meshes.new('hair'); m.materials.append(s.mhair); tomesh(m,v,f,n); s.hairs['h']=m
        s.ho.data=s.hairs['h']
        for (e,r_,g),o in zip(s.eyes,lid): r_.rotation_quaternion=Euler((-look[1]*.55,0,look[0]*.62)).to_quaternion(); e.hide_render=o<.05
        for i,b in zip((-1,1),s.brows):
            pts=[]
            for u in (0,.33,.7,1.): x=i*lerp(.022,.118,u); z=.070+.017*math.sin(u*2.6)+brow*(.020+.008*u)+ang*(-.026*(1-u)+.012*u); pts.append(s.proj(H,x,z,.0055))
            setpts(b,pts)
        j=jaw*.05; zc=-.103-j*.45
        if mo<=.03:
            s.rimm.hide_render=s.inn.hide_render=s.teeth.hide_render=True; s.lip.hide_render=False; pts=[]
            for u in (-1,-.66,-.33,0,.33,.66,1): x=u*(mw+.012+.006*max(0,smile)); z=-.1035+smile*.020*(u*u-.25)*1.0; pts.append(s.proj(H,x,z,.0022))
            setpts(s.lip,pts)
        else:
            s.rimm.hide_render=s.inn.hide_render=False; s.lip.hide_render=True; pts=[]
            for a in range(14): x=math.cos(a/14*6.283)*(mw+.004); z=zc+math.sin(a/14*6.283)*(.034*mo+.007)+smile*.010*(math.cos(a/14*6.283)**2); pts.append(s.proj(H,x,z,.0015))
            ym=min(q.y for q in pts); pts=[V((q.x,min(q.y,ym+.02),q.z)) for q in pts]; setpts(s.rimm,pts); v,f,n=surf([ell((0,-.128,zc),(mw*1.25,.022,.034*mo+.014))],.006); tomesh(s.inn.data,v,f,n)
            s.teeth.hide_render=not(mo>.35 and smile>-.2); s.teeth.location=(0,-.158,zc+.034*mo-.004); s.teeth.scale=(clamp(mw/.032*.9,.5,1.3),1,1)
    def _cached(s,k,H,m):
        kk=(k,id(H))
        if kk not in s.cache: me=bpy.data.meshes.new('h'); me.materials.append(m); tomesh(me,H[0],H[1],H[2]); s.cache[kk]=me
        return s.cache[kk]
    def handprims(s,P,p,M,c,side,z=1.12):
        w=lambda v:p+M@(V(v)*z); P+=[ell(w((0,0,.040)),(.034*z,.017*z,.045*z),.018,None,0,M)]
        for j in range(4):
            x=(j-1.5)*.0168; b=V((x,0,.070-.004*abs(j-1.2))); L1,L2=(.034,.028) if j in(1,2) else (.030,.024); a1=c*1.35+.08; a2=a1+c*1.45+.05; sp=x*1.6*(1-c); q=b+V((sp*.5,-math.sin(a1)*L1,math.cos(a1)*L1)); r=q+V((sp*.4,-math.sin(a2)*L2,math.cos(a2)*L2)); P+=[cap(w(b),w(q),.0098*z,.0090*z,.006),cap(w(q),w(r),.0090*z,.0072*z,.004)]
        b=V((.026,-.004,.022)); q=b+V((.026*(1-.4*c),-.012-.012*c,.026)); r=q+V((.008*(1-c)-.006*c,-.010-.014*c,.026)); P+=[cap(w(b),w(q),.0118*z,.0100*z,.012),cap(w(q),w(r),.0100*z,.0078*z,.004)]
    def tail_mesh(s,hc,Rh,wind,t,tailv):
        P=[]; K=hc+Rh@V((0,.165,.055))*s.hs; g=V(tailv) if tailv else V((0,.35,-1))
        for i in range(3):
            q=K+Rh@V(((i-1)*.026,-.02,0)); d=(Rh@V(((i-1)*.12,.5,-.4))).normalized(); r=.024
            for j in range(5):
                f=(g+V((math.sin(t*3.1+i*1.7+j*.8)*.18*(1+wind),math.cos(t*2.3+i+j*.7)*.12+wind*.9,math.sin(t*2.7+i*.6+j)*.12*wind))).normalized(); d=(d*.55+f*.45).normalized(); n=q+d*.060; P.append(cap(q,n,r,r*.72,.014)); q=n; r*=.72
        v,f,n=surf(P,s.step*.85); tomesh(s.tail.data,v,f,n)
    def scarf_mesh(s,o,d,L,wind,t,n=26,m=5):
        v=[]; f=[]; d=d.normalized()
        for tl in range(2):
            p=o+V((tl*.02,0,-.01*tl)); dr=(d+V((.10*(tl*2-1),0,-.12*tl))).normalized(); base=len(v); ln=L*(1-.22*tl)
            for i in range(n):
                u=i/(n-1); g=V((0,0,-1)); wv=math.sin(u*7.5-t*5.2+tl*1.9)*.32*u+math.sin(u*13-t*8+tl)*.10*u; side=dr.cross(V((0,0,1))); side=side.normalized() if side.length>1e-3 else V((1,0,0)); up=side.cross(dr)
                dv=(dr*(.35+wind)+g*(.85*u*(1.15-min(1,wind)))+up*wv*(.35+wind)+side*math.sin(u*5-t*3.7+tl)*.18*u*(.3+wind)).normalized(); 
                if i: p=p+dv*(ln/(n-1))
                wd=side*.7+up*(.5+.35*math.sin(u*4+t*2.2+tl)); wd=(wd-dv*wd.dot(dv)).normalized(); W=.052+.020*math.sin(u*3.1)
                for k in range(m): q=(k/(m-1)-.5)*2; v.append(p+wd*q*W+dv.cross(wd)*(.012*math.sin(q*3+u*9-t*3)))
            for i in range(n-1):
                for k in range(m-1): a=base+i*m+k; f.append((a,a+1,a+m+1,a+m))
        me=s.scarf.data; me.clear_geometry(); me.from_pydata([tuple(x) for x in v],[],f); me.polygons.foreach_set('use_smooth',[True]*len(f)); me.update()
