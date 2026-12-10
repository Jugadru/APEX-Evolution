"""Second frozen THB region experiment, redistributing the same 246 readings."""
import numpy as np,json,sys
from discovery.fit import grid
from representation.fit import spline
from information.fit import choose_sites,ridge


def study(seed,regression=False):
    rng=np.random.default_rng(seed);a=grid(13,9);v=grid(12,8,True);p=grid(24,16,True);d=grid(121,65);boxes=[(x,x+.75,y,y+.75) for x in (0,.125,.25) for y in (0,.125,.25)];blocks=[tuple(spline(b)(*q) for q in (a,v,p,d)) for b in boxes];rows=[]
    for i in range(8+(0 if regression else 2)):
        true=int(rng.integers(len(boxes)));A,V,P,Q=blocks[true];c=.7+rng.uniform(-.1,.1,A.shape[1]);z,y,pz,truth=A@c,V@c,P@c,Q@c;family='in-basis'
        if i>=8:
            u0,v0=rng.uniform(.2,.8,2);s,t=rng.uniform(.08,.18,2);f=lambda u,v:.7+.13*np.exp(-((u-u0)/s)**2-((v-v0)/t)**2);z,y,pz,truth=[f(*xy) for xy in (a,v,p,d)];family='gaussian';true=None
        row=dict(id=i,family=family,truth=true,readings=246);idx=np.random.default_rng(seed+100+i).permutation(96);fit_idx,check=idx[:48],idx[48:]
        for mode in ('original','redistributed'):
            fits=[];scores=[]
            for j,(M,N,W,T) in enumerate(blocks):
                if mode=='redistributed':M=np.vstack([M,N[fit_idx]]);w=np.r_[z,y[fit_idx]];Nv=N[check];yv=y[check]
                else:w=z;Nv=N;yv=y
                c0=ridge(M,w,1e-8 if mode=='redistributed' else 1e-5);score=float(np.sqrt(np.mean((Nv@c0-yv)**2)));scores.append(score);fits.append((M,w,Nv,yv,c0,W,T))
            j=int(np.argmin(scores));M,w,Nv,yv,c0,W,T=fits[j];ids=choose_sites(M,W,Nv,yv-Nv@c0,33,'leverage');X=np.vstack([M,W[ids]]);q=np.r_[w,pz[ids]];cf=ridge(X,q,0);rank=int(np.linalg.matrix_rank(X));err=float(max(abs(T@cf-truth)));val=float(max(abs(Nv@cf-yv)));row[mode]=dict(chosen=j,rank=rank,controls=X.shape[1],error=err,validation=val,passed=bool(rank==X.shape[1] and err<=1e-4 and val<=5e-5))
        rows.append(row)
    return rows
if __name__=='__main__':print(json.dumps(study(int(sys.argv[1]),len(sys.argv)>2),indent=2))
