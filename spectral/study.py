"""Frozen sparse spectral, rank-aware THB and differential sampling study."""
import numpy as np
from discovery.fit import grid
from representation.fit import fixtures,spline
from information.fit import choose_sites,ridge
from freeform.learn import poly
from certified.selection import design
from freeform.oracle import sampled_jumps
from freeform.legacy_check import original_estimate


def block(u,v,k,l):
    a=2*np.pi*k*u;b=2*np.pi*l*v
    return np.column_stack([np.sin(a)*np.sin(b),np.sin(a)*np.cos(b),np.cos(a)*np.sin(b),np.cos(a)*np.cos(b)])


def spectral(obs,val):
    u,v,z=obs;x,y,w=val;A=poly(u,v);keys=[(k,l) for k in range(1,13) for l in range(1,13)];blocks=[block(u,v,*key) for key in keys];chosen=[];opts=[]
    for step in range(4):
        c=np.linalg.lstsq(A,z,rcond=1e-11)[0];use=tuple(chosen)
        def fn(u,v,c=c,use=use):return np.column_stack([poly(u,v)]+[block(u,v,*k) for k in use])@c
        opts.append((float(max(abs(fn(x,y)-w))),use,fn))
        residual=z-A@c
        if step==3:break
        Q=np.linalg.qr(A,mode='reduced')[0];scores=[]
        for key,B in zip(keys,blocks):
            if key in chosen:scores.append(-1);continue
            D=B-Q@(Q.T@B);coef=np.linalg.lstsq(D,residual,rcond=1e-10)[0];scores.append(np.linalg.norm(D@coef))
        i=int(np.argmax(scores));chosen.append(keys[i]);A=np.column_stack([A,blocks[i]])
    return min(opts,key=lambda t:(t[0]+1e-12*len(t[1]),len(t[1])))


def waves(seed):
    rng=np.random.default_rng(seed);tasks=[]
    for s in (365996528,2890916586):
        tasks.extend((f'reg-{s}-{key}',f) for key,fam,f in fixtures(s) if fam=='wave-ood')
    for i in range(6):
        terms=[(int(rng.integers(3,11)),int(rng.integers(3,11)),float(rng.uniform(.015,.04)),*rng.uniform(-np.pi,np.pi,2)) for _ in range(1+i%2)]
        tasks.append((f'fresh-{i}',lambda u,v,terms=terms:.7+sum(a*np.sin(2*np.pi*k*u+p)*np.cos(2*np.pi*l*v+q) for k,l,a,p,q in terms)))
    tasks.append(('offgrid',lambda u,v:.7+.04*np.sin(2*np.pi*7.37*u)*np.cos(2*np.pi*5.21*v)))
    a=grid(13,9);v=grid(12,8,True);p=rng.uniform(0,1,(33,2)).T;xy=tuple(np.r_[x,y] for x,y in zip(a,p));d=grid(121,65);rows=[];models={}
    for key,f in tasks:
        e,ks,g=spectral((*xy,f(*xy)),(*v,f(*v)));err=float(max(abs(g(*d)-f(*d))));s=[1/3,2/3]+[i/16 for i in range(1,16)];c2=max(sampled_jumps(g,s,h=.001)+sampled_jumps(g,s,h=.0005)+original_estimate(g,s));rows.append(dict(id=key,frequencies=ks,validation=e,dense=err,c2=c2,readings=246,passed=bool(e<=5e-5 and err<=1e-4 and c2<=.003)));models[key]=(f,g)
    # exact alias on grid: sin(2pi*(k+12)*u)=sin(2pi*k*u) at u=i/12
    alias=lambda x: np.sin(2*np.pi*5*x)-np.sin(2*np.pi*17*x)
    return rows,models,dict(grid_difference=float(max(abs(alias(a[0])))),offgrid_difference=float(max(abs(alias(p[0])))))


def thb(seed):
    rng=np.random.default_rng(seed);a=grid(13,9);v=grid(12,8,True);p=grid(24,16,True);q=grid(121,65);base=spline();rows=[]
    for i,box in enumerate([(0,.75,0,.75),(.25,1,.25,1),(0,.75,.25,1),(.25,1,0,.75)]):
        D=spline(box);A,V,P,Q=[D(*z) for z in (a,v,p,q)];c=.7+rng.uniform(-.1,.1,A.shape[1]);z=A@c;y=V@c;truth=Q@c
        ids0=choose_sites(base(*a),base(*p),base(*v),np.zeros(len(y)),33,'leverage');ids1=choose_sites(A,P,V,y-V@ridge(A,z,0),33,'leverage');row=dict(id=i,box=box,readings=246,controls=A.shape[1]);
        for name,ids in [('old',ids0),('matched',ids1)]:
            M=np.vstack([A,P[ids]]);w=np.r_[z,P[ids]@c];coef=ridge(M,w,0);s=np.linalg.svd(M,compute_uv=False);rank=int(np.linalg.matrix_rank(M));row[name]=dict(rank=rank,condition=float(s[0]/max(s[-1],1e-300)),error=float(max(abs(Q@coef-truth))))
        rows.append(row)
    return rows


def differential(seed):
    rng=np.random.default_rng(seed);rows=[];d=grid(121,65);Q=design(*d)
    for i in range(12):
        c=np.r_[.7,rng.uniform(-.1,.1,5),.17,-.14];b=rng.uniform(-.003,.003,8);common=rng.uniform(-.0004,.0004,8)
        for count in (384,48,24):
            sites=rng.uniform(0,1,(2,count));M=design(*sites);n=384//count;plus=M@(c+b+common)+rng.normal(0,.001,(n,count));minus=M@(c-b+common)+rng.normal(0,.001,(n,count));same=M@(c+b+common)+rng.normal(0,.001,(n,count));
            def err(z):return float(max(abs(Q@(np.linalg.lstsq(M,z.mean(0),rcond=None)[0]-c))))
            rows.append(dict(id=i,sites=count,repeats=n,readings=768,reversal=err((plus+minus)/2),same=err((plus+same)/2),common_bias_max=float(max(abs(Q@common)))))
    return rows
