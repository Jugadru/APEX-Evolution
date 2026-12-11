"""Conforming anisotropic graph lattice with rational strip interpolation bounds."""
from fractions import Fraction as F
from functools import lru_cache
import numpy as np
from certified.oracle import expneg
from continuous.tess import certify_vertices
from representation.seam import graph

@lru_cache(maxsize=None)
def factors(lo,hi,axis):
    center,scale=(F(3,20),F(7,20)) if axis==0 else (F(1,10),F(2,5))
    p,q=(lo-center)/scale,(hi-center)/scale
    mn=F(0) if p<=0<=q else min(p*p,q*q);mx=max(p*p,q*q)
    e=expneg(mn)[1]
    # |(4t-2)e^-t|<=2 for t>=0, using exp(t)>=1+t+t²/2.
    # |q|e^-q²<=1/2 by exp(q²)>=1+q².
    second=min(F(2),max(abs(4*mn-2),abs(4*mx-2))*e)/scale**2
    cross=2*min(F(1,2),max(abs(p),abs(q))*e)/(F(7,20)*F(2,5))
    cubic=F(18,100)*max(hi,0) if axis==0 else F(0)
    return second+cross,cubic

def strip(lo,hi,a,axis):
    lo,hi,a=F(float(lo)),F(float(hi)),F(float(a));f,c=factors(lo,hi,axis)
    return (a*f+c)*(hi-lo)**2/8

def stations(a,axis,budget):
    ends=[-.8,0.,.8] if axis==0 else [-.6,.6]
    ends=list(map(float,np.asarray(ends,dtype=np.float32)))
    def refine(x,y):
        if strip(x,y,a,axis)<=budget:return [x,y]
        m=float(np.float32((x+y)/2));assert x<m<y
        return refine(x,m)[:-1]+refine(m,y)
    return [p for x,y in zip(ends[:-1],ends[1:]) for p in refine(x,y)[:-1]]+[ends[-1]]

def generate(a,budget):
    x,y=[stations(a,i,budget) for i in (0,1)];nu,nv=len(x),len(y);X,Y=np.meshgrid(x,y,indexing='ij');p=np.column_stack([X.ravel(),Y.ravel(),graph(X.ravel(),Y.ravel(),a)]);faces=[[i*nv+j,(i+1)*nv+j,(i+1)*nv+j+1,i*nv+j+1] for i in range(nu-1) for j in range(nv-1)]
    return dict(vertices=p.tolist(),faces=faces),(nu,nv)

def certify(n,nu,nv,a):
    p=np.asarray(n['vertices']).reshape(nu,nv,3);old=certify_vertices(p.reshape(-1,3),nu,nv,a);x,y=p[:,0,0],p[0,:,1];assert max(abs(x))<=1 and max(abs(y))<=1
    bounds=[max(strip(l,r,a,i) for l,r in zip(z[:-1],z[1:])) for i,z in enumerate((x,y))];err=F(old['vertex_bound']);total=sum(bounds)+err
    expected=[[i*nv+j,(i+1)*nv+j,(i+1)*nv+j+1,i*nv+j+1] for i in range(nu-1) for j in range(nv-1)];topology=n['faces']==expected and n['triangles']==2*(nu-1)*(nv-1)
    return dict(bound=float(total),exact=str(total),strip_bounds=list(map(float,bounds)),vertex_bound=float(err),prior_global_bound=old['total'],lattice=topology,passed=bool(topology and total<=F(1,10000)))
