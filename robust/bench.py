"""Regression and post-freeze synthetic acquisition. All observations counted."""
import json,sys,hashlib
from pathlib import Path
import numpy as np
from freeform.bench import cases,truth,shape,audit,observe,evaluate
from freeform.learn import select,radial
from robust.model import multistart,acquire,derivatives
from discovery.fit import grid

def run(root,seed):
    root.mkdir(parents=True,exist_ok=True)
    if (root/'math.json').exists():raise FileExistsError(root)
    rng=np.random.default_rng(seed or 1549);records=[];meshes={}
    if seed==0:
        ts=[(cases(3149875982)[-1],False)]+[(t,True) for t in cases(3882708899)[:3]]
    else:
        c=cases(seed);ts=[(t,False) for t in c[-2:]]+[(t,True) for t in c[:2]+c[3:5]]
    for t,noisy in ts:
        t=dict(t,id=('noise-' if noisy else 'clean-')+t['id']);ref=lambda u,v:np.array([truth(t,a,b) for a,b in zip(u,v)])
        sigma=.001 if noisy else 0.;repeats=4096 if noisy else 1
        def sample(u,v,n=repeats):
            z=ref(u,v)
            if noisy:
                # Simulated iid Gaussian noise plus 1% signed outliers; median of 16 block means.
                e=rng.normal(0,sigma,(n,len(z)));e+=rng.choice([-1,1],e.shape)*.02*(rng.random(e.shape)<.01)
                z=z+np.median(e.reshape(16 if n>1 else 1,-1,len(z)).mean(axis=1),axis=0)
            return u,v,z
        obs0,val0=observe(t)
        obs=sample(*obs0[:2],1);val=sample(*val0[:2],1)
        name,f,e=select(obs,val)[0];row=dict(task=t,selected='multi-acquire',noise=noisy,baseline_method=name)
        p0,q0=multistart(obs,val,sigma);row['same_budget']=audit(t,shape(t,lambda u,v:radial(p0,u,v)),lambda u,v:radial(p0,u,v));row['same_budget_info']=q0
        if noisy:obs=sample(*obs0[:2]);val=sample(*val0[:2]);p,q=multistart(obs,val,.0015/np.sqrt(repeats));q['fit_sites']=len(obs[0])
        else:p,q=acquire(sample,obs,val)
        fn=lambda u,v:radial(p,u,v);row['fit']=q;row['params']=p.tolist();row['observations']=dict(fit_sites=q['fit_sites'],validation_sites=len(val[0]),repeats=repeats,raw_total=213+(q['fit_sites']+len(val[0]))*repeats if noisy else q['fit_sites']+len(val[0]))
        for label,g in [('reference',ref),('baseline',f),('adaptive',fn)]:
            m=shape(t,g);meshes[t['id']+'-'+label]=m;row[label]=audit(t,m,g)
        records.append(row);print(t['id'],row['baseline']['dense_error'],row['same_budget']['dense_error'],row['adaptive']['dense_error'],row['adaptive']['pass_math'],flush=True)
    (root/'input_meshes.json').write_text(json.dumps(meshes));(root/'math.json').write_text(json.dumps(dict(seed=seed,records=records),indent=2))
if __name__=='__main__':
    root=Path(sys.argv[2]);run(root,int(sys.argv[3])) if sys.argv[1]=='prepare' else evaluate(root)
