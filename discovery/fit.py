"""Model selection on observed samples only; no target or QA access."""
import json, numpy as np
from pathlib import Path
from scipy.interpolate import BSpline
P=json.loads(Path(__file__).with_name('protocol.json').read_text())
def basis(spec,x,der=0):
    kind,n=spec[:2]; x=np.asarray(x); cols=[]
    if kind=='spline':
        knots=[0]*4+list(n)+[1]*4
        b=BSpline(knots,np.eye(len(knots)-4),3)
        return b(x,nu=der)
    degree=n if kind=='poly' else 3
    for k in range(degree+1):
        cols.append(np.zeros_like(x) if k<der else np.prod(range(k-der+1,k+1))*x**(k-der))
    if kind=='harmonic':
        w=2*np.pi*n
        cols.extend([w**der*np.sin(w*x+der*np.pi/2),w**der*np.cos(w*x+der*np.pi/2)])
    return np.stack(cols,axis=-1)
def design(spec,u,v,du=0,dv=0):
    a,b=basis(spec[0],u,du),basis(spec[1],v,dv)
    return np.einsum('...i,...j->...ij',a,b).reshape(len(a),-1)
def grid(n,m,mid=False):
    x=(np.arange(n)+.5)/n if mid else np.linspace(0,1,n)
    y=(np.arange(m)+.5)/m if mid else np.linspace(0,1,m)
    return tuple(a.ravel() for a in np.meshgrid(x,y,indexing='ij'))
def fit(spec,obs,lam=0.):
    u,v,z=obs; a=design(spec,u,v)
    if lam:
        # Penalize curvature, not intercept or linear terms.
        g,h=grid(9,9); d=np.vstack([design(spec,g,h,2,0),design(spec,g,h,0,2),design(spec,g,h,1,1)])
        a=np.vstack([a,np.sqrt(lam/len(g))*d]);z=np.r_[z,np.zeros(len(d))]
    c,_,rank,_=np.linalg.lstsq(a,z,rcond=1e-11)
    if rank!=a.shape[1]: raise ValueError('rank deficient')
    return dict(spec=spec,coeff=c.tolist(),ridge=lam)
def predict(model,u,v,du=0,dv=0):return design(model['spec'],np.asarray(u),np.asarray(v),du,dv)@model['coeff']
def errors(model,obs):return float(np.max(np.abs(predict(model,*obs[:2])-obs[2])))
def discover(obs,val,prior=None):
    traces=[]; best=None; cache=set()
    def attempt(spec,lam=0.):
        nonlocal best
        key=json.dumps([spec,lam]);
        if key in cache:return None
        cache.add(key)
        try:m=fit(spec,obs,lam)
        except ValueError:return None
        e=errors(m,val);m['validation_error']=e;m['training_error']=errors(m,obs);traces.append(dict(spec=spec,ridge=lam,error=e,controls=len(m['coeff'])))
        if best is None or e<best['validation_error']:best=m
        return m
    def accepted(m):return m is not None and m['validation_error']<=P['fit_margin']
    if prior:
        m=attempt(prior)
        if accepted(m):return m,traces
    for p in P['degrees']:
        m=attempt((('poly',p),('poly',3)))
        if accepted(m):return m,traces
    for p in (3,5,7):
        m=attempt((('poly',3),('poly',p)))
        if accepted(m):return m,traces
    for f in P['harmonics']:
        for spec in ((('harmonic',f),('poly',3)),(('poly',3),('harmonic',f))):
            m=attempt(spec)
            if accepted(m):return m,traces
    # Adaptive knot insertion driven by largest validation residual in each direction.
    knots=[[],[]]; spec=(('spline',()),('spline',()));m=attempt(spec)
    for _ in range(P['max_knots']):
        if accepted(m):return m,traces
        if m is None:break
        residual=np.abs(predict(m,*val[:2])-val[2]); options=[]
        for axis in (0,1):
            if len(knots[axis])>= (7 if axis==0 else 4):continue
            # Restrict to observed coordinate grid; avoid crowded knots.
            n=P['fit_u'] if axis==0 else P['fit_v']; pool=[i/(n-1) for i in range(1,n-1) if min(abs(i/(n-1)-k) for k in [0,1]+knots[axis])>=1/(n-1)-1e-10]
            if not pool:continue
            for k in pool:
                new=[list(q) for q in knots];new[axis]=sorted(new[axis]+[k]);candidate=attempt(tuple(('spline',tuple(q)) for q in new))
                if candidate:options.append((candidate['validation_error'],new,candidate))
        if not options:break
        _,knots,m=min(options,key=lambda x:x[0])
    if accepted(m):return m,traces
    # Regularization comparison uses the same observed validation set.
    spec=best['spec']
    for lam in P['ridge'][1:]:attempt(spec,lam)
    return best,traces
