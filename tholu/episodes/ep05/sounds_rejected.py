# new sounds for this scene (only after Dinesh approves them): old whooshes, hits and drums are off
W_={}; [W_.setdefault((w['c'],re.sub(r"[^a-z']",'',w['r'].lower())),w['t0']) for w in TL['words']]
for k in('sfx','drum','amb'): D[k][:]=0; H[k][:]=0; R_[k][:]=0
KT.clear(); SF_=os.path.join(HERE_A,'..','sfx')
def fx_(n,c,w,off=0.,g=1.,b='sfx',to=None):
    y,_=sf.read(f'{SF_}/{n}.wav'); t=W_[(c,w)]+off
    if to: t1=W_[to]; m=int((t1-t)*SR); y=np.concatenate([y]*(m//len(y)+1))[:m]; f=int(.8*SR); y[:f]*=np.linspace(0,1,f)[:,None]; y[-f:]*=np.linspace(1,0,f)[:,None]
    i=int(t*SR); y=y[:X-i]*g*2.1; D[b][i:i+len(y)]+=y
fx_('01_waking','c1','in',-1.5,.9); fx_('02_crowd','c2','just',-.2,.55,'amb',('c5','i')); fx_('03_conch','c2','war',.2,.75); fx_('04_elephant','c2','start',.35,.8)
fx_('05_armor_steps','c3','you',-.5,.8); fx_('06_startle','c3','you',-.95,.8); fx_('07_breath','c4','say',.55,.75); fx_('07_breath','c5','lost',.55,.45)
fx_('08_spear','c7','he',-.45,.85); fx_('09_heartbeat','c7','hands',.0,.9); fx_('09_heartbeat','c8',"i'm",-.4,.6)
fx_('10_chariot','c10','across',-.3,.6); fx_('09_heartbeat','c12','hands',.35,.8); fx_('06_startle','c13','just',-.95,.5); fx_('11_bow_falls','c13','slips',-.05,1.)
fx_('07_breath','c14','this',.35,.6); fx_('12_glow','c15','around',-.5,.9); fx_('13_flute','c16','result',.5,.95); fx_('06_startle','c18','run',-.55,.55)
fx_('04_elephant','c19','elephants',.25,.5); fx_('09_heartbeat','c19','hands',-.2,.85); fx_('14_drums','c20','stay',.1,1.); fx_('03_conch','c21','and',-.6,.55); fx_('13_flute','c21','what',-.3,.35)
