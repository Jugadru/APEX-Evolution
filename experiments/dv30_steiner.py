"""Synthetic folded strips: edge-only vs within-triangle Steiner graph.
All units SI. No private assets. Reference: exact unfolding of the faceted strip.
"""
import json, math, sys, time
from pathlib import Path
import numpy as np
import scipy
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
AMP=.035; SUPPORT=.23; L=.8
GATES={'leak_mm':.001,'peak_error_mm':.05,'min_dot':.8,'oracle_mm':1.0}

def weight(d):
    q=np.clip(1-d/SUPPORT,0,1)
    return q**4*(5-4*q)

def fixture(radius, center, n, m, seed):
    # Include exact fold boundaries; varying strip widths and y positions keep
    # each strip planar while providing an irregular triangulation.
    s=np.unique(np.r_[np.linspace(0,L,n),np.linspace(L,L+math.pi*radius,max(5,n//3)),np.linspace(L+math.pi*radius,2*L+math.pi*radius,n)])
    rng=np.random.default_rng(seed)
    if seed:
        ds=np.minimum(np.diff(s)[:-1],np.diff(s)[1:]);s[1:-1]+=rng.uniform(-.22,.22,len(ds))*ds
    y=np.linspace(-.4,.4,m)
    if seed:y[1:-1]+=rng.uniform(-.25,.25,m-2)*(.8/(m-1))
    S,Y=np.meshgrid(s,y,indexing='ij'); a=np.clip((S-L)/radius,0,math.pi)
    X=np.where(S<L,S,np.where(S>L+math.pi*radius,L-(S-L-math.pi*radius),L+radius*np.sin(a)))
    Z=radius*(1-np.cos(a)); P=np.stack([X,Y,Z],axis=-1)
    N=np.stack([-np.sin(a),np.zeros_like(a),np.cos(a)],axis=-1)
    i=np.argmin(abs(s-center));j=np.argmin(abs(y)); source=int(i*m+j)
    # Unfold polyhedral extrusion exactly, not analytic smooth cylinder.
    unfold=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P[:,0,:],axis=0),axis=-1))]
    exact=np.hypot(unfold[:,None]-unfold[i],y[None,:]-y[j])
    F=[]
    for ii in range(len(s)-1):
        for jj in range(m-1):
            a0=ii*m+jj;b=a0+m;c=a0+1;d=b+1
            if (ii+jj)%2: F.extend([(a0,b,c),(b,d,c)])
            else:F.extend([(a0,b,d),(a0,d,c)])
    return P,N,np.array(F),source,exact,s,y

def graph_distance(P,F,source,k):
    # Global edge IDs make Steiner nodes shared across adjacent triangles.
    points=list(P.reshape(-1,3)); nv=len(points); edges={}; pairs={}
    def edge(a,b):
        key=tuple(sorted((int(a),int(b))))
        if key not in edges:
            x,y=key; ids=[x]
            for j in range(1,k):
                ids.append(len(points));points.append(((k-j)*points[x]+j*points[y])/k)
            edges[key]=ids+[y]
        return edges[key]
    for a,b,c in F:
        boundary=sorted(set(edge(a,b)+edge(b,c)+edge(c,a)))
        # Every chord lies in this planar triangle. No across-fold shortcuts.
        for i,x in enumerate(boundary):
            for y in boundary[i+1:]:
                if (x,y) not in pairs:pairs[x,y]=float(np.linalg.norm(points[x]-points[y]))
    ij=np.array(list(pairs));w=np.array(list(pairs.values()));
    mat=coo_matrix((np.r_[w,w],(np.r_[ij[:,0],ij[:,1]],np.r_[ij[:,1],ij[:,0]])),shape=(len(points),len(points))).tocsr()
    return dijkstra(mat,indices=source)[:nv].reshape(P.shape[:2]),len(points),len(pairs)

def normals(P,s,y):
    a,b=np.gradient(P,s,y,axis=(0,1),edge_order=2);n=np.cross(a,b);return n/np.linalg.norm(n,axis=-1,keepdims=True)

def metrics(d,P,N,exact,s,y,source):
    h=AMP*weight(d);ref=AMP*weight(exact);base=normals(P,s,y);new=normals(P+h[...,None]*N,s,y)
    a=dict(leak_mm=float(1000*np.max(h[exact>=SUPPORT])),peak_error_mm=float(1000*abs(h.ravel()[source]-AMP)),min_dot=float(np.min(np.sum(base*new,axis=-1))),oracle_mm=float(1000*np.max(abs(h-ref))),distance_underestimate_mm=float(1000*np.max(np.maximum(exact-d,0))))
    a['pass']=bool(a['leak_mm']<=GATES['leak_mm'] and a['peak_error_mm']<=GATES['peak_error_mm'] and a['min_dot']>=GATES['min_dot'] and a['oracle_mm']<=GATES['oracle_mm']);return a

def run(radius,center,n,m,seed):
    P,N,F,source,exact,s,y=fixture(radius,center,n,m,seed);pt=P.reshape(-1,3)[source]
    methods={}
    for name,d in [('XY',np.linalg.norm((P-pt)[...,:2],axis=-1)),('XYZ',np.linalg.norm(P-pt,axis=-1)),('unfold_oracle',exact)]: methods[name]=metrics(d,P,N,exact,s,y,source)
    for k in [1,2,4,8]:
        start=time.perf_counter();d,v,e=graph_distance(P,F,source,k);elapsed=time.perf_counter()-start
        methods[f'graph_{k}']=metrics(d,P,N,exact,s,y,source)|dict(nodes=v,edges=e,seconds=elapsed)
    return dict(radius=radius,center=center,grid=list(P.shape[:2]),seed=seed,faces=len(F),methods=methods)

if __name__=='__main__':
    # Predefined: two near-layer cases, one near bend, one irregular transfer.
    cases=[run(*a) for a in [(.04,.30,17,17,0),(.09,.43,17,17,0),(.06,.72,17,17,0),(.075,.68,19,19,7301)]]
    report=dict(python=sys.version.split()[0],numpy=np.__version__,scipy=scipy.__version__,gates=GATES,cases=cases)
    print(json.dumps(report,indent=2))
