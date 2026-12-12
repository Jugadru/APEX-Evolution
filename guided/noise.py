"""Paired simulated channels, estimate correlation from residuals without true rho."""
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
            c=np.r_[.7,rng.uniform(-.1,.1,5),.17,-.14];b=rng.uniform(-.003,.003,8);g=rng.uniform(-.0004,.0004,8);delta=rng.uniform(-.0005,.0005,8) if mismatch else np.zeros(8);rho=float(rng.uniform(.15,.9));e=rng.normal(0,.001,(3,256));noise=e.copy()
            for j in range(1,256):noise[:,j]=rho*noise[:,j-1]+np.sqrt(1-rho*rho)*e[:,j]
            noise+=rng.choice([-1,1],noise.shape)*.02*(rng.random(noise.shape)<.01);Y=np.array([M@(c+b+g),M@(c-b+g),M@(g+delta)])+noise
            def robust(A,y):
                p=np.linalg.lstsq(A,y,rcond=None)[0];o=least_squares(lambda x:A@x-y,p,loss='soft_l1',f_scale=.001,max_nfev=100);return o.x,bool(o.success)
            initial=[robust(M,y) for y in Y];res=np.array([y-M@p for y,(p,_) in zip(Y,initial)]);r=np.clip(res,-.003,.003);estimate=float(np.clip(np.sum(r[:,1:]*r[:,:-1])/max(np.sum(r[:,:-1]**2),1e-30),0,.95))
            row=dict(id=i,mismatch=mismatch,readings=768,rho=rho,estimated_rho=estimate,errors={})
            for name,rh in [('separate',0),('fixed',.8),('estimated',estimate)]:
                def W(x):return np.concatenate([x[:1]*np.sqrt(1-rh*rh),x[1:]-rh*x[:-1]],axis=0)/np.sqrt(1-rh*rh)
                C=[robust(W(M),W(y)) for y in Y];p=(C[0][0]+C[1][0])/2-C[2][0];row['errors'][name]=dict(error=float(max(abs(Q@(p-c)))),success=all(t[1] for t in C))
            rows.append(row)
    return rows
