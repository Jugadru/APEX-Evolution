"""Three-level dyadic tensor truncation, nested rectangular domains."""
import numpy as np
from robust.thb import one,contained,tensor
from discovery.fit import grid

def hierarchy(boxes=((.125,.875,.125,.875),(.25,.75,.25,.75))):
    b=one(4);C=np.eye(49);levels=np.zeros(49,int)
    for level,box in enumerate(boxes,1):
        n=4*2**level;fine=one(n);q=b
        for x in np.arange(1,n,2)/n:q=q.insert_knot(x)
        inside=contained(b,box);keep=np.ones(C.shape[1],bool)
        for j in range(C.shape[1]):
            if levels[j]==level-1:keep[j]=not np.all(inside[np.flatnonzero(C[:,j])])
        active=contained(fine,box);T=np.kron(q.c,q.c)@C[:,keep];T[active]=0
        C=np.column_stack([T,np.eye(len(active))[:,active]]);levels=np.r_[levels[keep],np.full(active.sum(),level)];b=fine
    return b,C,levels

def study():
    from freeform.bench import cases,observe,truth
    b,C,L=hierarchy();u,v=grid(65,65);A=tensor(b,u,v)@C
    out=dict(columns=len(L),levels=np.bincount(L).tolist(),rank=int(np.linalg.matrix_rank(A)),minimum=float(A.min()),partition=float(max(abs(A.sum(1)-1))),derivative=max(float(max(abs((tensor(b,u,v,i,j)@C).sum(1)))) for i,j in [(1,0),(0,1),(2,0),(1,1),(0,2)]),fits=[])
    for t in cases(3149875982)[-2:]+cases(3882708899)[:3]:
        o,w=observe(t);a,c=grid(121,65);z=np.array([truth(t,x,y) for x,y in zip(a,c)]);D=tensor(b,*o[:2])@C;p=np.linalg.lstsq(D,o[2],rcond=1e-10)[0];out['fits'].append(dict(id=t['id'],rank=int(np.linalg.matrix_rank(D)),error=float(max(abs(tensor(b,a,c)@C@p-z)))))
    return out
