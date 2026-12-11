"""Matched and misspecified AR(1) correlation; same three-channel observations."""
import numpy as np
from scipy.optimize import least_squares
from certified.selection import design
from discovery.fit import grid

def study(seed):
    rng=np.random.default_rng(seed);P=design(*grid(24,16,True));Q=design(*grid(121,65));G=np.eye(8)*1e-8;ids=[]
    for _ in range(256):
        i=int(np.argmax(np.einsum('ij,jk,ik->i',P,np.linalg.inv(G),P)));ids.append(i);G+=np.outer(P[i],P[i])
    M=P[ids];rows=[]
    for mismatch in (False,True):
        for i in range(12):
            c=np.r_[.7,rng.uniform(-.1,.1,5),.17,-.14];b=rng.uniform(-.003,.003,8);g=rng.uniform(-.0004,.0004,8);delta=rng.uniform(-.0005,.0005,8) if mismatch else np.zeros(8);rho=.8 if not mismatch else .3
            e=rng.normal(0,.001,(3,256));noise=e.copy()
            for j in range(1,256):noise[:,j]=rho*noise[:,j-1]+np.sqrt(1-rho*rho)*e[:,j]
            noise+=rng.choice([-1,1],noise.shape)*.02*(rng.random(noise.shape)<.01);Y=np.array([M@(c+b+g),M@(c-b+g),M@(g+delta)])+noise
            def whiten(x):return np.concatenate([x[:1]*.6,x[1:]-.8*x[:-1]],axis=0)/.6
            row=dict(id=i,mismatch=mismatch,readings=768,errors={})
            for name in ('linear','robust','gls','robust_gls'):
                A=whiten(M) if 'gls' in name else M;C=[];ok=True
                for y in Y:
                    y=whiten(y) if 'gls' in name else y;p=np.linalg.lstsq(A,y,rcond=None)[0]
                    if 'robust' in name:
                        o=least_squares(lambda x:A@x-y,p,loss='soft_l1',f_scale=.001,max_nfev=100);p=o.x;ok &= o.success
                    C.append(p)
                err=float(max(abs(Q@((C[0]+C[1])/2-C[2]-c))));row['errors'][name]=dict(error=err,success=bool(ok))
            rows.append(row)
    return rows
