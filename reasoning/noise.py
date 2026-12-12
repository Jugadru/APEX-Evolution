"""Robust feasible whitening with residual scale adaptation, paired observations."""
import numpy as np
from scipy.optimize import least_squares
from certified.selection import design
from discovery.fit import grid


def study(seed):
    rng=np.random.default_rng(seed);P=design(*grid(24,16,True));Q=design(*grid(121,65));G=np.eye(8)*1e-8;ids=[]
    for _ in range(256):
        j=int(np.argmax(np.einsum('ij,jk,ik->i',P,np.linalg.inv(G),P)));ids.append(j);G+=np.outer(P[j],P[j])
    M=P[ids];rows=[]
    for mismatch in (False,True):
        for i in range(12):
            c=np.r_[.7,rng.uniform(-.1,.1,5),.17,-.14];b=rng.uniform(-.003,.003,8);g=rng.uniform(-.0004,.0004,8);delta=rng.uniform(-.0005,.0005,8) if mismatch else np.zeros(8);rho=float(rng.uniform(.15,.9));sigma=float(rng.uniform(.0005,.002));e=rng.normal(0,sigma,(3,256));noise=e.copy()
            for j in range(1,256):noise[:,j]=rho*noise[:,j-1]+np.sqrt(1-rho*rho)*e[:,j]
            noise+=rng.choice([-1,1],noise.shape)*.02*(rng.random(noise.shape)<.01);Y=np.array([M@(c+b+g),M@(c-b+g),M@(g+delta)])+noise
            def fit(A,y,s):
                p=np.linalg.lstsq(A,y,rcond=None)[0];o=least_squares(lambda x:A@x-y,p,loss='soft_l1',f_scale=s,max_nfev=100);return o.x,bool(o.success)
            initial=[fit(M,y,.001) for y in Y];row=dict(id=i,mismatch=mismatch,rho=rho,sigma=sigma,readings=768,methods={})
            for mode in ('fixed','estimated','iterated'):
                C=initial;rh=.8;scale=.001;ok=all(t[1] for t in C)
                for _ in range(3 if mode=='iterated' else 1):
                    r=np.array([y-M@p for y,(p,_) in zip(Y,C)]);mad=max(float(np.median(abs(r-np.median(r)))*1.4826),1e-6)
                    if mode!='fixed':
                        clip=3*mad if mode=='iterated' else .003;v=np.clip(r,-clip,clip);rh=float(np.clip(np.sum(v[:,1:]*v[:,:-1])/max(np.sum(v[:,:-1]**2),1e-30),0,.95))
                    if mode=='iterated':scale=mad
                    def W(x):return np.concatenate([x[:1]*np.sqrt(1-rh*rh),x[1:]-rh*x[:-1]],axis=0)/np.sqrt(1-rh*rh)
                    C=[fit(W(M),W(y),scale) for y in Y];ok &= all(t[1] for t in C)
                p=(C[0][0]+C[1][0])/2-C[2][0];row['methods'][mode]=dict(error=float(max(abs(Q@(p-c)))),success=ok,rho=rh,scale=scale)
            rows.append(row)
    return rows
