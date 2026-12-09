"""Additional acquisition budget, not a same-budget fix. Frozen before seed."""
import json,sys,math
from pathlib import Path
import numpy as np
from freeform.bench import cases,truth,observe,shape,audit
from freeform.learn import nonlinear,radial
from discovery.fit import grid

def measurements(t,n,m,repeats,rng):
    u,v=grid(n,m);x,y=grid(n-1,m-1,True)
    def sample(a,b):
        z=np.array([truth(t,i,j) for i,j in zip(a,b)])
        return a,b,z+rng.normal(0,.001,(repeats,len(a))).mean(axis=0) if repeats else z
    return sample(u,v),sample(x,y)
def choose(obs,val):
    x,y,z=val;best=None
    for n in (1,2):
        for lam in (0.,1e-6,1e-4):
            p=nonlinear(obs,n,lam);fn=lambda u,v,p=p:radial(p,u,v);e=float(max(abs(fn(x,y)-z)))
            if best is None or e<best[0]:best=(e,f'learned-{n}-{lam}',fn)
    return best

def run(root,seed):
    root.mkdir(parents=True,exist_ok=True)
    if (root/'math.json').exists():raise FileExistsError(root)
    rng=np.random.default_rng(seed+123);ts=cases(seed);ts=ts[:3]+ts[-2:];rows=[];meshes={}
    for t in ts:
        narrow=t['family']=='narrow';budgets=[(13,9,0),(25,17,0)] if narrow else [(13,9,1),(13,9,256)]
        row=dict(task=t,budgets=budgets);ref=lambda u,v:np.array([truth(t,x,y) for x,y in zip(u,v)]);m=shape(t,ref);meshes[t['id']+'-reference']=m;row['reference']=audit(t,m,ref)
        for label,(n,m,r) in zip(('baseline','adaptive'),budgets):
            obs,val=measurements(t,n,m,r,rng);e,name,fn=choose(obs,val);mesh=shape(t,fn);meshes[t['id']+'-'+label]=mesh;row[label]=audit(t,mesh,fn);row[label]['validation']=e;row[label]['method']=name
        row['selected']=row['adaptive']['method'];rows.append(row);print(t['id'],[(k,row[k]['dense_error'],row[k]['pass_math']) for k in ('baseline','adaptive')],flush=True)
    (root/'input_meshes.json').write_text(json.dumps(meshes));(root/'math.json').write_text(json.dumps(dict(seed=seed,records=rows),indent=2))
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]))
