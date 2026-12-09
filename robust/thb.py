"""Two-level tensor THB basis with exact knot-insertion refinement coefficients."""
import numpy as np
from scipy.interpolate import BSpline
from discovery.fit import grid

def knots(n):return np.r_[[0]*4,np.arange(1,n)/n,[1]*4]
def one(n):
    t=knots(n);return BSpline(t,np.eye(len(t)-4),3)
def tensor(b,u,v,du=0,dv=0):return np.einsum('ij,ik->ijk',b(u,nu=du),b(v,nu=dv)).reshape(len(u),-1)
def contained(b,box):
    t=b.t;n=len(t)-4;s=[(t[i],t[i+4]) for i in range(n)];a,c,d,e=box
    return np.array([a<=x[0] and x[1]<=c and d<=y[0] and y[1]<=e for x in s for y in s])
def basis(box=(.125,.875,.125,.875)):
    coarse=one(4);fine=one(8);q=coarse
    for x in np.arange(1,8,2)/8:q=q.insert_knot(x)
    R=np.kron(q.c,q.c);keep=~contained(coarse,box);active=contained(fine,box);T=R[:,keep].copy();T[active]=0
    C=np.column_stack([T,np.eye(R.shape[0])[:,active]])
    return fine,C,dict(coarse_kept=int(keep.sum()),fine_active=int(active.sum()),coarse_removed=int((~keep).sum()),full_fine=R.shape[0])
def evaluate(b,C,u,v,du=0,dv=0):return tensor(b,u,v,du,dv)@C

def study():
    from freeform.bench import cases,observe,truth
    from discovery.fit import P
    b,C,meta=basis();u,v=grid(65,65);M=evaluate(b,C,u,v)
    out=dict(meta=meta,partition_error=float(max(abs(M.sum(axis=1)-1))),minimum=float(M.min()),rank=int(np.linalg.matrix_rank(M)),columns=C.shape[1],derivative_partition=max(float(max(abs(evaluate(b,C,u,v,i,j).sum(axis=1)))) for i,j in [(1,0),(0,1),(2,0),(1,1),(0,2)]),fits=[])
    for t in cases(3149875982)[-2:]+cases(3882708899)[:3]:
        o,w=observe(t);a,c=grid(P['dense_u'],P['dense_v']);z=np.array([truth(t,x,y) for x,y in zip(a,c)]);base=one(4)
        row=dict(id=t['id']);
        for name,design in [('coarse',lambda u,v:tensor(base,u,v)),('thb',lambda u,v:evaluate(b,C,u,v))]:
            A=design(*o[:2]);p=np.linalg.lstsq(A,o[2],rcond=1e-10)[0];row[name]=dict(controls=len(p),rank=int(np.linalg.matrix_rank(A)),dense_error=float(max(abs(design(a,c)@p-z))))
        out['fits'].append(row)
    return out
if __name__=='__main__':
    import json;print(json.dumps(study(),indent=2))
