"""NEW SOUND EFFECTS, made from nothing (25 Dec 2026). python sfx_new.py OUT_FOLDER  -> one wav per sound (48 kHz stereo). Pure maths: no samples, no licences."""
import numpy as np, soundfile as sf, sys, os
from scipy import signal
SR=48000; R=np.random.default_rng(7); tau=2*np.pi
T=lambda d:np.arange(int(d*SR))/SR
def bp(x,a,b,o=2): return signal.sosfilt(signal.butter(o,[a,min(b,SR*.49)],'band',fs=SR,output='sos'),x)
def lp(x,a,o=2): return signal.sosfilt(signal.butter(o,a,'low',fs=SR,output='sos'),x)
def hp(x,a,o=2): return signal.sosfilt(signal.butter(o,a,'high',fs=SR,output='sos'),x)
def noise(d): return R.standard_normal(int(d*SR))
def env(d,a,r,p=1.): t=T(d); return np.clip(t/a,0,1)**p*np.clip((d-t)/r,0,1)**1.5
def put(o,x,at,g=1.):
    i=int(at*SR); n=min(len(x),len(o)-i)
    if n>0: o[i:i+n]+=g*x[:n]
def room(x,d=1.6,wet=.3,dark=3800,pre=.018):
    out=[]
    for k in range(2):
        r=np.random.default_rng(50+k); n=int(d*SR); ir=r.standard_normal(n)*np.exp(-6.2*np.arange(n)/n); ir=lp(hp(ir,140),dark); ir/=np.sqrt((ir**2).sum()); w=signal.fftconvolve(np.concatenate([np.zeros(int(pre*SR)),x]),ir); y=np.zeros(len(w)); y[:len(x)]+=x*(1-wet*.4); out.append(y+wet*w)
    return np.stack(out,1)
def modal(d,fs,ds,gs): t=T(d); return sum(g*np.sin(tau*f*t+k)*np.exp(-t/q) for k,(f,q,g) in enumerate(zip(fs,ds,gs)))
def conch():
    d=3.0; t=T(d); f=236*(1-.16*np.exp(-t/.13))*(1+.006*np.sin(tau*5.1*t)*np.clip(t-.6,0,1)); ph=np.cumsum(f)/SR*tau; br=np.clip(t/.35,0,1)
    x=sum(np.sin(k*ph+.3*k)*(1/k**(1.75-.5*br)) for k in range(1,15)); x=x+.7*bp(x,430,640)+.5*bp(x,950,1350)+.10*bp(noise(d),500,2600)*(1+.6*np.sin(ph)); return room(x*env(d,.16,.7),3.2,.55,3000)
def drum():
    d=2.6; o=np.zeros(int(d*SR))
    for a,g in((0,1.),(.62,.62),(1.24,1.)):
        e=1.15; t=T(e); f=58+52*np.exp(-t/.045); x=np.sin(tau*np.cumsum(f)/SR)*np.exp(-t/.34)+.42*modal(e,(172,241,318,402),(.16,.11,.08,.06),(1,.7,.5,.3))+.5*lp(noise(e),1500)*np.exp(-t/.018); put(o,np.tanh(1.5*x),a,g)
    return room(o,2.0,.35,2600)
def elephant():
    d=1.9; t=T(d); f=np.interp(t,[0,.12,.45,.9,1.35,d],[330,520,690,640,470,300])*(1+.035*np.sin(tau*31*t)+.02*lp(noise(d),40)*4); ph=np.cumsum(f)/SR*tau; gr=.62+.38*np.sin(tau*47*t+2*np.sin(tau*9*t))
    x=sum(np.sin(k*ph)/k**.85 for k in range(1,17))*gr; x=np.tanh(1.3*(bp(x,420,2900)+.35*bp(noise(d),900,4200)*gr))*env(d,.05,.5); lo=np.tanh(2*lp(sum(np.sin(tau*38*k*t+k)/k for k in range(1,9)),320))*env(d,.3,.7)*.45*(.7+.3*np.sin(tau*13*t)); return room(x+lo,2.2,.38,4200)
def armor():
    d=2.5; o=np.zeros(int(d*SR))
    for i,a in enumerate((.02,.58,1.14,1.70)):
        t=T(.3); put(o,np.sin(tau*np.cumsum(70+60*np.exp(-t/.02))/SR)*np.exp(-t/.07)+.5*lp(noise(.3),700)*np.exp(-t/.03),a,.9); put(o,bp(noise(.22),1200,5200)*env(.22,.03,.16),a+.05,.10)
        for k in range(7): put(o,modal(.28,R.uniform(2300,7800,4),(.05,.04,.03,.02),(1,.7,.5,.4)),a+.02+R.random()*.13,.055+.03*R.random())
    return room(o,.8,.16,5000)
def spear():
    d=1.7; o=np.zeros(int(d*SR)); put(o,bp(noise(.26),700,3600)*env(.26,.12,.12),0,.22); put(o,modal(.4,(392,1085,2130,3480),(.075,.05,.03,.02),(1,.8,.45,.25)),.24,.9); put(o,bp(noise(.06),1500,6000)*np.exp(-T(.06)/.01),.24,.3)
    t=T(.5); put(o,np.sin(tau*np.cumsum(62+75*np.exp(-t/.022))/SR)*np.exp(-t/.13)+.4*lp(noise(.5),500)*np.exp(-t/.05)+.35*modal(.5,(310,840),(.06,.04),(1,.5)),.78,1.); put(o,modal(.6,(4120,5630,7010),(.16,.11,.08),(1,.6,.4)),.79,.07); return room(o,1.1,.22,4500)
def heart():
    d=3.0; o=np.zeros(int(d*SR))
    for i,a in enumerate((.05,.95,1.78,2.52)):
        for b,f,g in((0,56,1.),(.20,68,.66)): t=T(.32); x=np.sin(tau*np.cumsum(f+46*np.exp(-t/.018))/SR); put(o,np.tanh(2.2*x)*np.exp(-t/.075)+.35*bp(noise(.32),120,420)*np.exp(-t/.03),a+b,g*(.8+.07*i))
    return room(o,.5,.10,900)
def startle():
    d=1.5; o=np.zeros(int(d*SR)); a=0.; g=.10
    for i in range(9): f=430+38*i; put(o,modal(.12,(f,f*1.52,f*2.3),(.035,.022,.014),(1,.6,.4))+.25*bp(noise(.12),1500,5000)*np.exp(-T(.12)/.006),a,.30+.07*i); a+=g; g*=.80
    put(o,modal(.5,(196,298,441,640),(.16,.10,.07,.05),(1,.7,.5,.35))+.6*bp(noise(.5),300,2600)*np.exp(-T(.5)/.02),a+.04,1.3)
    for k in range(9): put(o,modal(.5,R.uniform(3300,6900,3),(.14,.10,.07),(1,.6,.4)),a+.06+R.random()*.28,.05)
    return room(o,1.0,.22,5200)
def bowslip():
    d=2.2; o=np.zeros(int(d*SR)); n=int(SR/172); buf=R.uniform(-1,1,n); y=np.empty(int(.9*SR))
    for i in range(len(y)): y[i]=buf[i%n]; buf[i%n]=.4985*(buf[i%n]+buf[(i+1)%n])
    t=T(.9); put(o,np.interp(np.cumsum(1-.22*t),np.arange(len(y)),y)*np.exp(-t/.33),0,.75)
    for a,g,s in((.88,1.,1.),(1.08,.55,1.12),(1.21,.32,1.05),(1.30,.18,1.2)): put(o,modal(.35,(s*286,s*742,s*1490,s*2620),(.07,.05,.03,.02),(1,.7,.5,.3))+.35*lp(noise(.35),900)*np.exp(-T(.35)/.02),a,g)
    return room(o,1.8,.36,4000)
def chariot():
    d=2.8; t=T(d); o=lp(noise(d),190)*3.2*(.7+.3*np.sin(tau*5.2*t))*.35; cr=np.sin(tau*np.cumsum(610+130*np.sin(tau*1.3*t))/SR)*np.clip(np.sin(tau*1.3*t),0,1)**5; o+=.10*bp(np.tanh(4*cr),500,3200)
    for a in np.arange(0,d-.2,.52):
        for b,g in((0,1),(.13,.8),(.27,.95)): put(o,modal(.10,(190+R.random()*30,520,1180),(.03,.018,.01),(1,.6,.3))+.4*lp(noise(.10),1200)*np.exp(-T(.10)/.012),a+b,.55*g)
        for k in range(5): put(o,modal(.35,R.uniform(3000,6200,3),(.10,.07,.05),(1,.6,.4)),a+R.random()*.4,.055)
    return room(o*env(d,.5,.8),1.2,.22,4500)
def glow():
    d=4.0; t=T(d); o=np.zeros(int(d*SR)); f0=277.2; o+=modal(d,(f0,f0*2.71,f0*5.15,f0*8.2),(1.9,1.2,.7,.4),(1,.45,.22,.10))*(1+.18*np.sin(tau*3.1*t))*np.clip(t/.02,0,1)*.6
    for i,m in enumerate((0,7,12,16,19,24)): f=f0*2*2**(m/12); put(o,modal(1.8,(f,f*2.76),(.62,.26),(1,.22))*np.clip(T(1.8)/.004,0,1),.25+.17*i,.13)
    tn=sum(np.sin(tau*f0/2*k*t+k)*(1/k**.9)*(.5+.5*np.sin(tau*(.21+.07*k)*t+k*1.3)) for k in range(1,17)); return room(o+.10*tn*env(d,1.2,1.5),3.4,.5,6500)
def breath():
    d=1.8; o=np.zeros(int(d*SR)); t=T(.75); put(o,(bp(noise(.75),900,2600)+.5*bp(noise(.75),3200,5200))*env(.75,.5,.12)*(.75+.25*np.sin(tau*8.5*t)),0,.9); t=T(.16); put(o,np.sin(tau*np.cumsum(330-210*np.clip(t/.09,0,1))/SR)*env(.16,.02,.08),.86,.45); t=T(.7); put(o,bp(noise(.7),420,1500)*env(.7,.09,.55)*(.8+.2*np.sin(tau*7*t)),1.08,.7); return room(o,.4,.08,5000)
def wake():
    d=3.4; t=T(d); b=modal(2.2,(196,196*2.71,196*5.1,1470),(1.2,.8,.5,.4),(1,.5,.3,.15))[::-1]; o=np.zeros(int(d*SR)); put(o,b*np.linspace(0,1,len(b))**1.4,0,.8); wd=bp(noise(d),260,900)*(.5+.5*np.sin(tau*.33*t-1.2)); o+=.30*wd*env(d,1.8,1.)
    for a,f in((2.2,2900),(2.36,3300),(2.62,2700),(2.74,3150),(2.86,3500)): tt=T(.11); put(o,np.sin(tau*np.cumsum(f+700*np.sin(tau*13*tt))/SR)*env(.11,.02,.06),a,.13)
    return room(o,2.0,.36,5200)
def flute():
    d=4.2; t=T(d); f=np.interp(t,[0,.9,1.12,1.9,2.1,2.9,3.15,d],[440,440,523.3,523.3,493.9,493.9,392,392]); f=f*(1+.007*np.sin(tau*5.2*t)*np.clip((t%1)*2,0,1)); ph=np.cumsum(f)/SR*tau; a=(.8+.2*np.sin(tau*.6*t))*env(d,.18,1.0); x=(np.sin(ph)+.26*np.sin(2*ph+.4)+.10*np.sin(3*ph)+.04*np.sin(4*ph)); br=bp(noise(d),700,3800)*(.5+.5*np.sin(ph)); return room((x+.11*br)*a,2.8,.42,5200)
def crowd():
    d=3.4; t=T(d); o=np.zeros(int(d*SR))
    for i in range(34):
        f=R.uniform(88,175); dd=R.uniform(.4,1.3); tt=T(dd); v=sum(np.sin(tau*f*k*tt*(1+.01*np.sin(tau*4*tt+i))+k)/k for k in range(1,14)); a,b=R.uniform(420,760),R.uniform(1000,1900); put(o,(bp(v,a*.85,a*1.15)+.5*bp(v,b*.9,b*1.1))*env(dd,.12,.3)*(.6+.4*np.sin(tau*R.uniform(3,5)*tt+i)),R.uniform(0,d-.4),R.uniform(.3,1))
    o=lp(o,2100)*env(d,.7,1.); o+=.25*bp(noise(d),200,900)*env(d,.8,1.); return room(o,2.2,.6,2200)
ALL=[('01_waking','Waking in another time',wake,'c1'),('02_crowd','Army murmur, far away',crowd,'c2'),('03_conch','War conch',conch,'c2'),('04_elephant','Elephant call',elephant,'c2'),('05_armor_steps','Old soldier walks up',armor,'c3'),('06_startle','Startled! (damru and bells)',startle,'c3'),('07_breath','Shaky breath and gulp',breath,'c5'),('08_spear','Spear into your hands',spear,'c7'),('09_heartbeat','Heartbeat',heart,'c7'),('10_chariot','Golden chariot rolls in',chariot,'c10'),('11_bow_falls','Bow slips and falls',bowslip,'c13'),('12_glow','Krishna turns: glow',glow,'c15'),('13_flute','Calm after fear: flute',flute,'c16'),('14_drums','You stay: war drums',drum,'c20')]
def make_all(out):
    os.makedirs(out,exist_ok=True); r=[]
    for n,l,f,c in ALL:
        x=hp(f().T,38).T; e=np.sqrt(signal.fftconvolve((x**2).mean(1),np.ones(9600)/9600,'same').clip(0)).max(); x=x*min(.16/e,.80/abs(x).max()); k=int(.25*SR); x[-k:]*=np.linspace(1,0,k)[:,None]; sf.write(f'{out}/{n}.wav',x,SR,subtype='PCM_24'); r.append((n,l,len(x)/SR,abs(x).max(),e))
    return r
if __name__=='__main__':
    for q in make_all(sys.argv[1]): print(q[0],round(q[2],1),'s peak',round(q[3],2))
