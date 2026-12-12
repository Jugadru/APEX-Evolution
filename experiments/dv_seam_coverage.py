import json, numpy as np
from scipy.spatial import cKDTree
R=.4; A=.9

def curve(t,z): return np.stack((R*np.cos(t),R*np.sin(t),np.full_like(t,z)),axis=-1)
def edge(a,b,n,z):
    q=np.linspace(0,1,n); return curve(a+(b-a)*q**1.4,z)
def sample(v,n=401):
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(v,axis=0),axis=1))]
    return np.stack([np.interp(np.linspace(0,s[-1],n),s,v[:,i]) for i in range(3)],axis=-1)
def dist(p,c):
    a=c[:-1]; d=np.diff(c,axis=0); w=p[:,None]-a
    t=np.clip(np.einsum('ijk,jk->ij',w,d)/np.einsum('jk,jk->j',d,d),0,1)
    return np.linalg.norm(w-t[...,None]*d,axis=2).min(axis=1)*1000

def measure(a,b):
    p=sample(a); q=sample(b)
    vals=[dist(p,b),dist(q,a)]
    vert=[cKDTree(b).query(p)[0]*1000,cKDTree(a).query(q)[0]*1000]
    end=[]
    for c in (a,b):
        theta=np.arctan2(c[[0,-1],1],c[[0,-1],0]); end.append(float(max(abs(theta-[-A,A]))*R*1000))
    return dict(segment_min=[float(x.min()) for x in vals],segment_max=[float(x.max()) for x in vals],vertex_max=[float(x.max()) for x in vert],endpoint_coverage_error_mm=end,pass_gate=bool(all(x.min()>=9.8 and x.max()<=10.2 for x in vals) and max(end)<=.2))

def run():
    rows=[]
    for name,aa,bb,na,nb in [('full_coarse_target',(-A,A),(-A,A),101,25),('full_coarse_source',(-A,A),(-A,A),25,101),('truncated_target',(-A,A),(-.5,.5),101,25),('truncated_source',(-.5,.5),(-A,A),25,101)]:
        a=edge(*aa,na,0); b=edge(*bb,nb,.01)
        rows.append(dict(case=name,**measure(a,b)))
    a=edge(-A,A,101,0); real=edge(-A,A,25,.01); decoy=edge(-A,A,25,.002)
    near=min({'intended':dist(sample(a),real).mean(),'decoy':dist(sample(a),decoy).mean()},key=lambda k:{'intended':dist(sample(a),real).mean(),'decoy':dist(sample(a),decoy).mean()}[k])
    assert [r['pass_gate'] for r in rows]==[True,True,False,False],rows
    assert all(max(r['vertex_max'])>10.2 for r in rows[:2])
    assert rows[2]['segment_max'][1]<=10.2 and rows[3]['segment_max'][0]<=10.2
    assert near=='decoy' and measure(a,real)['pass_gate'] and not measure(a,decoy)['pass_gate']
    # Rigid rotation changes neither the point-to-segment distances nor the vertex metric.
    Q=np.array([[0.,0.,1.],[1.,0.,0.],[0.,1.,0.]])
    assert np.max(abs(dist(sample(a),real)-dist(sample(a@Q.T+2),real@Q.T+2)))<1e-8
    return dict(cases=rows,decoy={'nearest_policy':near,'intended_semantic_policy':'intended','decoy_gate':measure(a,decoy)['pass_gate']},assertion_groups=5)
if __name__=='__main__': print(json.dumps(run(),indent=2))
