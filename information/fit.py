"""Equal-budget design, identifiable spline directions and sensor calibration."""
import numpy as np
from scipy.linalg import qr
from scipy.optimize import least_squares
from certified.thb import hierarchy
from robust.thb import tensor
from certified.selection import design
from discovery.fit import grid
from freeform.bench import cases,truth


def ridge(A,y,lam):
    # Ridge in column-normalized coordinates; constant direction not special here.
    scale=np.maximum(np.linalg.norm(A,axis=0),1e-12);B=A/scale
    U,s,V=np.linalg.svd(B,full_matrices=False)
    w=np.divide(s,s*s+lam,out=np.zeros_like(s),where=(s*s+lam)>1e-24)
    return (V.T@(w*(U.T@y)))/scale


def choose_sites(A,pool,probes,residual,n,mode):
    """No pool values available; residual from separately purchased probes."""
    if mode=='fixed':return np.linspace(0,len(pool)-1,n,dtype=int)
    G=A.T@A+1e-8*np.eye(A.shape[1]);remaining=np.ones(len(pool),bool);ids=[]
    # Correlation of probe residual with basis supports, not unmeasured target.
    signal=abs(pool@(probes.T@residual));signal/=max(signal.max(),1e-15)
    for _ in range(n):
        L=np.einsum('ij,jk,ik->i',pool,np.linalg.inv(G),pool);L/=max(L.max(),1e-15)
        score=L*(1+2*signal) if mode=='hybrid' else L
        i=int(np.argmax(np.where(remaining,score,-1)));ids.append(i);remaining[i]=False;G+=np.outer(pool[i],pool[i])
    return np.array(ids)


def spline_study(seed):
    rng=np.random.default_rng(seed);b,C,L=hierarchy();D=lambda u,v:tensor(b,u,v)@C
    a=grid(13,9);v=grid(12,8,True);p=grid(24,16,True);q=grid(121,65)
    A,V,P,Q=map(lambda x:D(*x),(a,v,p,q));rows=[]
    for i in range(10):
        if i<6:
            c=rng.uniform(-.12,.12,len(L))+.7;z,y,pz,g=A@c,V@c,P@c,Q@c;family='thb'
        else:
            t=cases(seed+i)[-1 if i%2 else 0];f=lambda xy:np.array([truth(t,x,y) for x,y in zip(*xy)]);z,y,pz,g=map(f,(a,v,p,q));family='gaussian'
        initial=np.linalg.lstsq(A,z,rcond=1e-10)[0];res=y-V@initial;row=dict(id=i,family=family,initial_rank=int(np.linalg.matrix_rank(A)),initial_error=float(max(abs(Q@initial-g))),policies={})
        for mode in ('fixed','leverage','hybrid'):
            ids=choose_sites(A,P,V,res,33,mode);M=np.vstack([A,P[ids]]);w=np.r_[z,pz[ids]];rank=int(np.linalg.matrix_rank(M));s=np.linalg.svd(M,compute_uv=False)
            _,R,pivot=qr(M,mode='economic',pivoting=True);r=int(np.sum(abs(np.diag(R))>abs(R[0,0])*1e-10));keep=pivot[:r]
            options=[]
            for name,idx in [('full',np.arange(M.shape[1])),('identifiable',keep)]:
                for lam in (0.,1e-8,1e-5,1e-3):
                    c=np.zeros(M.shape[1]);c[idx]=ridge(M[:,idx],w,lam);options.append((float(max(abs(V@c-y))),name,lam,c))
            e,name,lam,c=min(options,key=lambda x:x[0]);err=float(max(abs(Q@c-g)));row['policies'][mode]=dict(rank=rank,controls=M.shape[1],condition=float(s[0]/max(s[-1],1e-300)),validation=e,model=name,lam=lam,error=err,passed=err<=1e-4,sites=ids.tolist(),readings=246)
        rows.append(row)
    return rows


def noisy_task(rng,mode='correlated',bias=.001):
    """Synthetic metrology: independent known zero calibration coupon per task."""
    c=np.r_[rng.uniform(.65,.75),rng.uniform(-.1,.1,5),rng.uniform(.1,.25),rng.uniform(-.2,-.08)]
    a=grid(13,9);v=grid(12,8,True);p=grid(24,16,True);q=grid(121,65);A,V,P,Q=map(lambda x:design(*x),(a,v,p,q));z=Q@c
    # Correlated spatial field shared across repeated readings, plus task offset.
    beta=rng.normal(0,.0004,3) if mode=='correlated' else np.zeros(3)
    def noise(xy,n):
        u,v=xy;field=beta[0]*np.sin(2*np.pi*u)+beta[1]*np.cos(2*np.pi*v)+beta[2]*u*v
        return bias+field+rng.normal(0,.001,(n,len(u)))
    obs=A@c+noise(a,3);val=V@c+noise(v,4);extra=P@c+noise(p,1)[0]
    # 24 known coupon readings, no spatial field on this separate calibrated sensor channel.
    anchor=bias+rng.normal(0,.001,24);offset=float(anchor.mean());X=np.tile(A,(3,1));y=obs.ravel();w=val.mean(0)
    initial=np.linalg.lstsq(X,y-offset,rcond=None)[0];ids=choose_sites(X,P,V,w-offset-V@initial,9,'hybrid');M=np.vstack([X,P[ids]]);Y=np.r_[y,extra[ids]]
    models={}
    for name,off in [('uncorrected',0.),('anchored',offset)]:
        coef=np.linalg.lstsq(M,Y-off,rcond=None)[0];rob=least_squares(lambda x:M@x-Y+off,coef,loss='soft_l1',f_scale=.001).x
        opts=[coef,rob];scores=[float(np.sqrt(np.mean((V@x-w+off)**2))) for x in opts];j=int(np.argmin(scores));x=opts[j];models[name]=dict(error=float(max(abs(Q@x-z))),method=j,coeff=x.tolist(),validation=scores[j])
    return dict(models=models,truth=c.tolist(),offset=offset,bias=bias,readings=768)


def uncertainty(seed_cal,seed_test):
    r=np.random.default_rng(seed_cal);cal=[noisy_task(r) for _ in range(39)];bound=sorted(x['models']['anchored']['error'] for x in cal)[37];r=np.random.default_rng(seed_test)
    groups={name:[noisy_task(r,mode,bias) for _ in range(20)] for name,mode,bias in [('matched','correlated',.001),('bias_shift','correlated',.004),('iid','iid',.001)]}
    # Unknown spatial field is deliberately outside correction model, retained as a limitation.
    return dict(calibration=cal,bound=bound,groups=groups)
