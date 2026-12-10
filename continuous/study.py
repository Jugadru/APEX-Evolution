"""Continuous variable projection and equal-budget synthetic acquisition studies."""
import numpy as np
from scipy.optimize import least_squares
from discovery.fit import grid
from spectral.study import block,spectral
from freeform.learn import poly
from freeform.oracle import sampled_jumps
from freeform.legacy_check import original_estimate
from representation.fit import spline
from information.fit import choose_sites,ridge
from certified.selection import design


def variable_projection(obs,val):
    u,v,z=obs;x,y,w=val;keys=[(k,l) for k in np.arange(1,12.01,.5) for l in np.arange(1,12.01,.5)]
    P=poly(u,v);A=P;Q=np.linalg.qr(P,mode='reduced')[0];pool=[block(u,v,*k) for k in keys];chosen=[];rows=[]
    def matrix(u,v,q):return np.column_stack([poly(u,v)]+[block(u,v,*k) for k in np.reshape(q,(-1,2))])
    def fit(q):
        M=matrix(u,v,q);c=np.linalg.lstsq(M,z,rcond=1e-11)[0];return M@c-z,c
    for order in (1,2):
        if order==1:res=z-P@np.linalg.lstsq(P,z,rcond=None)[0];Q=np.linalg.qr(P,mode='reduced')[0]
        else:res=-fit(chosen)[0];Q=np.linalg.qr(matrix(u,v,chosen),mode='reduced')[0]
        scores=[]
        for B in pool:
            D=B-Q@(Q.T@B);scores.append(np.linalg.norm(D@np.linalg.lstsq(D,res,rcond=1e-9)[0]))
        trials=[]
        for i in np.argsort(scores)[-6:]:
            init=np.r_[chosen,keys[i]];r=least_squares(lambda q:fit(q)[0],init,bounds=(.5,12.5),max_nfev=100,ftol=1e-11,gtol=1e-11,xtol=1e-11);q=r.x;c=fit(q)[1]
            f=lambda a,b,q=q,c=c:matrix(a,b,q)@c
            trials.append((float(max(abs(f(x,y)-w))),q.tolist(),f,bool(r.success)))
        best=min(trials,key=lambda t:t[0]);rows.extend(trials);chosen=best[1]
    best=min(rows,key=lambda t:t[0]+1e-10*len(t[1]));return best,len(rows)


def wave_study(seed):
    rng=np.random.default_rng(seed);a=grid(13,9);v=grid(12,8,True);p=rng.uniform(0,1,(2,33));xy=tuple(np.r_[x,y] for x,y in zip(a,p));d=grid(121,65);rows=[];meshes={}
    ts=[('historical',[(7.37,5.21,.04,0.,0.)])]
    for i in range(6):ts.append((f'fresh-{i}',[(float(rng.uniform(2.5,10.5)),float(rng.uniform(2.5,10.5)),float(rng.uniform(.015,.035)),*rng.uniform(-np.pi,np.pi,2)) for _ in range(1+i%2)]))
    def shape(terms,u,v):return .7+sum(a*np.sin(2*np.pi*k*u+p)*np.cos(2*np.pi*l*v+q) for k,l,a,p,q in terms)
    for key,terms in ts:
        f=lambda u,v,terms=terms:shape(terms,u,v);obs=(*xy,f(*xy));val=(*v,f(*v));ev,ks,b=spectral(obs,val);(e,fs,g,success),attempts=variable_projection(obs,val);s=[1/3,2/3]+[i/16 for i in range(1,16)];err=float(max(abs(g(*d)-f(*d))));c2=max(sampled_jumps(g,s,h=.001)+sampled_jumps(g,s,h=.0005)+original_estimate(g,s));rows.append(dict(id=key,truth=terms,frequency=fs,attempts=attempts,optimizer_success=success,readings=246,baseline=float(max(abs(b(*d)-f(*d)))),validation=e,dense=err,c2=c2,passed=bool(e<=5e-5 and err<=1e-4 and c2<=.003)));meshes[key]=(f,b,g)
    # Construct exact C2 compact bump in a gap of all purchased observations, including validation.
    sample=np.column_stack([np.r_[xy[0],v[0]],np.r_[xy[1],v[1]]]);gx,gy=grid(201,201,True);probe=np.column_stack([gx,gy]);from scipy.spatial import cKDTree
    dist=cKDTree(sample).query(probe)[0];dist=np.minimum(dist,np.min(np.column_stack([gx,gy,1-gx,1-gy]),axis=1));i=int(np.argmax(dist));center=probe[i];radius=float(dist[i]*.8);amp=.002
    # exact zero outside support; polynomial (1-r^2)^3 is C2 at boundary.
    delta=lambda q:amp*np.maximum(1-np.sum((q-center)**2,axis=1)/radius**2,0)**3
    from fractions import Fraction as F
    cx,cy=map(F,map(float,center));rr=F(radius)**2
    exact_no_support=all((F(float(x))-cx)**2+(F(float(y))-cy)**2>=rr for x,y in sample)
    hidden=dict(exact_no_support=exact_no_support,center=center.tolist(),radius=radius,observations=len(sample),max_observed_difference=float(max(delta(sample))),peak=float(delta(center[None,:])[0]),gate=.0001)
    return rows,meshes,hidden


def thb_discover(seed):
    rng=np.random.default_rng(seed);a=grid(13,9);v=grid(12,8,True);p=grid(24,16,True);d=grid(121,65)
    boxes=[(x,x+.75,y,y+.75) for x in (0,.125,.25) for y in (0,.125,.25)];Ds=[spline(b) for b in boxes];blocks=[tuple(D(*q) for q in (a,v,p,d)) for D in Ds];rows=[]
    for i in range(8):
        true=int(rng.integers(len(boxes)));A,V,P,Q=blocks[true];c=.7+rng.uniform(-.1,.1,A.shape[1]);z,y,truth=A@c,V@c,Q@c
        # Initial fit + purchased probes only. No pool values in region choice.
        scores=[]
        for j,(M,N,_,_) in enumerate(blocks):
            coef=ridge(M,z,1e-5);scores.append(float(np.sqrt(np.mean((N@coef-y)**2))))
        chosen=int(np.argmin(scores));row=dict(id=i,truth=true,chosen=chosen,scores=scores,readings=246)
        for label,j in [('fixed',4),('discovered',chosen),('oracle',true)]:
            M,N,W,T=blocks[j];ids=choose_sites(M,W,N,y-N@ridge(M,z,1e-5),33,'leverage');X=np.vstack([M,W[ids]]);q=np.r_[z,P[ids]@c];fit=ridge(X,q,0.);rank=int(np.linalg.matrix_rank(X));err=float(max(abs(T@fit-truth)));row[label]=dict(rank=rank,controls=X.shape[1],error=err,passed=bool(rank==X.shape[1] and err<=1e-4))
        rows.append(row)
    return rows


def bias_study(seed):
    rng=np.random.default_rng(seed);D=design(*grid(121,65));rows=[]
    for mode in ('matched','mismatched'):
        for i in range(12):
            u,v=rng.uniform(0,1,(2,256));M=design(u,v);c=np.r_[.7,rng.uniform(-.1,.1,5),.17,-.14];b=rng.uniform(-.003,.003,8);common=rng.uniform(-.0004,.0004,8);delta=rng.uniform(-.0005,.0005,8) if mode=='mismatched' else np.zeros(8)
            e=rng.normal(0,.001,(4,len(u)));plus=M@(c+b+common)+e[0];minus=M@(c-b+common)+e[1];third=M@(c+b+common)+e[2];coupon=M@(common+delta)+e[3]
            # 256+256+256 readings each. Reference channel independently known zero surface,
            # shares common field but not reversing term. Idealized sensor contract.
            def err(z):return float(max(abs(D@(np.linalg.lstsq(M,z,rcond=None)[0]-c))))
            rows.append(dict(mode=mode,id=i,readings=768,reversal=err((plus+minus)/2),third_scene=err((plus+third)/4+minus/2),coupon=err((plus+minus)/2-coupon)))
    return rows
