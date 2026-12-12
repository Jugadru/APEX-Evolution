"""Data-only conditional jet envelope and exact-center Gaussian tangency controls."""
from fractions import Fraction as F
from structural.differential import isolate
import numpy as np


def envelope(sites,values,gradients,H,eps=F(0),eta=F(0),n=32):
    # Known bound H on each Hessian entry, bounded measurement errors.
    # Cover entire unit square by rational boxes. Taylor around each observed jet.
    sites=[tuple(map(F,p)) for p in sites];values=list(map(F,values));gradients=[tuple(map(F,g)) for g in gradients];H,eps,eta=map(F,(H,eps,eta));maxwidth=F(0);maxhalf=F(0)
    for i in range(n):
        for j in range(n):
            x,y=F(2*i+1,2*n),F(2*j+1,2*n);h=F(1,2*n);lows=[];highs=[];rem=[]
            for (u,v),z,(gx,gy) in zip(sites,values,gradients):
                dx,dy=x-u,y-v;R=abs(dx)+abs(dy)+2*h;mid=z+gx*dx+gy*dy;error=eps+eta*R+H*R*R/2+h*(abs(gx)+abs(gy));lows.append(mid-error);highs.append(mid+error);rem.append(eps+eta*R+H*R*R/2)
            l,r=max(lows),min(highs);assert l<=r;maxwidth=max(maxwidth,r-l);maxhalf=max(maxhalf,min(rem))
    return dict(cells=n*n,range_width=float(maxwidth),local_taylor_error=float(maxhalf),exact=str(maxhalf),passed=maxhalf<=F(1,10000))


def study(seed):
    rng=np.random.default_rng(seed);rows=[]
    # Exact quadratic synthetic measurements. Assume known upper bound H, not inferred from finite data.
    for i in range(3):
        a=F(int(rng.integers(1,6)),100);b=F(int(rng.integers(1,6)),100);sites=[(F(j,5),F(k,5)) for j in range(6) for k in range(6)];z=[F(7,10)+a*x*x+b*y*y for x,y in sites];g=[(2*a*x,2*b*y) for x,y in sites];r=envelope(sites,z,g,2*max(a,b),n=16);rows.append(dict(id=i,jet_readings=108,H=str(2*max(a,b)),**r))
    return rows


def tangent(seed):
    rng=np.random.default_rng(seed);rows=[]
    for i in range(4):
        c=F(int(rng.integers(30,70)),100);s=F(1,8);a=F(int(rng.integers(1,6)),5)
        for label,e in [('two',F(1,10000)),('tangent',F(0)),('miss',-F(1,10000))]:
            off=-a+e;r=isolate([(a,c,s)],off,depth=18)
            # For the restricted single positive Gaussian, exp(-q²)<=1 with equality iff q=0.
            # This exact witness certifies the unique double root; its second derivative is -2a/s².
            witness=dict(center=str(c),second=str(-2*a/s**2)) if off==-a else None
            rows.append(dict(id=i,label=label,**r,exact_tangent=witness))
    return rows
