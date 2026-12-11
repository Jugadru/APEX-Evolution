"""Joint family mutation and count pruning on a fixed observed transcript."""
import numpy as np
from scipy.optimize import least_squares
from scipy.linalg import lstsq
from structural.study import KINDS,phi,predict,beam,param_bound,acquire
from discovery.fit import grid
from freeform.learn import poly
from freeform.bench import shape
from freeform.oracle import sampled_jumps
from freeform.legacy_check import original_estimate


def refine(u,v,z,x,y,w,initial):
    A=poly(u,v);rows=[dict(r) for r in initial if r['success']];cache=set()
    def optimize(ks,p):
        key=(tuple(ks),tuple(np.round(np.ravel(p),5)))
        if key in cache:return
        cache.add(key)
        def solve(q):
            M=np.column_stack([A]+[phi(u,v,t,k) for t,k in zip(np.reshape(q,(-1,4)),ks)]);c,_,rank,_=lstsq(M,z,cond=1e-11,lapack_driver='gelsy');return M@c-z,c,rank
        n=len(ks);opt=least_squares(lambda q:solve(q)[0],np.ravel(p),bounds=([0,0,.025,.025]*n,[1,1,.65,.65]*n),max_nfev=160,ftol=1e-11,gtol=1e-11,xtol=1e-11);r,c,rank=solve(opt.x)
        rows.append(dict(kinds=list(ks),params=opt.x.reshape(-1,4).tolist(),coeff=c.tolist(),rank=int(rank),rss=float(np.linalg.norm(r)),success=bool(opt.success and rank==len(c))))
    for _ in range(2):
        parents=[]
        for n in (2,3):
            candidates=[r for r in rows if r['success'] and len(r['kinds'])==n]
            if candidates:parents.append(min(candidates,key=lambda r:r['rss']))
        for r in parents:
            for i,k in enumerate(r['kinds']):
                for new in KINDS:
                    if new==k:continue
                    ks=r['kinds'].copy();ks[i]=new;qs=np.array(r['params']);scale=np.sqrt(max(new,1)/max(k,1));qs[i,2:]=np.clip(qs[i,2:]*scale,.025,.65);optimize(ks,qs)
                if len(r['kinds'])==3:optimize([k for j,k in enumerate(r['kinds']) if i!=j],[q for j,q in enumerate(r['params']) if i!=j])
    for r in rows:
        if r['success']:r['validation']=float(max(abs(predict(r,x,y)-w)))
    eligible=[r for r in rows if r['success']];best=min(r['validation'] for r in eligible);return min((r for r in eligible if r['validation']<=best+1e-9),key=lambda r:(len(r['kinds']),r['validation'])),rows


def run(seed,old,oldseed):
    rng=np.random.default_rng(seed);tasks=[]
    for i,r in enumerate(old):
        if r['id'] in ('reg-fresh-4','reg-fresh-5','fresh-3'):tasks.append((r['id'],r['terms'],oldseed+i,r['active']['sites']))
    for i,ks in enumerate([(3,3),(5,7,9),(3,5,0)]):
        terms=[(k,[float(rng.uniform(.30,.42)+j*.13),float(rng.uniform(.40,.60)),float(rng.uniform(.16,.24)),float(rng.uniform(.16,.24))],float(rng.uniform(.025,.065))*(-1 if j==1 else 1)) for j,k in enumerate(ks)];tasks.append(('reserve-'+str(i),terms,seed+i,None))
    rows=[];meshes={};d=grid(121,65);seams=sorted(set([1/3,2/3]+[j/16 for j in range(1,16)]));dummy=dict(family='gaussian',params=[1]*5)
    for key,terms,s,sites in tasks:
        def f(u,v):return .7+sum(a*phi(u,v,q,k) for k,q,a in terms)
        if sites is None:_,_,sites=acquire(f,s,True)
        a=grid(13,9);v=grid(12,8,True);ids=np.random.default_rng(s).permutation(96);extra=np.array(sites);u,y=[np.r_[p,q[ids[:48]],e] for p,q,e in zip(a,v,extra.T)];x,w=[q[ids[48:]] for q in v];z=f(u,y);val=f(x,w);initial=beam(u,y,z)
        for r in initial:
            if r['success']:r['validation']=float(max(abs(predict(r,x,w)-val)))
        eligible=[r for r in initial if r['success']];best=min(r['validation'] for r in eligible);baseline=min((r for r in eligible if r['validation']<=best+1e-9),key=lambda r:(len(r['kinds']),r['validation']));candidate,opts=refine(u,y,z,x,w,val,initial);row=dict(id=key,terms=terms,readings=246,sites=sites,options=opts,reference_c2=max(sampled_jumps(f,seams,h=.001)+sampled_jumps(f,seams,h=.0005)+original_estimate(f,seams)));meshes[key+'-reference']=shape(dummy,f)
        for label,r in [('baseline',baseline),('candidate',candidate)]:
            g=lambda u,v:predict(r,u,v);err=float(max(abs(g(*d)-f(*d))));c2=max(sampled_jumps(g,seams,h=.001)+sampled_jumps(g,seams,h=.0005)+original_estimate(g,seams));row[label]=dict(**r,error=err,c2=c2,passed=bool(err<=1e-4 and r['validation']<=5e-5 and c2<=.003),conditional_global_bound=param_bound(r,terms));meshes[key+'-'+label]=shape(dummy,g)
        rows.append(row);print(key,[(m,row[m]['error'],row[m]['c2'],row[m]['kinds']) for m in ('baseline','candidate')],flush=True)
    return rows,meshes
