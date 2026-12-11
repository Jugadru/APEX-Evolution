"""Compact C2 and Gaussian feature discovery, equal scalar acquisition budgets."""
import numpy as np
from scipy.optimize import least_squares
from scipy.linalg import lstsq
from discovery.fit import grid
from freeform.learn import poly
from freeform.oracle import sampled_jumps
from freeform.legacy_check import original_estimate


def feature(u,v,q,kind):
    x,y,s,t=q;d=((u-x)/s)**2+((v-y)/t)**2
    return np.maximum(1-d,0)**3 if kind=='compact' else np.exp(-d)


def fit(obs,val):
    u,v,z=obs;x,y,w=val;A=poly(u,v);opts=[]
    def solve(kinds,q):
        M=np.column_stack([A]+[feature(u,v,p,k) for p,k in zip(np.reshape(q,(-1,4)),kinds)])
        c,_,rank,_=lstsq(M,z,cond=1e-11,lapack_driver='gelsy');return M@c-z,c,rank
    def add(kinds,q,success):
        r,c,rank=solve(kinds,q);q=np.array(q).reshape(-1,4)
        def f(u,v):return np.column_stack([poly(u,v)]+[feature(u,v,p,k) for p,k in zip(q,kinds)])@c
        row=dict(kinds=list(kinds),params=q.tolist(),coeff=c.tolist(),rank=int(rank),success=bool(success and rank==len(c)),validation=float(max(abs(f(x,y)-w))),fit=float(np.linalg.norm(r)))
        opts.append((row,f));return row
    def optimize(kinds,q):
        n=len(kinds);opt=least_squares(lambda p:solve(kinds,p)[0],np.ravel(q),bounds=([0,0,.025,.025]*n,[1,1,.5,.5]*n),max_nfev=140,ftol=1e-11,xtol=1e-11,gtol=1e-11)
        return add(kinds,opt.x,opt.success)
    def proposals(res):
        # Rank a multiscale dictionary after projecting out the polynomial trend.
        X,Y=grid(19,19);Q=np.linalg.qr(A,mode='reduced')[0];out=[]
        for k in ('compact','gaussian'):
            candidates=[]
            for s in (.045,.08,.14,.22):
                d=((u[:,None]-X)/s)**2+((v[:,None]-Y)/s)**2;M=np.maximum(1-d,0)**3 if k=='compact' else np.exp(-d);M-=Q@(Q.T@M);score=abs(M.T@res)/np.maximum(np.linalg.norm(M,axis=0),1e-12)
                candidates.extend((float(a),[float(b),float(c),s,s]) for a,b,c in zip(score,X,Y))
            picked=[]
            for _,p in sorted(candidates,key=lambda t:-t[0]):
                if all(np.hypot(p[0]-r[0],p[1]-r[1])>.065 for r in picked):picked.append(p)
                if len(picked)==3:break
            out.extend((k,p) for p in picked)
        return out
    base=add([],[],True);res=-solve([],[])[0]
    for k,p in proposals(res):optimize([k],[p])
    singles=sorted((r for r,f in opts if r['success'] and len(r['kinds'])==1),key=lambda r:r['fit'])[:2]
    for r in singles:
        res=-solve(r['kinds'],r['params'])[0]
        for k,p in proposals(res):optimize(r['kinds']+[k],r['params']+[p])
    eligible=[(r,f) for r,f in opts if r['success']];best=min(r['validation'] for r,f in eligible)
    chosen=min(((r,f) for r,f in eligible if r['validation']<=best+1e-9),key=lambda t:(len(t[0]['kinds']),t[0]['validation']))
    return chosen,opts


def acquire(f,seed,structural):
    rng=np.random.default_rng(seed);a=grid(13,9);v=grid(12,8,True);idx=rng.permutation(96);p=np.column_stack([np.r_[x,y[idx[:48]]] for x,y in zip(a,v)]);val=tuple(y[idx[48:]] for y in v);z=f(*p.T)
    if not structural:extra=rng.uniform(0,1,(33,2))
    else:
        A=poly(*p.T);res=z-A@np.linalg.lstsq(A,z,rcond=None)[0];centers=[]
        for i in np.argsort(-abs(res)):
            if all(np.linalg.norm(p[i]-c)>.16 for c in centers):centers.append(p[i])
            if len(centers)==2:break
        # Two suspected structures, both fine and coarse offsets, plus one exploration point.
        extra=np.array([np.clip(c+h*np.array([np.cos(k*np.pi/4),np.sin(k*np.pi/4)]),0,1) for c in centers for h in (.018,.045) for k in range(8)]+[rng.uniform(0,1,2)])
    p=np.vstack([p,extra]);return (*p.T,np.r_[z,f(*extra.T)]),(*val,f(*val))


def study(seed):
    rng=np.random.default_rng(seed);old=np.random.default_rng(3489911426);old.permutation(96)
    for i in range(4):old.uniform(-.015,.015,82);old.uniform(.2,.8,2);old.uniform(.065,.16,2);old.uniform(.06,.16)
    q=(*old.uniform(.3,.7,2),.045,.045);tasks=[('reg-compact',[('compact',q,.025)])]
    for i in range(6):
        kinds=['compact'] if i<2 else (['compact','gaussian'] if i<4 else ['compact','compact']);terms=[]
        for j,k in enumerate(kinds):
            x=float(rng.uniform(.22,.37) if j==0 else rng.uniform(.63,.78));y=float(rng.uniform(.25,.75));s,t=rng.uniform(.10,.18,2);terms.append((k,(x,y,s,t),float(rng.uniform(.035,.075))*(-1 if j else 1)))
        tasks.append(('fresh-'+str(i),terms))
    # Three features lie outside the allowed count; no hidden labels supplied to fit.
    tasks.append(('triple-ood',[(k,q,a) for k,q,a in [('compact',(.25,.35,.13,.14),.05),('gaussian',(.55,.62,.12,.10),-.06),('compact',(.76,.27,.10,.13),.05)]]))
    rows=[];meshes={};d=grid(121,65)
    from freeform.bench import shape
    dummy=dict(family='gaussian',params=[1]*5)
    for i,(key,terms) in enumerate(tasks):
        def f(u,v):return .7+sum(a*feature(u,v,q,k) for k,q,a in terms)
        row=dict(id=key,truth=[(k,list(q),a) for k,q,a in terms],readings=246);meshes[key+'-reference']=shape(dummy,f)
        for policy in ('random','structural'):
            obs,val=acquire(f,seed+i,policy=='structural');(r,g),opts=fit(obs,val);err=float(max(abs(g(*d)-f(*d))));s=sorted(set([1/3,2/3]+[j/16 for j in range(1,16)]));c2=max(sampled_jumps(g,s,h=.001)+sampled_jumps(g,s,h=.0005)+original_estimate(g,s));row[policy]=dict(**r,dense=err,c2=c2,passed=bool(err<=1e-4 and r['validation']<=5e-5 and c2<=.003),candidates=[o for o,_ in opts]);meshes[key+'-'+policy]=shape(dummy,g)
        rows.append(row);print(key,[(p,row[p]['dense'],row[p]['c2'],row[p]['passed']) for p in ('random','structural')],flush=True)
    return rows,meshes
