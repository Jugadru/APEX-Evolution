"""Equal observation budget: joint region design, hidden features, common bias."""
import numpy as np
from discovery.fit import grid
from representation.fit import spline
from information.fit import choose_sites,ridge
from certified.selection import design


def region(seed,reg=False):
    rng=np.random.default_rng(seed);a=grid(13,9);v=grid(12,8,True);p=grid(24,16,True);d=grid(121,65);boxes=[(x,x+.75,y,y+.75) for x in (0,.125,.25) for y in (0,.125,.25)];blocks=[tuple(spline(b)(*q) for q in (a,v,p,d)) for b in boxes];rows=[]
    for i in range(8+(0 if reg else 2)):
        true=int(rng.integers(len(boxes)));A,V,P,Q=blocks[true];c=.7+rng.uniform(-.1,.1,A.shape[1]);z,y,pz,g=A@c,V@c,P@c,Q@c
        if i>=8:
            u0,v0=rng.uniform(.2,.8,2);s,t=rng.uniform(.08,.18,2);f=lambda u,v:.7+.13*np.exp(-((u-u0)/s)**2-((v-v0)/t)**2);z,y,pz,g=[f(*xy) for xy in (a,v,p,d)];true=None
        idx=np.random.default_rng(seed+100+i).permutation(96);fit,check=idx[:48],idx[48:];w=np.r_[z,y[fit]];yv=y[check];models=[(np.vstack([M,N[fit]]),N[check],W,T) for M,N,W,T in blocks]
        pilot=[float(np.sqrt(np.mean((N@ridge(M,w,1e-8)-yv)**2))) for M,N,W,T in models];j=int(np.argmin(pilot));M,N,W,T=models[j];old=choose_sites(M,W,N,yv-N@ridge(M,w,1e-8),33,'leverage')
        # Common design over every region. No unpurchased pool values used.
        G=[np.linalg.inv(M.T@M+1e-8*np.eye(M.shape[1])) for M,N,W,T in models];rem=np.ones(len(p[0]),bool);ids=[]
        for _ in range(33):
            scores=[]
            for inv,(_,_,W,_) in zip(G,models):
                h=np.einsum('ij,jk,ik->i',W,inv,W);scores.append(h/max(h.max(),1e-15))
            k=int(np.argmax(np.where(rem,np.mean(scores,axis=0),-1)));ids.append(k);rem[k]=False
            for m,(_,_,W,_) in enumerate(models):
                t=G[m]@W[k];G[m]-=np.outer(t,t)/(1+W[k]@t)
        def evaluate(j,ids):
            M,N,W,T=models[j];X=np.vstack([M,W[ids]]);coef=ridge(X,np.r_[w,pz[ids]],0);rank=int(np.linalg.matrix_rank(X));val=float(max(abs(N@coef-yv)));return dict(chosen=j,rank=rank,controls=X.shape[1],validation=val,error=float(max(abs(T@coef-g))))
        baseline=evaluate(j,old);opts=[evaluate(k,ids) for k in range(9)];eligible=[r for r in opts if r['rank']==r['controls']];selected=min(eligible or opts,key=lambda r:r['validation']);row=dict(id=i,truth=true,readings=246,baseline=baseline,joint=selected,sites=ids)
        for r in (baseline,selected):r['passed']=bool(r['rank']==r['controls'] and r['validation']<=5e-5 and r['error']<=1e-4)
        rows.append(row)
    return rows


def hidden(seed):
    rng=np.random.default_rng(seed);a=np.column_stack(grid(13,9));v=np.column_stack(grid(12,8,True));obs=np.vstack([a,v]);pool=np.column_stack(grid(101,101));dist=np.min(np.sum((pool[:,None]-obs[None,:])**2,axis=2),axis=1);ids=[]
    for _ in range(33):
        i=int(np.argmax(dist));ids.append(i);dist=np.minimum(dist,np.sum((pool-pool[i])**2,axis=1))
    far=pool[ids];random=rng.uniform(0,1,(33,2));rows=[]
    # Fixed synthetic distribution: centers conditioned to be unobserved initially.
    for rad in (.015,.025,.035):
        centers=rng.uniform(rad,1-rad,(2000,2));d=np.min(np.sum((centers[:,None]-obs[None,:])**2,axis=2),axis=1);centers=centers[d>=rad**2][:100]
        for c in centers:
            peak=lambda pts:float(max(.002*np.maximum(1-np.sum((pts-c)**2,axis=1)/rad**2,0)**3))
            rows.append(dict(radius=rad,random=peak(random),farthest=peak(far),initial=peak(obs),readings=246))
    # Grid distance plus half-diagonal of grid spacing is a covering radius upper bound (numeric diagnostic).
    return dict(rows=rows,cover_upper=float(np.sqrt(dist.max())+np.sqrt(2)/200),far_sites=far.tolist())


def bias(seed):
    rng=np.random.default_rng(seed);Q=design(*grid(121,65));pool=design(*grid(24,16,True));rows=[]
    for mismatch in (False,True):
        for i in range(12):
            c=np.r_[.7,rng.uniform(-.1,.1,5),.17,-.14];b=rng.uniform(-.003,.003,8);g=rng.uniform(-.0004,.0004,8);delta=rng.uniform(-.0005,.0005,8) if mismatch else np.zeros(8);r={}
            # 256/256/256 random vs D-optimal repeated design, or 192/192/384 allocation.
            for name,counts,optimal in [('random',(256,256,256),False),('designed',(256,256,256),True),('reference_heavy',(192,192,384),True)]:
                mats=[]
                for n in counts:
                    if optimal:
                        G=np.eye(8)*1e-8;ids=[]
                        for _ in range(n):
                            inv=np.linalg.inv(G);k=int(np.argmax(np.einsum('ij,jk,ik->i',pool,inv,pool)));ids.append(k);G+=np.outer(pool[k],pool[k])
                        mats.append(pool[ids])
                    else:mats.append(design(*rng.uniform(0,1,(2,n))))
                A,B,C=mats;plus=A@(c+b+g)+rng.normal(0,.001,len(A));minus=B@(c-b+g)+rng.normal(0,.001,len(B));ref=C@(g+delta)+rng.normal(0,.001,len(C));fit=lambda M,y:np.linalg.lstsq(M,y,rcond=None)[0];estimate=(fit(A,plus)+fit(B,minus))/2-fit(C,ref);r[name]=float(max(abs(Q@(estimate-c))))
            rows.append(dict(id=i,mismatch=mismatch,readings=768,errors=r))
    return rows
