"""Paired three-channel robust contrast, identical observations for every estimator."""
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
            c=np.r_[.7,rng.uniform(-.1,.1,5),.17,-.14];b=rng.uniform(-.003,.003,8);g=rng.uniform(-.0004,.0004,8);delta=rng.uniform(-.0005,.0005,8) if mismatch else np.zeros(8)
            noise=rng.normal(0,.001,(3,256));noise+=rng.choice([-1,1],noise.shape)*.02*(rng.random(noise.shape)<.01)
            Y=np.array([M@(c+b+g),M@(c-b+g),M@(g+delta)])+noise
            def fit(y,loss='linear',scale=.001):
                p=np.linalg.lstsq(M,y,rcond=None)[0]
                if loss=='linear':return p,True
                opt=least_squares(lambda x:M@x-y,p,loss=loss,f_scale=scale,max_nfev=100);return opt.x,bool(opt.success)
            row=dict(id=i,mismatch=mismatch,readings=768,methods={})
            for method in ('linear','separate','contrast'):
                if method=='contrast':p,ok=fit((Y[0]+Y[1])/2-Y[2],'soft_l1',.001225)
                else:
                    C=[fit(y,'linear' if method=='linear' else 'soft_l1') for y in Y];p=(C[0][0]+C[1][0])/2-C[2][0];ok=all(x[1] for x in C)
                row['methods'][method]=dict(error=float(max(abs(Q@(p-c)))),success=ok)
            rows.append(row)
    return rows
