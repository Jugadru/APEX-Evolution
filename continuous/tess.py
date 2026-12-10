"""Rational graph error bound including exact native float32 vertex values."""
from fractions import Fraction as F
import numpy as np
from certified.oracle import expneg
from spectral.metric import mesh
from representation.seam import study
S=2**30

def floor(x):return x.numerator*S//x.denominator

def ceil(x):return -floor(-x)

def parts(axis,a,which):
    rows=[]
    for z in axis:
        x=F(float(z))
        if which==0:
            base=F(7,10)+F(7,100)*x+F(3,100)*max(x,0)**3;l,h=expneg(((x-F(3,20))/F(7,20))**2);l*=a;h*=a
        else:
            base=F(1,20)*x;l,h=expneg(((x-F(1,10))/F(2,5))**2)
        rows.append([floor(base),ceil(base),floor(l),ceil(h)])
    return np.array(rows,dtype=np.int64).T

def certify_vertices(vertices,nu,nv,amp):
    p=np.asarray(vertices).reshape(nu,nv,3);x=p[:,0,0];y=p[0,:,1];assert np.array_equal(p[:,:,0],np.broadcast_to(x[:,None],(nu,nv))) and np.array_equal(p[:,:,1],np.broadcast_to(y,(nu,nv)))
    assert np.all(np.diff(x)>0) and np.all(np.diff(y)>0);a=F(float(amp));X=parts(x,a,0);Y=parts(y,a,1)
    lo=X[0,:,None]+Y[0,None,:]+(X[2,:,None]*Y[2,None,:])//S;hi=X[1,:,None]+Y[1,None,:]+(X[3,:,None]*Y[3,None,:]+S-1)//S
    Z=p[:,:,2]*S;assert np.all(Z==np.floor(Z));Z=Z.astype(np.int64);err=F(int(max(np.max(abs(Z-lo)),np.max(abs(Z-hi)))),S)
    dx=max(F(float(b))-F(float(c)) for c,b in zip(x[:-1],x[1:]));dy=max(F(float(b))-F(float(c)) for c,b in zip(y[:-1],y[1:]));s=F(7,20);t=F(2,5)
    # |q|^2 exp(-q²)<=1, |q|exp(-q²)<=1; x<=1. Taylor about barycentric point;
    # coordinate variance <= range²/4, mixed via Cauchy-Schwarz. Valid on each triangle.
    xx=6*a/s**2+F(18,100);yy=6*a/t**2;xy=4*a/(s*t)
    ideal=(xx*dx**2+2*xy*dx*dy+yy*dy**2)/8;total=ideal+err
    return dict(vertex_bound=float(err),interpolation_bound=float(ideal),total=float(total),exact=str(total),pass_bound=total<=F(1,10000),triangles=2*(nu-1)*(nv-1))

def paired(seed):
    rows=[];meshes={}
    for tag,s in [('reg',2890916586),('fresh',seed)]:
        rs,_=study(s)
        for r in rs[:(3 if tag=='reg' else 2)]:
            key=tag+'-'+r['id'];a,k,sh=[r[x] for x in ('amplitude','warp','shear')];rows.append(dict(id=key,amplitude=a))
            for name,nu,nv in [('reference',513,129),('candidate',513,257)]:meshes[key+'-'+name]=mesh(a,k,sh,nu,nv,'uniform')
    return rows,meshes
