"""Separate, higher-budget experiment: paired robust vs linear fit; bias negative control."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from freeform.bench import cases,truth,observe,shape,audit,evaluate
from freeform.learn import radial
from robust.model import multistart,jac

def run(root,seed):
    root.mkdir(parents=True,exist_ok=True)
    if (root/'math.json').exists():raise FileExistsError(root)
    rng=np.random.default_rng(seed);records=[];meshes={};n=16384
    ts=cases(3882708899)[:3]+cases(2501109582)[:2]+cases(2501109582)[3:5]
    for i,t in enumerate(ts):
        t=dict(t,id=f'budget-{i}');ref=lambda u,v:np.array([truth(t,a,b) for a,b in zip(u,v)]);obs,val=observe(t)
        def sample(o):
            u,v,z=o;blocks=[]
            for _ in range(16):
                e=rng.normal(0,.001,(n//16,len(z)));e+=rng.choice([-1,1],e.shape)*.02*(rng.random(e.shape)<.01);blocks.append(e.mean(axis=0))
            return u,v,z+np.median(blocks,axis=0)
        obs=sample(obs);val=sample(val);sigma=.0015/np.sqrt(n);p,q=multistart(obs,val,sigma)
        u,v,z=obs;lo=np.array([-4]*6+[-2,0,0,.02,.02]*((len(p)-6)//5));hi=np.array([4]*6+[2,1,1,.8,.8]*((len(p)-6)//5))
        linear=least_squares(lambda p:radial(p,u,v)-z,np.clip(p,lo+1e-9,hi-1e-9),jac=lambda p:jac(p,u,v),bounds=(lo,hi),x_scale='jac',max_nfev=250,ftol=1e-11,gtol=1e-11,xtol=1e-11).x
        row=dict(task=t,selected='robust',fit=q,raw_total=n*(len(u)+len(val[0])))
        for label,f in [('reference',ref),('baseline',lambda u,v:radial(linear,u,v)),('adaptive',lambda u,v:radial(p,u,v))]:
            m=shape(t,f);meshes[t['id']+'-'+label]=m;row[label]=audit(t,m,f)
        # A coherent +0.0002 offset survives any number of iid repeated measurements.
        # Same fitted radial representation, only constant trend changes.
        bias=p.copy();bias[0]+=.0002;row['bias_control']=audit(t,shape(t,lambda u,v:radial(bias,u,v)),lambda u,v:radial(bias,u,v))
        records.append(row);print(t['id'],row['baseline']['dense_error'],row['adaptive']['dense_error'],row['bias_control']['dense_error'],flush=True)
    (root/'input_meshes.json').write_text(json.dumps(meshes));(root/'math.json').write_text(json.dumps(dict(seed=seed,repeats=n,records=records),indent=2))
if __name__=='__main__':
    root=Path(sys.argv[2]);run(root,int(sys.argv[3])) if sys.argv[1]=='prepare' else evaluate(root)
