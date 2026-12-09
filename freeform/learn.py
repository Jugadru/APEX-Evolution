"""Freeform candidates with identical observations; no fixture access in fitting."""
import numpy as np
from scipy.optimize import least_squares
from scipy.interpolate import RBFInterpolator, BSpline
from discovery.fit import grid, fit, predict

def poly(u,v):return np.column_stack([np.ones_like(u),u,v,u*v,u*u,v*v])

def radial(p,u,v):
    z=poly(u,v)@p[:6]
    for a,x,y,s,t in np.reshape(p[6:],(-1,5)):z+=a*np.exp(-((u-x)/s)**2-((v-y)/t)**2)
    return z

def nonlinear(obs,count,lam):
    u,v,z=obs; a=poly(u,v);p=np.linalg.lstsq(a,z,rcond=None)[0];r=z-a@p
    # Fit centers and widths, not the target family parameters.
    for _ in range(count):
        i=np.argmax(abs(r));p=np.r_[p,r[i],u[i],v[i],.16,.16];r=z-radial(p,u,v)
    lo=[-4]*6+[-2,0,0,.025,.025]*count;hi=[4]*6+[2,1,1,.8,.8]*count
    def residual(p):return np.r_[radial(p,u,v)-z,np.sqrt(lam)*p[6::5]]
    q=least_squares(residual,np.clip(p,np.array(lo)+1e-9,np.array(hi)-1e-9),bounds=(lo,hi),max_nfev=250,ftol=1e-11,gtol=1e-11,xtol=1e-11)
    return q.x

def hierarchical(obs,val):
    """Additive nested spline enrichment, NOT a truncated hierarchical basis."""
    u,v,z=obs; x,y,w=val; base=fit((('poly',3),('poly',3)),obs);c=predict(base,u,v);d=predict(base,x,y)
    blocks=[];evals=[];fn=lambda u,v:predict(base,u,v)
    for level in (2,4,8):
        knots=[0]*4+list(np.arange(1,level)/level)+[1]*4;b=BSpline(knots,np.eye(len(knots)-4),3)
        def matrix(u,v,b=b):return np.einsum('ij,ik->ijk',b(u),b(v)).reshape(len(u),-1)
        A,B=matrix(u,v),matrix(x,y);r=z-fn(u,v);score=abs(A.T@r)/np.maximum(np.linalg.norm(A,axis=0),1e-12);ids=np.argsort(score)[-min(8,A.shape[1]):]
        blocks.append((matrix,ids));D=np.column_stack([m(u,v)[:,i] for m,i in blocks]);coef=np.linalg.lstsq(np.vstack([D,np.eye(D.shape[1])*1e-5]),np.r_[z-c,np.zeros(D.shape[1])],rcond=1e-10)[0]
        def fn(u,v,blocks=tuple(blocks),coef=coef):return predict(base,u,v)+np.column_stack([m(u,v)[:,i] for m,i in blocks])@coef
        evals.append((f'hier-{level}',fn))
    return evals

def candidates(obs,val):
    u,v,z=obs;x,y,w=val;out=[]
    base=fit((('poly',3),('poly',3)),obs);out.append(('bicubic',lambda u,v:predict(base,u,v)))
    for name,fn in hierarchical(obs,val):out.append((name,fn))
    for ep in (3.,5.,8.,12.):
        for lam in (0.,1e-8,1e-5,1e-3):
            q=RBFInterpolator(np.column_stack([u,v]),z,kernel='gaussian',epsilon=ep,smoothing=lam,degree=1)
            out.append((f'rbf-{ep}-{lam}',lambda u,v,q=q:q(np.column_stack([u,v]))))
    for n in (1,2):
        for lam in (0.,1e-6,1e-4):
            p=nonlinear(obs,n,lam);out.append((f'learned-{n}-{lam}',lambda u,v,p=p:radial(p,u,v)))
    return out

def select(obs,val):
    """Select by validation max error, never the dense oracle."""
    x,y,w=val;rows=[(name,fn,float(np.max(abs(fn(x,y)-w)))) for name,fn in candidates(obs,val)]
    return min(rows,key=lambda r:r[2]),rows
