"""Continuous graph angular/curvature envelopes, and exact quadratic grazing cases."""
from fractions import Fraction as F
from math import isqrt,sqrt
import numpy as np
from continuous.tess import certify_vertices
from adaptive.tess import certify

ANGLE=F(1745,100000)
def differential(n,nu,nv,a):
    p=np.asarray(n['vertices']).reshape(nu,nv,3);a=F(float(a))
    old=certify_vertices(n['vertices'],nu,nv,float(a));local=certify(n,nu,nv,float(a));e=F(old['vertex_bound'])
    x,y=p[:,0,0],p[0,:,1];dx=[F(float(b))-F(float(c)) for c,b in zip(x[:-1],x[1:])];dy=[F(float(b))-F(float(c)) for c,b in zip(y[:-1],y[1:])]
    s,t=F(7,20),F(2,5)
    # |(4q²-2)exp(-q²)|<=2 and |q|exp(-q²)<=1/2.
    xx=2*a/s**2+F(18,100)*max(F(float(x[-1])),0);yy=2*a/t**2;xy=a/(s*t)
    # A right-triangle plane gradient is a pair of edge secants. Taylor
    # along the edge, then transverse Lipschitz; native vertex errors add 2e/h.
    ex=max(xx*h/2+2*e/h for h in dx)+xy*max(dy);ey=max(yy*h/2+2*e/h for h in dy)+xy*max(dx);q=ex**2+ey**2
    # For a graph, metric >= identity and unit normal map is 1-Lipschitz
    # in angular path length as gradient changes. |principal curvature| <= ||H||2.
    k=max(xx+xy,yy+xy)
    # Shared graph jets give exact G2 everywhere on x=0; .02*x_+² negative.
    gx=F(7,100)+a/s;gy=F(1,20)+a/t;g=1+gx**2+gy**2
    neg=F(1,25)/(g*(1+gx**2))
    return dict(global_bound=old['total'],local_bound=local['bound'],dual_pass=bool(old['pass_bound'] and local['passed']),angular_squared=str(q),angular_deg=sqrt(float(q))*180/np.pi,angular_pass=bool(q<=ANGLE**2),curvature_upper=float(k),curvature_exact=str(k),negative_seam_lower=float(neg),negative_seam_reject=neg>F(3,1000),triangles=n['triangles'])

def sqrt_interval(x):
    assert x>=0
    S=10**35;y=isqrt(x.numerator*S*S//x.denominator)
    return F(y,S),F(y+1,S)

def roots(A,B,C):
    A,B,C=map(F,(A,B,C));assert A>0
    d=B*B-4*A*C
    if d<0:return dict(kind='miss',intervals=[])
    if d==0:
        t=-B/(2*A);return dict(kind='tangent',intervals=[[str(t),str(t)]])
    l,h=sqrt_interval(d)
    return dict(kind='two',intervals=[[str((-B-h)/(2*A)),str((-B-l)/(2*A))],[str((-B+l)/(2*A)),str((-B+h)/(2*A))]])

def grazing(seed):
    rng=np.random.default_rng(seed);rows=[]
    for i in range(12):
        a=F(int(rng.integers(1,10)),10);t=F(int(rng.integers(10,90)),100);eps=F(1,10**int(rng.integers(5,15)))
        # Ray z=constant on a quadratic graph, shifted along x; t is
        # the closest approach, positive roots within [0,1] in this family.
        for name,e in [('hit',-eps),('tangent',F(0)),('miss',eps)]:
            r=roots(a,-2*a*t,a*t*t+e)
            r.update(id=i,control=name,discriminant=str(-4*a*e))
            if r['intervals']:assert all(F(l)>=0 and F(h)<=1 for l,h in r['intervals'])
            rows.append(r)
    return rows
