"""Original synthetic folded-strip locality experiment; units metres. No external asset."""
import json, math, sys
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

# Frozen gates: DV24 locality, peak, normals; additionally <=1 mm oracle shape error.
AMP, SUPPORT, L = .035, .23, .8
GATES = dict(leak_mm=.001, peak_error_mm=.05, min_dot=.8, oracle_mm=1.)
def weight(d):
    q=np.clip(1-d/SUPPORT,0,1)
    return q**4*(5-4*q)
def run(R, center, n=321, m=81):
    length=2*L+math.pi*R
    s=np.linspace(0,length,n); y=np.linspace(-.4,.4,m)
    S,Y=np.meshgrid(s,y,indexing='ij')
    a=np.clip((S-L)/R,0,math.pi)
    X=np.where(S<L,S,np.where(S>L+math.pi*R,L-(S-L-math.pi*R),L+R*np.sin(a)))
    Z=R*(1-np.cos(a))
    P=np.stack([X,Y,Z],axis=-1)
    N=np.stack([-np.sin(a),np.zeros_like(a),np.cos(a)],axis=-1)
    i=int(np.argmin(abs(s-center))); j=m//2; source=P[i,j]
    exact=np.hypot(S-s[i],Y-y[j]); oracle=AMP*weight(exact)
    ids=np.arange(n*m).reshape(n,m); edges=[]; vals=[]
    for di,dj in [(1,0),(0,1),(1,1),(1,-1)]:
        ii=slice(0,n-di); jj=slice(max(0,-dj),min(m,m-dj)); kk=slice(di,n); ll=slice(max(0,dj),min(m,m+dj))
        u=ids[ii,jj].ravel(); v=ids[kk,ll].ravel(); w=np.linalg.norm(P[ii,jj]-P[kk,ll],axis=-1).ravel()
        edges.extend([(u,v),(v,u)]); vals.extend([w,w])
    mat=coo_matrix((np.concatenate(vals),(np.concatenate([e[0] for e in edges]),np.concatenate([e[1] for e in edges]))),shape=(n*m,n*m)).tocsr()
    graph=dijkstra(mat,indices=int(ids[i,j])).reshape(n,m)
    distances={'XY':np.linalg.norm((P-source)[...,:2],axis=-1),'XYZ':np.linalg.norm(P-source,axis=-1),'intrinsic':exact,'edge_graph':graph}
    result={}
    def normals(p):
        u,v=np.gradient(p,s,y,axis=(0,1),edge_order=2); c=np.cross(u,v); return c/np.linalg.norm(c,axis=-1,keepdims=True)
    base=normals(P)
    for name,d in distances.items():
        h=AMP*weight(d); p=P+h[...,None]*N
        # compare normals of discrete samples using identical finite differences
        dot=np.sum(base*normals(p),axis=-1)
        arow=dict(leak_mm=float(1000*np.max(h[exact>=SUPPORT])),peak_error_mm=float(1000*abs(h[i,j]-AMP)),min_dot=float(dot.min()),oracle_mm=float(1000*np.max(abs(h-oracle))))
        arow['pass']=bool(arow['leak_mm']<=GATES['leak_mm'] and arow['peak_error_mm']<=GATES['peak_error_mm'] and arow['min_dot']>=GATES['min_dot'] and arow['oracle_mm']<=GATES['oracle_mm'])
        result[name]=arow
    return dict(radius=R,center_actual=float(s[i]),grid=[n,m],methods=result)
if __name__=='__main__':
    # Two straight-layer cases and one near-bend case; all now public regression fixtures.
    cases=[run(.04,.30),run(.09,.43),run(.06,.72),run(.06,.72,641,161)]
    report=dict(python=sys.version.split()[0],numpy=np.__version__,gates=GATES,cases=cases)
    print(json.dumps(report,indent=2))
    assert all(c['methods']['intrinsic']['pass'] for c in cases)
    assert all(not c['methods']['XY']['pass'] for c in cases[:2])
    assert all(not c['methods']['XYZ']['pass'] for c in cases[:2])
