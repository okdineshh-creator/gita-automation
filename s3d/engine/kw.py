"""how loud every stem feels, section by section. run inside the episode folder after score.py"""
import numpy as np
from syn import *
from scipy.signal import lfilter
def kwt(x): 
    x=lfilter([1.53512485958697,-2.69169618940638,1.19839281085285],[1,-1.69065929318241,.73248077421585],x); return lfilter([1.,-2.,1.],[1,-1.99004745483398,.99007225036621],x)
if __name__=='__main__':
    Z=np.load('/tmp/stems.npz'); K={k:np.stack([kwt(Z[k][:,c].astype(float)) for c in (0,1)],1) for k in Z.files}; L=lambda x:-.691+10*np.log10((x**2).mean(0).sum()+1e-12)
    print('%-12s'%'section',' '.join('%5s'%k for k in Z.files))
    for a,c in ((0,1.05),(1.05,4.7),(5,9),(9,12.9),(12.9,14.7),(14.7,17.4),(17.5,20),(20,21.5),(21.5,23.5),(23.5,24.4),(24.5,25.5),(26,28),(28,31),(31,34.5),(34.5,35.6),(35.6,37.5),(37.5,39.5),(39.5,42),(42,46.5),(46.5,48)): print('%5.1f-%5.1f '%(a,c),' '.join('%5.0f'%L(K[k][int(a*SR):int(c*SR)]) for k in Z.files))
