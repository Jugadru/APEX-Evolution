"""Synthetic targets; kept separate from fitting and selection."""
import numpy as np
from academy.geometry import tasks,reference,height
from discovery.fit import P,grid

def fixtures():
    r=np.random.default_rng(P['seed']); out=[]
    for t in tasks()[-2:]:out.append(dict(id=t['id'],family='legacy-wave',split='regression',old=t))
    for family in ('polynomial','local-knot','transverse-wave','gaussian'):
        splits=('ood',) if family=='gaussian' else ('train','validation','heldout')
        for s in splits:
            for i in range(2):out.append(dict(id=f'{family}-{s}-{i}',family=family,split=s,params=r.uniform(.8,1.2,5).tolist()))
    return out

def target(t,u,v):
    if 'old' in t:return np.array([height(reference(t['old'],float(x)),float(x),2*float(y)-1) for x,y in zip(u,v)])
    a,b,c,d,e=t['params']; z=.65+.12*a*u+.09*b*v+.1*c*u*v-.08*d*v*v
    if t['family']=='polynomial':return z+.3*e*u**5*v**2-.2*b*u**2*v**3
    if t['family']=='local-knot':return z+1.5*a*np.maximum(u-.5,0)**3-2*b*np.maximum(v-.375,0)**3+.4*u*v*np.maximum(u-.5,0)**3
    if t['family']=='transverse-wave':return z+.09*c*np.sin(2*np.pi*2*v)*(.5+u*u)
    return z+.25*np.exp(-((u-.43*a)**2+(v-.55*b)**2)/.016)
def observations(t):
    a=grid(P['fit_u'],P['fit_v']);b=grid(P['validation_u'],P['validation_v'],True)
    return (*a,target(t,*a)),(*b,target(t,*b))
