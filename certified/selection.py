"""Fixed budget linear/robust selection and task-level split conformal calibration."""
import numpy as np
from scipy.optimize import least_squares
from discovery.fit import grid
from freeform.learn import poly

# Known dictionary; amplitudes and polynomial coefficients are unknown.
def design(u,v):
    return np.column_stack([poly(u,v),np.exp(-((u-.35)/.14)**2-((v-.62)/.16)**2),np.exp(-((u-.69)/.17)**2-((v-.33)/.13)**2)])
def task(rng,budget=768,bias=0):
    p=np.r_[rng.uniform(.65,.75),rng.uniform(-.1,.1,5),rng.uniform(.1,.25),rng.uniform(-.2,-.08)]
    u,v=grid(13,9);x,y=grid(12,8,True);A=design(u,v);V=design(x,y);g,h=grid(121,65);D=design(g,h);z=D@p
    # 3 repeats at fit sites, 4 validation, 33 extra sites: 768 readings.
    def noisy(M,n):
        e=rng.normal(0,.001,(n,len(M)));e+=rng.choice([-1,1],e.shape)*.02*(rng.random(e.shape)<.01);return M@p+e+bias
    a=noisy(A,3);b=noisy(V,4);X=np.tile(A,(3,1));Y=a.ravel();yval=np.median(b,axis=0)
    q,r=grid(24,16,True);pool=design(q,r);extra=noisy(pool,1)[0]
    # Only acquired entries of extra are supplied to either fitter. Simulation pre-generates noise for paired comparisons.
    fixed=np.linspace(0,len(pool)-1,33,dtype=int);G=X.T@X;remaining=np.ones(len(pool),bool);active=[]
    for _ in range(33):
        leverage=np.einsum('ij,jk,ik->i',pool,np.linalg.inv(G),pool);i=int(np.argmax(np.where(remaining,leverage,-1)));active.append(i);remaining[i]=False;G+=np.outer(pool[i],pool[i])
    def fit(ids):
        M=np.vstack([X,pool[ids]]);z0=np.r_[Y,extra[ids]];coef=np.linalg.lstsq(M,z0,rcond=None)[0];rob=least_squares(lambda c:M@c-z0,coef,loss='soft_l1',f_scale=.001).x
        models=[coef,rob];scores=[float(np.median(abs(V@c-yval))) for c in models];chosen=int(np.argmin(scores));errors=[float(max(abs(D@c-z))) for c in models]
        return dict(models=[c.tolist() for c in models],chosen=chosen,scores=scores,errors=errors,selected=errors[chosen])
    raw=3*len(A)+4*len(V)+len(active);assert raw<=budget
    result=fit(active);result.update(truth=p.tolist(),raw=raw,fixed=fit(fixed),sites=active);return result

def calibrate(seed,n=39):
    r=np.random.default_rng(seed);rows=[task(r) for _ in range(n)];k=int(np.ceil((n+1)*.95));return dict(n=n,k=k,bound=sorted(x['selected'] for x in rows)[k-1],rows=rows)
def evaluate(seed,cal,n=20):
    r=np.random.default_rng(seed);rows=[task(r) for _ in range(n)];shift=[task(r,bias=.001) for _ in range(n)];b=cal['bound'];return dict(rows=rows,shift=shift,bound=b,coverage=sum(x['selected']<=b for x in rows),shift_coverage=sum(x['selected']<=b for x in shift),selected_pass=sum(x['selected']<=1e-4 for x in rows),linear_pass=sum(x['errors'][0]<=1e-4 for x in rows),robust_pass=sum(x['errors'][1]<=1e-4 for x in rows),selected_mean=float(np.mean([x['selected'] for x in rows])),linear_mean=float(np.mean([x['errors'][0] for x in rows])),robust_mean=float(np.mean([x['errors'][1] for x in rows])))
