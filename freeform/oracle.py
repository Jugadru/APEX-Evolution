"""Independent rational stencil and bounded sine witness; no Academy oracle import."""
from fractions import Fraction as F
from math import factorial

def weights(nodes,d):
    out=[]
    for x in nodes:
        p=[F(1)]
        for y in nodes:
            if x==y:continue
            q=[F(0)]*(len(p)+1)
            for i,a in enumerate(p):q[i]-=a*y/(x-y);q[i+1]+=a/(x-y)
            p=q
        out.append(p[d]*factorial(d))
    return out

def sine(x):
    # |x| <= 8: Taylor through degree 99, remainder <= 8**100/100!.
    assert abs(x)<=8
    return sum(((-1)**k*x**(2*k+1)/factorial(2*k+1) for k in range(50)),F(0))

def certificate():
    pi=F('3.14159265358979323846264338327950288419716939937510')
    # pi within 1e-49; |sin(x)-sin(y)| <= |x-y|.
    w=weights([F(i) for i in range(1,5)],2);assert w==[3,-8,7,-2]
    h=F(1,30);k=F(1,3)
    estimate=sum(a*(sine(4*pi*(k-i*h))-sine(4*pi*(k+i*h))) for i,a in enumerate(w,1))*F(16,100)/h**2
    uncertainty=2*sum(map(abs,w))*F(16,100)/h**2*(F(8)**100/factorial(100)+F(4,10**49))
    budget=2*sum(map(abs,w))*F(1,10000)/h**2
    lower=abs(estimate)-uncertainty-budget
    assert lower>F(3,1000)
    return dict(weights=list(map(float,w)),reference=float(abs(estimate)),uncertainty=float(uncertainty),max_change=float(budget),lower=float(lower),limit=.003)

def sampled_jumps(fn,seams=(1/3,2/3),cross=(.1,.5,.9),h=.001):
    """Independent Lagrange stencil, both parameter axes, two one-sided fits."""
    import numpy as np
    ws=[np.array(list(map(float,weights([F(i) for i in range(1,8)],d)))) for d in range(3)]
    jumps=np.zeros(3)
    for axis in (0,1):
        for k in seams:
            for c in cross:
                sides=[]
                for s in (-1,1):
                    x=k+s*h*np.arange(1,8);y=np.full(7,c);u,v=(x,y) if axis==0 else (y,x)
                    z=fn(u,v);sides.append([w@z*s**d/h**d for d,w in enumerate(ws)])
                jumps=np.maximum(jumps,np.abs(np.subtract(*sides)))
    return jumps.tolist()
