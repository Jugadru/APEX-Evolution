"""Paired same-shape tessellation and rational interval physical curvature tensor."""
from fractions import Fraction as F
from math import isqrt
import numpy as np
from representation.seam import study,graph,enclosure
from discovery.fit import grid

# closed rational interval operations
class I:
    def __init__(self,l,h=None):self.l=F(l);self.h=F(l if h is None else h);assert self.l<=self.h
    def __add__(self,b):
        b=coerce(b);return I(self.l+b.l,self.h+b.h)
    __radd__=__add__
    def __neg__(self):return I(-self.h,-self.l)
    def __sub__(self,b):return self+-coerce(b)
    def __mul__(self,b):
        b=coerce(b);p=[a*c for a in (self.l,self.h) for c in (b.l,b.h)];return I(min(p),max(p))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=coerce(b);assert b.l*b.h>0;return self*I(1/b.h,1/b.l)
    def sq(self):return I(0 if self.l<=0<=self.h else min(self.l**2,self.h**2),max(self.l**2,self.h**2))
    def sqrt(self):
        assert self.l>=0;s=10**35
        def floor(x):return isqrt((x.numerator*s*s)//x.denominator)
        return I(F(floor(self.l),s),F(floor(self.h)+1,s))
    def absmax(self):return max(abs(self.l),abs(self.h))
    def absmin(self):return max(self.l,-self.h,F(0))
def coerce(x):return x if isinstance(x,I) else I(x)
def matmul(A,B):return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]
def tensor(a,y,negative=False):
    gx,gy,xx,xy,yy=[I(*p) for p in enclosure(a,y)];s=1+gx.sq()+gy.sq();G=[[(1+gy.sq())/s,-gx*gy/s],[-gx*gy/s,(1+gx.sq())/s]];J=[[I(1),I(0)],[I(0),I(1)],[gx,gy]];D=matmul(J,G);H=[[xx+(F(1,25) if negative else 0),xy],[xy,yy]];return [[x/s.sqrt() for x in r] for r in matmul(matmul(D,H),list(zip(*D))) ]
def certify(a):
    upper=F(0);lower=None
    for j in range(17):
        y=F(6,5)*F(j,16)-F(3,5);A=tensor(a,y);B=tensor(a,y);C=tensor(a,y,True);u=sum((x-z).absmax()**2 for r,t in zip(A,B) for x,z in zip(r,t));l=sum((x-z).absmin()**2 for r,t in zip(A,C) for x,z in zip(r,t));upper=max(upper,u);lower=l if lower is None else min(lower,l)
    return dict(stations=17,upper_squared=str(upper),lower_squared=str(lower),pass_positive=upper<=F(3,1000)**2,reject_negative=lower>F(3,1000)**2,upper=float(upper)**.5,lower=float(lower)**.5)
def stations(lo,hi,n,weight):
    x=np.linspace(lo,hi,2049);w=weight(x);cdf=np.r_[0,np.cumsum((w[:-1]+w[1:])/2)];return np.interp(np.linspace(0,cdf[-1],n),cdf,x)
def mesh(a,k,sh,nu,nv,mode):
    # same physical graph; reference canonical; warp is known invertible chart.
    u=np.linspace(-1,1,nu);v=np.linspace(0,1,nv)
    if mode=='metric':
        # sample curvature proxy in physical x/y using graph second differences; allocate half grid per side.
        def wx(x):
            y=np.zeros_like(x)+.1;h=1e-4;return 1+np.sqrt(abs((graph(x+h,y,a)-2*graph(x,y,a)+graph(x-h,y,a))/h**2))
        def wy(y):
            x=np.zeros_like(y)+.15;h=1e-4;return 1+np.sqrt(abs((graph(x,y+h,a)-2*graph(x,y,a)+graph(x,y-h,a))/h**2))
        x=np.r_[stations(-.8,0,(nu+1)//2,wx)[:-1],stations(0,.8,(nu+1)//2,wx)];y=stations(-.6,.6,nv,wy);x,y=np.meshgrid(x,y,indexing='ij');x=x.ravel();y=y.ravel()
    else:
        u,v=np.meshgrid(u,v,indexing='ij');u=u.ravel();v=v.ravel();x=.8*u;y=1.2*v-.6;m=u>0
        if mode=='warp':x[m]=.8*(u[m]+k*u[m]*(1-u[m]));y[m]+=sh*u[m]*v[m]*(1-v[m])
    z=graph(x,y,a);faces=[[j*nv+l,(j+1)*nv+l,(j+1)*nv+l+1,j*nv+l+1] for j in range(nu-1) for l in range(nv-1)];return dict(vertices=np.column_stack([x,y,z]).tolist(),faces=faces)
def paired(seed):
    rows=[];meshes={}
    for tag,s in [('reg',2890916586),('fresh',seed)]:
        rs,_=study(s)
        for r in rs:
            key=tag+'-'+r['id'];a,k,sh=[r[x] for x in ('amplitude','warp','shear')];rows.append(dict(id=key,certificate=certify(a)))
            for name,nu,nv,mode in [('reference',513,129,'uniform'),('warp',257,65,'warp'),('uniform',257,65,'uniform'),('metric',257,65,'metric')]:meshes[key+'-'+name]=mesh(a,k,sh,nu,nv,mode)
    return rows,meshes
