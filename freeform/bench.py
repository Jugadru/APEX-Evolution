"""Frozen freeform benchmark; fit/validation only, independent dense and native QA."""
import json,sys,hashlib,math,sqlite3,time
from pathlib import Path
import numpy as np
from discovery.fit import P,grid,discover,predict
from discovery.fixtures import fixtures,observations
from discovery.fresh import tasks as old_fresh
from discovery.audit import truth as old_truth,mesh as old_mesh,audit as old_audit
from discovery.visual import compare,visual_pass
from freeform.learn import select
from freeform.oracle import certificate,sampled_jumps

def cases(seed):
    if seed is None:return fixtures()[:2]+fixtures()[-2:]+old_fresh()[-2:]
    r=np.random.default_rng(seed);out=[]
    for kind,n in [('single',3),('mixture',3),('narrow',2)]:
        for i in range(n):
            terms=[]
            for j in range(2 if kind=='mixture' else 1):
                terms.append([float(r.uniform(.13,.27))*(-1 if j else 1),float(r.uniform(.25,.75)),float(r.uniform(.25,.75)),float(r.uniform(.035,.055) if kind=='narrow' else r.uniform(.12,.21)),float(r.uniform(.035,.055) if kind=='narrow' else r.uniform(.12,.21))])
            out.append(dict(id=f'{kind}-{i}',family=kind,terms=terms,split='fresh'))
    return out

def observe(t):
    if 'terms' not in t:return observations(t)
    def f(u,v):
        z=.7+.11*u-.07*v+.1*u*v+.03*u*u
        for a,x,y,s,q in t['terms']:z=z+a*np.exp(-np.square((u-x)/s)-np.square((v-y)/q))
        return z
    a=grid(P['fit_u'],P['fit_v']);b=grid(P['validation_u'],P['validation_v'],True)
    return (*a,f(*a)),(*b,f(*b))
def truth(t,u,v):
    if 'terms' not in t:return old_truth(t,u,v)
    return .7+u*(.11+.1*v+.03*u)-.07*v+sum(a*math.exp(-((u-x)/s)**2-((v-y)/q)**2) for a,x,y,s,q in t['terms'])

def topology_fixture(t):
    return t if 'terms' not in t else dict(params=[1]*5,family='gaussian')

def shape(t,fn):
    m=old_mesh(topology_fixture(t));n=(P['grid_u']+1)*(P['grid_v']+1);u,v=grid(P['grid_u']+1,P['grid_v']+1);z=fn(u,v);m['vertices']=[(x,y,float(z[i])) if i<n else (x,y,w) for i,(x,y,w) in enumerate(m['vertices'])];return m

def audit(t,m,fn):
    q=old_audit(topology_fixture(t),m,None);q.pop('pass_geometry',None);n=(P['grid_u']+1)*(P['grid_v']+1);u,v=grid(P['grid_u']+1,P['grid_v']+1);p=np.asarray(m['vertices']);ref=np.array([truth(t,x,y) for x,y in zip(u,v)]);err=float(max(abs(p[:n,2]-ref)))
    coords=np.max(abs(p[:n,0]-(2*u-1)))<1e-6 and np.max(abs(p[:n,1]-(1.2*v-.6)))<1e-6 and np.max(abs(p[n:,:2]-p[:n,:2]))<1e-6 and np.max(abs(p[n:,2]))<1e-6
    q['max_error']=err;q['pass_native']=bool(coords and q['manifold'] and not q['degenerate'] and q['volume']>0 and q['clearance']>0 and err<=P['height'])
    if fn is not None:
        x,y=grid(P['dense_u'],P['dense_v']);q['dense_error']=float(max(abs(fn(x,y)-np.array([truth(t,a,b) for a,b in zip(x,y)]))))
        seams=sorted(set([1/3,2/3]+[i/8 for i in range(1,8)]));q['c2']=sampled_jumps(fn,seams,h=.001);q['c2_fine']=sampled_jumps(fn,seams,h=.0005);q['pass_math']=bool(q['dense_error']<=P['height'] and max(q['c2']+q['c2_fine'])<=P['continuity'])
    return q

def prepare(root,seed):
    root.mkdir(parents=True,exist_ok=True)
    if (root/'math.json').exists():raise FileExistsError(root)
    records=[];meshes={};rng=np.random.default_rng(1832 if seed is None else seed+1)
    for t in cases(seed):
        obs,val=observe(t);a,b=grid(P['dense_u'],P['dense_v']);z=np.array([truth(t,x,y) for x,y in zip(a,b)])
        start=time.perf_counter();prior,tr=discover(obs,val);old=lambda u,v:predict(prior,u,v)
        best,rows=select(obs,val);name,fn,ve=best
        # Include the unchanged previous method in model selection; no oracle access.
        oldv=float(max(abs(old(*val[:2])-val[2])))
        if oldv<=ve+1e-12:name,fn,ve='previous',old,oldv
        ref=lambda u,v:np.array([truth(t,x,y) for x,y in zip(u,v)])
        row=dict(task=t,selected=name,validation=ve,seconds=time.perf_counter()-start,candidates=[dict(method=n,validation=e,dense=float(max(abs(f(a,b)-z)))) for n,f,e in rows]+[dict(method='previous',validation=oldv,dense=float(max(abs(old(a,b)-z))))])
        for label,f in [('reference',ref),('baseline',old),('adaptive',fn)]:
            m=shape(t,f);meshes[t['id']+'-'+label]=m;row[label]=audit(t,m,f)
        if 'old' not in t:
            noisy=(*obs[:2],obs[2]+rng.normal(0,.001,len(obs[2])));nv=(*val[:2],val[2]+rng.normal(0,.001,len(val[2])));winner,rr=select(noisy,nv)
            row['noise']=dict(selected=winner[0],dense=float(max(abs(winner[1](a,b)-z))),candidates=[dict(method=n,validation=e,dense=float(max(abs(f(a,b)-z)))) for n,f,e in rr])
        records.append(row);print(t['id'],name,row['adaptive']['dense_error'],row['adaptive']['pass_math'],flush=True)
    (root/'input_meshes.json').write_text(json.dumps(meshes));(root/'math.json').write_text(json.dumps(dict(seed=seed,certificate=certificate(),records=records),indent=2))
def evaluate(root):
    report=json.loads((root/'math.json').read_text());native=json.loads((root/'native.json').read_text());out=[]
    for r in report['records']:
        t=r['task'];ref=t['id']+'-reference';row=dict(id=t['id'],selected=r['selected']);row['reference']=audit(t,native[ref],None)
        for mode in ('baseline','adaptive'):
            key=t['id']+'-'+mode;q=audit(t,native[key],None);v={x:compare(root,key,ref,native[key],native[ref],x) for x in ('side','front','oblique')};row[mode]=dict(qa=q,math=r[mode],views=v,new_pass=bool(q['pass_native'] and r[mode]['pass_math'] and visual_pass(v)),legacy_pass=q.get('legacy_pass'))
        out.append(row)
    (root/'visual.json').write_text(json.dumps(dict(rows=out,runtime=json.loads((root/'runtime.json').read_text())),indent=2))
if __name__=='__main__':
    root=Path(sys.argv[2]);prepare(root,None if sys.argv[3]=='regression' else int(sys.argv[3])) if sys.argv[1]=='prepare' else evaluate(root)
