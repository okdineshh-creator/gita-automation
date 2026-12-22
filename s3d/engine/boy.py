"""The boy: an ordinary kid sculpted in the channel's silhouette style (topknot, big glowing eyes, gold outline)."""
from look import *; from sculpt import *
SKIN='#24110f'; CLOTH='#131735'; HAIR='#0a070c'
def ik(a,b,l1,l2,hint):
    a,b,hint=V(a),V(b),V(hint); d=b-a; L=clamp(d.length,abs(l1-l2)+1e-4,(l1+l2)*.9995); u=d.normalized() if d.length>1e-6 else V((0,0,-1)); b=a+u*L
    c=(l1*l1+L*L-l2*l2)/(2*l1*L); h=(hint-u*hint.dot(u)); h=h.normalized() if h.length>1e-6 else V((0,1,0)); return a+u*l1*c+h*l1*math.sqrt(max(0,1-c*c)),b
def frame(z,xh):
    z=V(z).normalized(); x=V(xh); x=(x-z*x.dot(z)); x=x.normalized() if x.length>1e-6 else V((1,0,0)); y=z.cross(x); return Matrix((x,y,z)).transposed()
class Boy:
    def __init__(s,res=1.,rim='#ffc76e',rs=2.6,L=(.4,.7,.5),rp=5.,rim2=None,rs2=0.,L2=(-1,0,.2),scarf='#c8401c',base=SKIN,cloth=CLOTH,eye=.95,amb=.22,hs=.80,fog=True,scarf_glow=.22,step=.0115,hstep=.0042):
        k=dict(rim=rim,rp=rp,L=L,amb=amb,rim2=rim2,rs2=rs2,L2=L2,fog=fog); s.k=k; s.hs=hs; s.root=empty(); s.hd=empty((0,0,0),s.root); s.hd.rotation_mode='QUATERNION'; s.step=step/res; s.hstep=hstep/res; s.cache={}
        me=lambda m:(lambda d:(d.materials.append(m),d)[1])(bpy.data.meshes.new('b'))
        s.mskin=ink(base,rs=rs,idv=.30,rough=.42,**k); s.mhair=ink(HAIR,rs=rs*1.05,idv=.45,rough=.35,**k); s.mcloth=ink(cloth,rs=rs*.9,idv=.60,rough=.8,sheen=.4,bump=.25,**k); s.mscarf=ink(scarf,rs=rs*.7,idv=.80,rough=.75,sheen=.5,bump=.3,**k)
        s.skin=obj(me(s.mskin),parent=s.root); s.clothes=obj(me(s.mcloth),parent=s.root); s.ring=obj(me(s.mscarf),parent=s.root); s.tail=obj(me(s.mhair),parent=s.root); s.scarf=obj(me(s.mscarf),parent=s.root)
        s.face=obj(None,parent=s.hd,name='face') if False else None; s.heads={}; s.hairs={}
        s.fo=obj(me(s.mskin),parent=s.hd); s.ho=obj(me(s.mhair),parent=s.hd)
        w=glow('#fff4df',eye*.95,.95); d=ink('#050308',rim='#ffb648',rs=.0,idv=.95,rough=.6,fog=False); s.eyes=[(obj(me(w),parent=s.hd),obj(me(d),parent=s.hd)) for _ in 'ab']
        ln=glow('#ffd59a',.34,.0); s.brows=[tube([(0,0,0)]*4,.0042,ln,s.hd,rad=[.5,1,.9,.3]) for _ in 'ab']
        st=ink('#ffb84a',rim='#ffe0a0',rs=3,idv=.97,rough=.2,fog=False); s.studs=[]
    # ---- head ----
    def head_prims(s,lid=(1,1),jaw=0.,mw=.032,mo=0.,cheek=0.):
        P=[ell((0,.022,.045),(.148,.168,.162)),ell((0,-.040,-.045),(.108,.112,.130),.08),ell((0,-.104,-.142),(.040,.036,.030),.060),cap((0,-.146,.022),(0,-.176,-.034),.0105,.0165,.034),ell((0,-.150,-.092),(.030,.014,.017),.022)]
        for i in (-1,1): P+=[ell((i*.0135,-.160,-.040),(.012,.014,.0105),.014),ell((i*.068,-.090,-.055),(.045,.046,.044),.06),ell((i*.147,.022,-.018),(.015,.032,.044),.014,(0,0,i*.30)),ell((i*.060,-.142,.004),(.036,.020,.020),.030,None,1)]
        P+=[cap((0,.035,-.09),(0,.05,-.22),.060,.060,.05)]
        return P
    def head(s,lid=(1,1),jaw=0.,mw=.032,mo=0.,cheek=0.):
        q=lambda x,n=12: round(x*n)/n; key=(1,1,0,.032,0,0)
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
        for i in range(6):
            u=i/5; ph=lerp(-1.00,.90,u); clump(.40,ph*.5+.30,1.16+.10*abs(ph)**2+.05*(i%2),ph-.30,.044,.012,.018)
        for sd in (-1,1):
            for i in range(3): ph=sd*lerp(1.15,1.95,i/2); clump(.5,ph*.8,1.50+.10*(i%2),ph+.06*sd,.044,.010,.012)
        for i in range(6): ph=lerp(2.15,4.13,i/5); clump(.55,ph,1.98+.12*(i%2),ph+.05*(1 if i%2 else -1),.050,.012,.022)
        for th,ph,l_,dr,r_ in ((.18,.2,.072,.9,.040),(.42,-1.1,.060,-.5,.038),(.40,1.5,.064,.8,.038),(.55,2.7,.066,.5,.040),(.52,-2.5,.060,-.5,.040),(.30,3.3,.070,.2,.038)):
            q0=on(th,ph,-.02); n_=(q0-C).normalized(); d_=(n_*.75+V((math.sin(dr)*.55,.55,.20))).normalized(); q1=q0+n_*.030+d_*l_*.5; P+=[cap(q0,q1,r_,r_*.62,.022),cap(q1,q1+(d_+V((0,.25,-.35))).normalized()*l_*.62,r_*.62,.0030,.012)]
        return P
    # ---- pose ----
    def pose(s,loc=(0,0,0),rz=0.,scale=1.,quat=None,pel=(0,0,.856),prot=(0,0,0),chest=(0,0,0),head=(0,0,0),hL=None,hR=None,cL=.25,cR=.25,pL=None,pR=None,eL=(-.6,.5,-.6),eR=(.6,.5,-.6),fL=(-.085,0,.05),fR=(.085,0,.05),kL=(-.1,-1,.1),kR=(.1,-1,.1),tL=(0,-1,0),tR=(0,-1,0),
             lid=(1,1),look=(0,0),jaw=0.,mo=0.,mw=.032,smile=.3,brow=0.,ang=0.,cheek=0.,wind=0.,t=0.,tailv=None,world_hands=False,scarf_dir=(.25,1,.1),scarf_len=.75,neck=0.):
        s.root.location=loc; s.root.rotation_mode='QUATERNION'; s.root.rotation_quaternion=quat if quat is not None else Euler((0,0,rz)).to_quaternion(); s.root.scale=(scale,)*3
        Rp=Euler(prot).to_matrix(); p=V(pel); Rc=Rp@Euler(chest).to_matrix(); mid=p+Rp@V((0,0,.14)); ch=mid+Rc@V((0,0,.20)); nb=ch+Rc@V((0,.012,.118)); Rh=Rc@Euler(head).to_matrix(); hc=nb+Rc@V((0,0,.050+neck))+Rh@V((0,-.030*s.hs/.74,.165*s.hs))
        s.hd.location=hc; s.hd.scale=(s.hs,)*3; s.hd.rotation_quaternion=Rh.to_quaternion(); s.hc=hc; s.Rh=Rh; s.ch=ch; s.Rc=Rc
        hp_=[]; cl2=[]; sk=[cap(nb-Rc@V((0,0,.06)),hc+Rh@V((0,.040*s.hs,-.12*s.hs)),.050,.044)]; cl=[cap(p+Rp@V((0,0,.03)),mid,.104,.099,.03),cap(mid,ch,.099,.112,.06),ell(ch+Rc@V((0,.0,.045)),(.122,.088,.082),.06,None,0,Rc),cap(nb-Rc@V((0,0,.045)),nb-Rc@V((0,0,.012)),.070,.058,.03)]
        for i,h,c,pn,el in ((-1,hL,cL,pL,eL),(1,hR,cR,pR,eR)):
            sh=ch+Rc@V((i*.143,.008,.070)); h=V(h) if h is not None else sh+Rc@V((i*.07,-.05,-.44)); e,h=ik(sh,h,.240,.228,Rc@V(el)); cl+=[ell(sh,.053,.045),cap(sh,e,.048,.043,.030)]; d=(h-e).normalized(); cl+=[cap(e,e+d*.150,.043,.0385,.012)]
            sk+=[cap(e+d*.06,h,.031,.0265,.0)]; M=frame(d if pn is None or len(pn)==2 else pn[1],(-i,0,0) if pn is None else pn[0]); q=[cap(h-(h-e).normalized()*.03,h,.033,.0300)]; s.handprims(q,h,M,c,i); hp_.append(q)
            if i<0: s.wL=h; s.ML=M
            else: s.wR=h; s.MR=M
        hips=[]; dn=0.
        for i,f,kn,to in ((-1,fL,kL,tL),(1,fR,kR,tR)):
            hp=p+Rp@V((i*.072,0,-.035)); k_,a=ik(hp,V(f)+V((0,0,.035)),.372,.368,V(kn)); hips.append((i,hp,k_)); dn+=.5*(-(k_-hp).normalized()).dot(Rp@V((0,0,1)))
            leg=[cap(hp,k_,.076,.054,.03),cap(k_,a+(k_-a)*.10,.054,.040,.02),ell(a+(k_-a)*.13,(.046,.046,.026),.02)]; cl2.extend(leg); sk+=[cap(k_,a,.034,.028,.0),cap(a-V((0,0,.012)),a+V(to).normalized()*.085-V((0,0,.018)),.034,.029,.02),ell(a+V(to).normalized()*.125-V((0,0,.021)),(.036,.036,.023),.03)]
        sd=ss((dn-.35)/.35); skirt=[]
        for i,hp,k_ in hips:
            d=(k_-hp).normalized()*.42+Rp@V((0,0,-.62)); d=d.normalized() if sd>.5 else (k_-hp).normalized(); L=lerp(.25,.330,sd); q=hp+d*L+Rp@V((i*.016*sd,0,0)); skirt.append(cap(hp+Rp@V((-i*.022,0,.10)),q,.084,lerp(.098,.102,sd),.07)); skirt.append(cap(hp+Rp@V((-i*.05,.012,.06)),q+Rp@V((-i*.085,.01,0)),.080,lerp(.088,.096,sd),.06))
        if sd>.5: M=Matrix.Rotation(math.pi,3,'X'); c=p+Rp@V((0,0,-.318)); skirt.append([3,2,.012,*c,0,0,0,0,0,*[ (Rp@M).transposed()[r_][c_] for r_ in range(3) for c_ in range(3)],0,0,0,0])
        else: skirt.append(cap(hips[0][1]+V((0,0,.02)),hips[1][1]+V((0,0,.02)),.110,.110,.08))
        cl=skirt+cl
        A=[surf(cl,s.step*1.05),surf(cl2,s.step)]; o=[0,len(A[0][0])]; tomesh(s.clothes.data,np.concatenate([x[0] for x in A]),np.concatenate([x[1]+k for x,k in zip(A,o)]),np.concatenate([x[2] for x in A]))
        A=[surf(sk,s.step)]+[surf(q,s.step*.42) for q in hp_]; o=np.cumsum([0]+[len(a[0]) for a in A]); tomesh(s.skin.data,np.concatenate([a[0] for a in A]),np.concatenate([a[1]+k for a,k in zip(A,o)]),np.concatenate([a[2] for a in A]))
        r=[]; R0=.088
        for a in range(8):
            for lay in range(3):
                q=[nb+Rc@V((math.cos(x)*(R0*(1.10-.07*lay)),math.sin(x)*(R0*(1.0-.06*lay)),-.034+.021*lay+.010*math.sin(x*2+.6+lay*1.9)-.022*math.sin(x+lay*.35))) for x in (a*.7854,(a+1)*.7854)]; r.append(cap(q[0],q[1],.0185,.0185,.010))
        r.append(ell(nb+Rc@V((.055,.055,-.02)),(.036,.034,.036),.02)); v,f,n=surf(r,s.step*.9); tomesh(s.ring.data,v,f,n)
        s.scarf_mesh(nb+Rc@V((.055,.075,-.02)),V(scarf_dir),scarf_len,wind,t); 
        # head + face
        H=s.head(lid,jaw,mw,mo,cheek); s.fo.data=s._cached('f',H,s.mskin); 
        if 'h' not in s.hairs: v,f,n=surf(s.hair_prims(),s.hstep*1.15); m=bpy.data.meshes.new('hair'); m.materials.append(s.mhair); tomesh(m,v,f,n); s.hairs['h']=m
        s.ho.data=s.hairs['h']
        for i,(w_,d_),o in zip((-1,1),s.eyes,lid):
            w_.hide_render=d_.hide_render=o<.10; o=max(.1,o); v=[]; f=[]
            for a in range(11):
                u=a/10*2-1; q=max(0,1-u*u); up=.0175*q**.72*o+.0006; dn=-.0085*q**.8*(.6+.4*o)-.0006; x0=i*(.060+.0335*u); z0=.004+.0050*u
                for k in range(4): v.append(tuple(s.proj(H,x0,z0+lerp(dn,up,k/3),.0032)))
                if a: j=len(v)-8; f+=[(j+k,j+k+1,j+k+5,j+k+4) for k in range(3)]
            m=w_.data; m.clear_geometry(); m.from_pydata(v,[],f); m.update(); cx=i*.060-.004*i+.012*look[0]; cz=.0085+.006*look[1]-.005*(1-o); v=[tuple(s.proj(H,cx,cz,.0050))]+[tuple(s.proj(H,cx+.0105*math.cos(a*.5236),cz+min(.0098,.013*o)*math.sin(a*.5236),.0050)) for a in range(12)]; m=d_.data; m.clear_geometry(); m.from_pydata(v,[],[(0,a+1,(a+1)%12+1) for a in range(12)]); m.update()
        for i,b in zip((-1,1),s.brows):
            pts=[]
            for u in (0,.33,.7,1.): x=i*lerp(.026,.104,u); z=.047+.013*math.sin(u*2.6)+brow*(.012+.006*u)+ang*(-.018*(1-u)+.010*u); pts.append(s.proj(H,x,z,.0045))
            setpts(b,pts); b.hide_render=lid[0]<.10
    def _cached(s,k,H,m):
        kk=(k,id(H))
        if kk not in s.cache: me=bpy.data.meshes.new('h'); me.materials.append(m); tomesh(me,H[0],H[1],H[2]); s.cache[kk]=me
        return s.cache[kk]
    def handprims(s,P,p,M,c,side,z=1.12):
        w=lambda v:p+M@(V(v)*z); P+=[ell(w((0,0,.040)),(.034*z,.017*z,.045*z),.018,None,0,M)]
        for j in range(4):
            x=(j-1.5)*.0172; b=V((x,0,.066-.005*abs(j-1.2))); L1,L2=(.031,.025) if j in(1,2) else (.027,.021); a1=c*1.25+.12; a2=a1+c*1.30+.08; sp=x*.75*(1-c); q=b+V((sp*.5,-math.sin(a1)*L1,math.cos(a1)*L1)); r=q+V((sp*.4,-math.sin(a2)*L2,math.cos(a2)*L2)); P+=[cap(w(b),w(q),.0122*z,.0114*z,.009),cap(w(q),w(r),.0114*z,.0098*z,.007)]
        b=V((.025,-.004,.022)); q=b+V((.022*(1-.4*c),-.012-.012*c,.024)); r=q+V((.006*(1-c)-.006*c,-.010-.014*c,.022)); P+=[cap(w(b),w(q),.0138*z,.0122*z,.014),cap(w(q),w(r),.0122*z,.0100*z,.006)]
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
