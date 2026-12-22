"""syn.py: a small synthesiser. Every sound in the Short is made here from maths; nothing is sampled."""
import numpy as np, numba as nb
from scipy import signal
SR=48000; T=48.0; N=int(T*SR); X=N+7*SR; tau=2*np.pi
rng=np.random.default_rng(11)
def tt(d): return np.arange(int(d*SR))/SR
def mf(m): return 440.*2**((np.asarray(m,float)-69)/12)
def db(x): return 10**(x/20)
def sm(u): u=np.clip(u,0,1); return u*u*(3-2*u)
def adsr(d,a=.004,h=0.,r=.05): t=tt(d); return np.minimum(1,t/max(a,1e-5))*np.clip((d-t)/max(r,1e-5),0,1)
@nb.njit(cache=True,fastmath=True)
def _svf(x,fc,q,mode):
    y=np.empty_like(x); a=0.; b=0.; k=1./q
    for i in range(len(x)):
        f=fc[i]; f=20. if f<20. else (21000. if f>21000. else f); g=np.tan(np.pi*f/48000.); a1=1./(1.+g*(g+k)); a2=g*a1; a3=g*a2; v3=x[i]-b; v1=a1*a+a2*v3; v2=b+a2*a+a3*v3; a=2*v1-a; b=2*v2-b
        y[i]=v2 if mode==0 else (k*v1 if mode==1 else x[i]-k*v1-v2)
    return y
def _f(x,fc,q,mode):
    x=np.asarray(x,float)
    if x.ndim==2: return np.stack([_f(x[:,i],fc,q,mode) for i in range(x.shape[1])],1)
    return _svf(x.copy(),np.broadcast_to(np.asarray(fc,float),x.shape).copy(),q,mode)
def lp(x,fc,q=.707): return _f(x,fc,q,0)
def bp(x,fc,q=2.): return _f(x,fc,q,1)
def hp(x,fc,q=.707): return _f(x,fc,q,2)
@nb.njit(cache=True,fastmath=True)
def _saw(f,p):
    y=np.empty(len(f))
    for i in range(len(f)):
        d=f[i]/48000.; v=2*p-1
        if p<d: t=p/d; v-=t+t-t*t-1
        elif p>1-d: t=(p-1)/d; v-=t*t+t+t+1
        y[i]=v; p+=d
        if p>=1: p-=1
    return y
def saw(f,n,p=None): return _saw(np.broadcast_to(np.asarray(f,float),(n,)).copy(),rng.random() if p is None else p)
def sq(f,n,w=.5): p=rng.random(); return .5*(saw(f,n,p)-saw(f,n,(p+w)%1))
def noise(n): return rng.standard_normal(n)
@nb.njit(cache=True,fastmath=True)
def _ks(n,f,ex,damp,br,jaw):
    M=4096; buf=np.zeros(M); y=np.zeros(n); D=48000./f-.5; z=0.; w=0; pr=0.
    for i in range(n):
        d=D-jaw*max(0.,pr)*D*.02; r=w-d; r+=M; k=int(r); fr=r-k; s=buf[k%M]*(1-fr)+buf[(k+1)%M]*fr; z=br*s+(1-br)*z; o=damp*z+(ex[i] if i<len(ex) else 0.); buf[w%M]=o; w=(w+1)%M; y[i]=o; pr=o
    return y
def pluck(m,d=1.6,br=.55,damp=None,jaw=0.,ex=.6):
    f=float(mf(m)); e=noise(int(SR/f)); e=np.convolve(e,[.25,.5,.25],'same') if ex<.5 else e; k=max(2,int(len(e)*.13)); e=e-np.roll(e,k)*.8; e/=np.abs(e).max()+1e-9
    y=_ks(int(d*SR),f,e,(.5**(1/(f*(.55 if damp is None else damp)))) ,br,jaw); y=hp(y,f*.6); y/=np.abs(y).max()+1e-9; return y*adsr(d,.0005,r=.08)
def santoor(m,d=1.5,v=1.):
    y=sum(pluck(m+q,d,.80,.9,0)*g for q,g in ((0,1.),(.05,.8),(-.04,.6),(12.02,.22)))/2.2; n=int(.012*SR); k=noise(n)*np.exp(-np.arange(n)/(.0016*SR)); y[:n]+=bp(k,3200,1.2)*.9; return y*v
def sitar(m,d=1.6,bend=0.,v=1.):
    y=pluck(m,d*1.15,.86,1.1,jaw=1.); b=hp(np.tanh(y*7),1500)*.28; s=sum(pluck(m+q,d*1.15,.7,1.6)*.10 for q in (7,12,19)); y=y*.8+b+s; n=int(d*SR); t=np.arange(n)/SR; r=2**((bend*(1-sm(t/.13)))/12); p=np.cumsum(r); return np.interp(p,np.arange(len(y)),y,right=0.)*adsr(d,.0005,r=.1)*v
def bell(m,d=2.2,v=1.,kind=0):
    f=float(mf(m)); t=tt(d); P=(((1,1.,1.),(2.756,.45,.42),(5.404,.22,.22),(8.93,.10,.12)) if kind==0 else ((1,1.,1.),(2.0,.35,.6),(3.01,.18,.35),(5.95,.10,.12))); y=sum(g*np.sin(tau*f*r*t+rng.random()*6)*np.exp(-t*(3.0/(d*k*.9))) for r,g,k in P); return y*np.minimum(1,t/.0012)*np.clip((d-t)/.05,0,1)*v*.6
def ep(m,d=1.8,v=1.):
    f=float(mf(m)); t=tt(d); I=1.6*np.exp(-t*5)+.35; y=np.sin(tau*f*t+I*np.sin(tau*f*t))+.35*np.sin(tau*f*2*t+.6*np.exp(-t*9)*np.sin(tau*f*14*t)); return y*np.exp(-t*1.5)*adsr(d,.004,r=.12)*v*.55
def cow(m,d=.34,v=1.):
    """tuned cowbell, driven hard"""
    f=float(mf(m)); n=int(d*SR); t=np.arange(n)/SR; y=sq(f,n)+.72*sq(f*1.4983,n)+.25*sq(f*2.003,n); y=bp(y,f*2.1,.55)*1.3+.35*hp(y,2500); y*=np.exp(-t*26)*.62+np.exp(-t*7.5)*.42; y=np.tanh(y*2.6); return lp(y,7800)*adsr(d,.0008,r=.03)*v*.62
def flute(notes,v=1.,br=.10):
    """bansuri: [(time,midi,dur)] played as one breath with slides"""
    t0=notes[0][0]; d=notes[-1][0]+notes[-1][2]-t0+.18; n=int(d*SR); t=np.arange(n)/SR; m=np.full(n,float(notes[0][1])); a=np.zeros(n)
    for i,(s,q,l) in enumerate(notes):
        s-=t0; g=.055 if i else .0; w=sm((t-s+g*.5)/max(g,1e-3)); m=m*(1-w)+q*w; a=np.maximum(a,sm((t-s+.02)/.05)*(1-sm((t-s-l)/.14))*(1-.18*np.exp(-np.maximum(0,t-s)/.03)))
    last=np.zeros(n)
    for s,q,l in notes: u=t-(s-t0); last=np.where(u>=0,u,last)
    m+=.22*sm((last-.16)/.25)*np.sin(tau*5.3*t+.4)-.55*np.exp(-last/.022)*(t>.0); f=mf(m); p=tau*np.cumsum(f)/SR; y=np.sin(p)+.42*np.sin(2*p+.4)+.16*np.sin(3*p+1)+.05*np.sin(4*p); y=np.tanh(y*.9); b=bp(noise(n),np.clip(f*1.5,300,9000),1.6)*.9+hp(noise(n),5000)*.12; return (y*.55+b*br*(1+1.5*np.exp(-last/.04)))*a*v
def stack(m,d,nv=7,det=.14,a=.02,r=.25,fc=4000,q=.7,v=1.,vib=.0):
    n=int(d*SR); t=np.arange(n)/SR; o=np.zeros((n,2))
    for i in range(nv):
        c=(i/(nv-1)-.5)*2 if nv>1 else 0; f=mf(m+c*det+vib*np.sin(tau*(4.6+.5*i)*t+i)); s=saw(f,n); g=(.5+.5*c); o[:,0]+=s*np.cos(g*1.5708); o[:,1]+=s*np.sin(g*1.5708)
    e=np.minimum(1,t/a)*np.clip((d-t)/r,0,1); return lp(o,fc,q)*(e**1.2)[:,None]*v/np.sqrt(nv)
def pad(ms,d,a=.6,r=.9,fc=1800,v=1.,det=.12): return sum(stack(m,d,5,det,a,r,fc,.6,v,.05) for m in ms)/np.sqrt(len(ms))
def choir(ms,d,a=.10,r=.6,v=1.,vow=0):
    o=0
    F=((730,1.,7),(1090,.62,8),(2440,.34,10),(3400,.16,10)) if vow==0 else ((400,1.,6),(800,.55,8),(2600,.22,10),(3300,.10,10))
    for m in ms: s=stack(m,d,7,.17,a,r,9000,.7,1.,.12); o=o+sum(bp(s,f,q)*g for f,g,q in F)+.10*lp(s,900)
    return o/np.sqrt(len(ms))*v*2.0
def strings(m,d,v=1.,fc=3800,a=.012,r=.07): return stack(m,d,6,.11,a,r,fc,.7,v,.04)
def brass(m,d,v=1.,top=2600,a=.03,r=.18): n=int(d*SR); t=np.arange(n)/SR; fc=280+top*np.minimum(1,t/.07)*np.exp(-t*1.1); o=stack(m,d,6,.10,a,r,9000,.7,1.,.03); return np.tanh(lp(o,fc,1.1)*1.9)*v*.8
def b808(m,d,v=1.,dr=2.8,slide=None,punch=.9):
    n=int(d*SR); t=np.arange(n)/SR; k=np.full(n,float(m))
    if slide is not None: k=k+(slide[1]-m)*sm((t-slide[0])/.09)
    f=mf(k)*(1+2.2*punch*np.exp(-t/.018)); y=np.sin(tau*np.cumsum(f)/SR); y=np.tanh(y*dr)*.72+.28*np.tanh(np.sin(2*tau*np.cumsum(f)/SR)*dr*.6); return lp(y,2600)*np.exp(-t*1.1/max(d,.2))*adsr(d,.002,r=.05)*v
def kick(v=1.,d=.36,hi=190,lo=47,dr=2.2): t=tt(d); f=lo+(hi-lo)*np.exp(-t/.021)+420*np.exp(-t/.0035); y=np.sin(tau*np.cumsum(f)/SR)*np.exp(-t*9.5); y+=bp(noise(len(t)),3500,.8)*np.exp(-t/.0028)*.5; return np.tanh(y*dr)*.88*adsr(d,.0004,r=.05)*v
def clap(v=1.,d=.32):
    t=tt(d); e=sum(np.where(t>=k,np.exp(-(t-k)/.0065),0) for k in (0,.0095,.0195))+np.where(t>=.027,np.exp(-(t-.027)/.070),0)*.9; o=np.stack([bp(noise(len(t)),1250,1.)+.55*bp(noise(len(t)),2700,.9)+.25*hp(noise(len(t)),6000) for _ in 'ab'],1); return np.tanh(o*e[:,None]*1.15)*.75*v
def snare(v=1.,d=.22): t=tt(d); y=np.sin(tau*np.cumsum(185+120*np.exp(-t/.012))/SR)*np.exp(-t*24)*.7+hp(bp(noise(len(t)),2600,.5),900)*np.exp(-t*19)*.9; return np.tanh(y*1.6)*v*.7
def hat(v=1.,d=.05,op=False): d=.26 if op else d; t=tt(d); f=(3205.,4180.,5430.,6790.,8100.,9450.); y=sum(np.sign(np.sin(tau*k*t+i)) for i,k in enumerate(f))/6+noise(len(t))*.55; return hp(y,7600)*np.exp(-t/(.085 if op else .017))*v*.42
def dhol(v=1.,lo=True):
    if lo: t=tt(.42); f=74+58*np.exp(-t/.05); y=np.sin(tau*np.cumsum(f)/SR)*np.exp(-t*8.5)+.35*np.sin(tau*np.cumsum(f*1.62)/SR)*np.exp(-t*17)+bp(noise(len(t)),900,1.)*np.exp(-t/.006)*.7
    else: t=tt(.14); f=415+90*np.exp(-t/.008); y=np.sin(tau*np.cumsum(f)/SR)*np.exp(-t*34)*.8+bp(noise(len(t)),2900,1.1)*np.exp(-t/.012)*1.2
    return np.tanh(y*1.7)*v*.75
def tabla(k,v=1.):
    if k=='na': t=tt(.5); y=sum(g*np.sin(tau*330*r*t)*np.exp(-t*s) for r,g,s in ((1,.5,13),(2.0,.8,9),(3.01,.5,12),(4.0,.25,18)))+bp(noise(len(t)),4200,1.)*np.exp(-t/.003)*.6
    elif k=='ge': t=tt(.55); f=88+34*np.exp(-t/.03)+26*sm((t-.06)/.18); y=np.sin(tau*np.cumsum(f)/SR)*np.exp(-t*6.5)+bp(noise(len(t)),500,1.)*np.exp(-t/.006)*.4
    else: t=tt(.09); y=bp(noise(len(t)),1500,1.2)*np.exp(-t/.010)*1.5
    return y*adsr(len(t)/SR,.0006,r=.04)*v*.6
def taiko(v=1.,f0=62,d=1.1): t=tt(d); f=f0*(1+.9*np.exp(-t/.030)); y=np.sin(tau*np.cumsum(f)/SR)*np.exp(-t*4.2)+.4*np.sin(tau*np.cumsum(f*1.59)/SR)*np.exp(-t*9)+lp(noise(len(t)),1600)*np.exp(-t/.018)*.9; return np.tanh(y*2.)*.8*v*adsr(d,.0006,r=.1)
# ---------- sound effects ----------
def pan2(y,p): p=np.asarray(p,float); g=(p+1)*.785398; return np.stack([y*np.cos(g),y*np.sin(g)],1)*1.2
def whoosh(d=.7,f0=300,f1=2600,pk=.6,v=1.,p0=-.6,p1=.6,q=1.0): t=tt(d); u=t/d; e=np.where(u<pk,(u/pk)**2.2,((1-u)/(1-pk))**1.7); fc=f0*(f1/f0)**np.where(u<pk,u/pk,1-.6*(u-pk)/(1-pk)); y=bp(noise(len(t)),fc,q)+.35*bp(noise(len(t)),fc*2.1,q); return pan2(y*e*v,p0+(p1-p0)*u)
def boom(v=1.,d=3.2,f=41): t=tt(d); k=f*(1+1.9*np.exp(-t/.055)); y=np.tanh(np.sin(tau*np.cumsum(k)/SR)*2.4)*np.exp(-t*1.25); c=lp(noise(len(t)),1800*np.exp(-t*2.2)+80)*np.exp(-t*2.4)*1.6; k2=bp(noise(len(t)),2400,.5)*np.exp(-t/.012)*1.3; o=np.stack([y+c*g+k2 for g in (1,.8)],1); return np.tanh(o*.8)*v*adsr(d,.0006,r=.3)[:,None]
def riser(d=1.5,v=1.,m0=50,m1=74): t=tt(d); u=t/d; y=bp(noise(len(t)),300*(28**u),1.4)*u**1.6*.9; s=stack(m0,d,5,.2,.02,.01,9000,.7,1.); f=mf(m0+(m1-m0)*u**1.5); s=np.stack([saw(f*k,len(t)) for k in (.997,1.004)],1)*.22; tr=.62+.38*np.sin(tau*np.cumsum(4+18*u*u)/SR); o=np.stack([y,np.roll(y,350)],1)*.8+lp(s,400+7000*u*u)*(u**1.4)[:,None]; return o*tr[:,None]*v*adsr(d,.01,r=.012)[:,None]
def rev(y,f=1.): return y[::-1]*f
def paper(v=1.,d=.20,sharp=1.):
    """one crisp fold: crackle grains then the crease"""
    t=tt(d); g=np.zeros(len(t)); k=rng.integers(0,int(len(t)*.72),int(230*d/.2)); g[k]=rng.standard_normal(len(k))*(k/len(t)+.25); y=bp(g,3300,.6)*7+hp(g,5200)*3.2; i=int(len(t)*.72); n=len(t)-i; y[i:]+=(hp(noise(n),2300)*np.exp(-np.arange(n)/(.007*SR))*1.5+bp(noise(n),900,1.)*np.exp(-np.arange(n)/(.012*SR))*1.4)*sharp; return np.tanh(y*.45)*v*.9
def riffle(d=.8,r0=26,r1=60,v=1.,up=1.):
    """a thick pile of paper shooting up: hundreds of page flicks, faster and higher"""
    n=int((d+.1)*SR); o=np.zeros((n,2)); t=0.
    while t<d:
        u=t/d; m=int(.030*SR); k=np.arange(m)/SR; fl=(hp(noise(m),1700+2300*u*up)*.8+bp(noise(m),700+1900*u*up,1.4)*1.2)*np.exp(-k/(.0085-.003*u)); i=int(t*SR); p=.5+.42*np.sin(t*23); g=(.45+.55*max(0.,np.sin(3.1416*min(1,u*1.05)))**.5)*rng.uniform(.7,1.); o[i:i+m,0]+=fl*g*np.cos(p*1.57); o[i:i+m,1]+=fl*g*np.sin(p*1.57); t+=1/(r0+(r1-r0)*u)
    return o*v*.62
def flutter(d=2.,v=1.,rate=9): t=tt(d); a=(.5+.5*np.sin(tau*rate*t+1.2*np.sin(tau*1.3*t)))**3; return pan2(hp(bp(noise(len(t)),2300,.6),900)*a*np.sin(3.1416*t/d)**.6*v*.6,.5*np.sin(t*2.2))
def thunder(v=1.,d=2.6): t=tt(d); e=np.exp(-t*1.7)*(1+.7*np.sin(t*37)*np.exp(-t*3)); cr=np.zeros(len(t)); k=(rng.exponential(.10,260)*SR).astype(int); k=k[k<len(t)]; cr[k]=rng.standard_normal(len(k)); y=lp(noise(len(t)),240)*e*3.2+bp(cr,1900,.5)*9*np.exp(-t*5)+hp(noise(len(t)),1200)*np.exp(-t/.05)*1.4; return np.tanh(np.stack([y,np.roll(y,900)*.9],1)*.5)*v*1.1*adsr(d,.0008,r=.4)[:,None]
def scratch(v=1.): d=.36; t=tt(d); p=np.concatenate([np.linspace(0,1,int(.13*SR)),np.linspace(1,.15,int(.09*SR)),np.linspace(.15,1.35,len(t)-int(.13*SR)-int(.09*SR))]); s=np.abs(np.gradient(p))*SR; n=np.cumsum(noise(4096))*.0; tb=lp(noise(24000),3500)+.5*saw(180.,24000); y=np.interp(p*9000,np.arange(24000),tb); y=np.tanh(bp(y,500+320*s,.8)*1.3); return y*np.clip(s/6,0,1)**.5*v*adsr(d,.002,r=.04)
def crickets(d,v=1.):
    t=tt(d); o=np.zeros((len(t),2))
    for f,r,ph,pn in ((4300,2.05,0,-.7),(4720,1.72,.4,.6),(5150,2.45,.8,.1)): c=((t*r+ph)%1); a=np.where(c<.42,np.sin(3.1416*c/.42)**2*(.5+.5*np.sign(np.sin(tau*30*t)))*1.,0); o+=pan2(np.sin(tau*f*t)*lp(a,220)*.5,pn)
    return o*v*.25
def tick(v=1.,f=2600): t=tt(.05); return (np.sin(tau*f*t)*np.exp(-t/.004)+bp(noise(len(t)),f*1.6,1.5)*np.exp(-t/.003)*.9)*v*.4
def bloop(v=1.,f0=520,f1=1040): t=tt(.16); return np.sin(tau*np.cumsum(f0+(f1-f0)*sm(t/.05))/SR)*np.exp(-t*20)*adsr(.16,.003,r=.03)*v*.5
def heart(v=1.):
    o=np.zeros(int(.55*SR))
    for k,g in ((0,1.),(.20,.72)): t=tt(.28); y=np.tanh(np.sin(tau*np.cumsum(44+34*np.exp(-t/.022))/SR)*np.exp(-t*13)*2.2)+lp(noise(len(t)),160)*np.exp(-t*20)*.5; i=int(k*SR); o[i:i+len(y)]+=y*g
    return o*v
def lightoff(v=1.,f=900): t=tt(.42); return (bp(noise(len(t)),2600,1.4)*np.exp(-t/.0035)*1.1+np.sin(tau*np.cumsum(f*np.exp(-t*4.2))/SR)*np.exp(-t*8)*.42)*v*.6
def step(v=1.): t=tt(.13); return (lp(noise(len(t)),620)*np.exp(-t/.020)*1.6+bp(noise(len(t)),2100,.7)*np.exp(-t/.030)*.25)*v*.7
def thud(v=1.,f=78): t=tt(.32); return (np.sin(tau*np.cumsum(f*(1+.8*np.exp(-t/.014)))/SR)*np.exp(-t*15)+lp(noise(len(t)),900)*np.exp(-t/.014)*.8)*v*.9
def clink(v=1.,f=2350): t=tt(.7); return sum(g*np.sin(tau*f*r*t+i)*np.exp(-t*k) for i,(r,g,k) in enumerate(((1,1,9),(1.51,.6,12),(2.34,.5,16),(3.17,.25,22))))*v*.32
def glitter(d=2.,v=1.,lo=88,hi=108,n=60,sc=(0,2,3,5,7,8,10)):
    o=np.zeros((int((d+1.2)*SR),2));
    for _ in range(n): t=d*rng.random()**1.2; m=rng.integers(lo,hi); m=m-m%12+sc[rng.integers(len(sc))]; y=bell(m,.7,1.); i=int(t*SR); y=pan2(y*(1-.6*t/d)*rng.uniform(.25,1),rng.uniform(-.9,.9)); o[i:i+len(y)]+=y[:len(o)-i]
    return o*v*.16
def wind(d,v=1.,f=420,sp=.35): t=tt(d); l=sum(np.sin(tau*sp*k*t+k*2.1)/k for k in (1,2,3.3)); a=.55+.25*l; return np.stack([bp(noise(len(t)),f*(1+.5*np.roll(l,o)),1.3)*np.roll(a,o) for o in (0,9000)],1)*v*.7*adsr(d,min(.3,d/4),r=min(.4,d/4))[:,None]
def suck(d=.6,v=1.): t=tt(d); u=t/d; y=bp(noise(len(t)),6000*(.06**(1-u)),1.)*u**3; return np.stack([y,np.roll(y,200)],1)*v*adsr(d,.01,r=.006)[:,None]
def mkir(d,pre=.012,fc=9000,lo=.35,seed=3):
    r=np.random.default_rng(seed); n=int((d+pre)*SR); t=np.arange(n)/SR; o=r.standard_normal((n,2))*np.exp(-6.9*np.maximum(0,t-pre)/d)[:,None]*(t>=pre)[:,None]; o=lp(o,fc*np.exp(-t*2.2/d)+500); o=hp(o,170); k=int(pre*SR)+(np.array([0,.0043,.0091,.0137,.0211,.0293,.041])*SR).astype(int); o[k]+=r.standard_normal((len(k),2))*2.2; return o/np.sqrt((o**2).sum(0).mean())
def conv(x,ir): return signal.fftconvolve(x,ir,axes=0)[:len(x)]

def crash(v=1.,d=2.4): t=tt(d); o=[]
def crash(v=1.,d=2.4):
    t=tt(d); f=(2890.,3730.,4610.,5870.,7230.,8810.,10350.); return np.stack([(hp(noise(len(t)),4200)*.8+sum(np.sin(tau*k*(1+.003*c)*t+i*c)*.16 for i,k in enumerate(f)))*(np.exp(-t*2.3)+.8*np.exp(-t/.03)) for c in (1,2)],1)*v*.42*adsr(d,.0008,r=.4)[:,None]
def cloth(d=.5,v=1.): t=tt(d); return bp(noise(len(t)),900+700*np.sin(t*21),.7)*np.sin(3.1416*t/d)**1.4*(.6+.4*np.sin(t*57))*v*.8
