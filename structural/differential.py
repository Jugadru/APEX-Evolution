"""Rational stencil diagnostics and interval exclusion/monotonic root isolation."""
from fractions import Fraction as F
from math import comb,factorial
from freeform.oracle import weights
from certified.oracle import expneg
import numpy as np


def stencil(p,h,n):
    # Support starts at seam; exact compact polynomial on each side.
    h=F(h);w=weights([F(i) for i in range(1,n+1)],2);s=F(1,10);a=F(1,20)
    f=lambda x:a*max(1-((x-s)/s)**2,0)**p
    exact=sum(c*(f(i*h)-f(-i*h)) for i,c in enumerate(w,1))/h**2
    # Taylor remainder with bounded m-th derivative, piecewise polynomial;
    # derivatives through p-1 continuous across support endpoints.
    m=min(p,n);B=a/s**m*sum(comb(p,j)*2**(p-j)*factorial(p+j)//factorial(p+j-m)*2**(p+j-m) for j in range(p+1))
    bound=2*B*h**(m-2)*sum(abs(c)*i**m for i,c in enumerate(w,1))/factorial(m)
    return dict(power=p,h=str(h),nodes=n,exact=str(exact),absolute=float(abs(exact)),taylor_bound=float(bound),bound_valid=abs(exact)<=bound,pass_stencil=abs(exact)<=F(3,1000))


def mul(a,b):
    p=[x*y for x in a for y in b];return min(p),max(p)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def scale(a,b):return mul(a,(b,b))
def interval(terms,offset,l,r,derivative=False):
    out=(F(0),F(0)) if derivative else (offset,offset)
    for a,c,s in terms:
        x,y=(l-c)/s,(r-c)/s;lo=F(0) if x<=0<=y else min(x*x,y*y);hi=max(x*x,y*y);E=(expneg(hi)[0],expneg(lo)[1])
        if derivative:E=scale(mul((x,y),E),-2/s)
        out=add(out,scale(E,a))
    return out

def isolate(terms,offset,depth=18):
    # Cover [0,1] by excluded cells, unique sign-changing brackets and unresolved cells.
    # Exact tangencies need not change sign; never report them as misses.
    terms=[tuple(map(F,t)) for t in terms];offset=F(offset);out={'roots':[],'unknown':[],'excluded':0,'visited':0}
    def sign(v):return 1 if v[0]>0 else -1 if v[1]<0 else 0
    def visit(l,r,k):
        out['visited']+=1
        if sign(interval(terms,offset,l,r)):out['excluded']+=1;return
        d=sign(interval(terms,offset,l,r,True));a=sign(interval(terms,offset,l,l));b=sign(interval(terms,offset,r,r))
        if d and a*b>0:out['excluded']+=1;return
        if k==depth:
            out['roots' if d and a*b<0 else 'unknown'].append([str(l),str(r)]);return
        m=(l+r)/2;visit(l,m,k+1);visit(m,r,k+1)
    visit(F(0),F(1),0);return out

def rays(seed):
    rng=np.random.default_rng(seed);rows=[]
    for i in range(3):
        c=F(int(rng.integers(30,70)),100);s=F(1,8);terms=[(F(1),c,s)]
        for name,offset in [('two',-F(99,100)),('tangent',-F(1)),('miss',-F(101,100))]:rows.append(dict(id=i,control=name,**isolate(terms,offset)))
        # Three Gaussian terms of both signs, no assumed root count.
        terms=[(F(1),F(1,4),F(1,9)),(-F(1,2),c,F(1,7)),(F(4,5),F(3,4),F(1,10))];rows.append(dict(id=i,control='mixture',**isolate(terms,-F(1,5))))
    return rows
