"""Rational continuous error envelopes for a known composed graph and analytic ray controls."""
from fractions import Fraction as F
from math import sqrt
import numpy as np
from certified.oracle import expneg
from compositional.fit import feature
from discovery.fit import grid


def mesh(terms,n):
    u,v=grid(n,n);z=.7+sum(float(a)*feature(u,v,list(map(float,q)),k) for k,q,a in terms)
    return dict(vertices=np.column_stack([u-.5,v-.5,z]).tolist(),faces=[[i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1] for i in range(n-1) for j in range(n-1)])


def certify(native,terms,n):
    p=np.asarray(native['vertices']).reshape(n,n,3);x=[F(float(a))+F(1,2) for a in p[:,0,0]];y=[F(float(a))+F(1,2) for a in p[0,:,1]]
    assert x==y==[F(i,n-1) for i in range(n)]
    assert np.array_equal(p[:,:,0],np.broadcast_to(p[:,0,0,None],(n,n))) and np.array_equal(p[:,:,1],np.broadcast_to(p[0,:,1],(n,n)))
    assert native['faces']==[[i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1] for i in range(n-1) for j in range(n-1)] and native['triangles']==2*(n-1)**2
    prepared=[];xx=yy=xy=F(0)
    for k,q,a in terms:
        cx,cy,s,t=map(F,q);a=F(a);X=[((v-cx)/s)**2 for v in x];Y=[((v-cy)/t)**2 for v in y]
        if k=='gaussian':
            X=[expneg(v) for v in X];Y=[expneg(v) for v in Y];xx+=2*abs(a)/s**2;yy+=2*abs(a)/t**2;xy+=abs(a)/(s*t)
        else:xx+=12*abs(a)/s**2;yy+=12*abs(a)/t**2;xy+=3*abs(a)/(s*t)
        prepared.append((k,X,Y,a))
    e=F(0);lower=F(0)
    for i in range(n):
        for j in range(n):
            lo=hi=F(7,10)
            for k,X,Y,a in prepared:
                if k=='compact':l=h=max(1-X[i]-Y[j],0)**3
                else:l=X[i][0]*Y[j][0];h=X[i][1]*Y[j][1]
                lo+=min(a*l,a*h);hi+=max(a*l,a*h)
            z=F(float(p[i,j,2]));e=max(e,abs(z-lo),abs(z-hi));lower=max(lower,lo-z,z-hi)
    h=F(1,n-1);pos=e+(xx+2*xy+yy)*h*h/8;ex=(xx/2+xy)*h+2*e/h;ey=(yy/2+xy)*h+2*e/h;ang=ex*ex+ey*ey
    return dict(vertex_upper=float(e),vertex_lower=float(lower),position=float(pos),position_exact=str(pos),angular_deg=sqrt(float(ang))*180/np.pi,angular_squared=str(ang),curvature_upper=float(max(xx+xy,yy+xy)),position_pass=pos<=F(1,10000),angular_pass=ang<=F(1745,100000)**2,vertex_violation=lower>F(1,10000),triangles=native['triangles'])


def fixtures(seed):
    rng=np.random.default_rng(seed);rows=[];meshes={}
    for i in range(3):
        # Two signed features, dyadic coordinates/widths, exact coefficients.
        terms=[('compact',(F(int(rng.integers(5,8)),16),F(7,16),F(1,4),F(5,16)),F(int(rng.integers(1,4)),1000)),('gaussian',(F(11,16),F(int(rng.integers(8,12)),16),F(5,16),F(1,4)),-F(int(rng.integers(1,4)),1000))]
        key='graph-'+str(i);rows.append(dict(id=key,terms=[(k,list(map(str,q)),str(a)) for k,q,a in terms]));meshes[key+'-reference']=mesh(terms,257);meshes[key+'-candidate']=mesh(terms,129)
    return rows,meshes


def isolate(target):
    # exp(-x) strictly decreases on [0,2]; outward rational evaluation.
    l,h=F(0),F(2);assert expneg(l)[0]>target and expneg(h)[1]<target
    for _ in range(40):
        m=(l+h)/2;a,b=expneg(m)
        if a>target:l=m
        elif b<target:h=m
        else:break
    return [str(l),str(h)]


def rays(seed):
    # F(x)=((exp(-x)-c1)*(exp(-x)-c2))^2. Solve in y=exp(-x).
    # Rational offset chosen so quadratic roots have rational y: delta differs
    # for each sign, so use rational bisection in y on monotone branches.
    rng=np.random.default_rng(seed);rows=[]
    for i in range(8):
        c1=F(int(rng.integers(30,43)),100);c2=F(int(rng.integers(63,77)),100);delta=F(1,10**int(rng.integers(3,7)));m=(c1+c2)/2
        def p(y):return (y-c1)*(y-c2)
        assert p(F(1,5))>delta and p(m)<-delta and p(F(9,10))>delta
        def bracket(a,b,target):
            assert (p(a)-target)*(p(b)-target)<0
            for _ in range(35):
                v=(a+b)/2;z=p(v)-target
                if z==0:return v,v
                if (p(a)-target)*z>0:a=v
                else:b=v
            return a,b
        intervals=[]
        for sign in (-1,1):
            for a,b in ((F(1,5),m),(m,F(9,10))):
                l,h=bracket(a,b,sign*delta);intervals.append([isolate(h)[0],isolate(l)[1]])
        intervals.sort(key=lambda r:F(r[0]));assert all(F(a[1])<F(b[0]) for a,b in zip(intervals,intervals[1:]));rows.extend([dict(id=i,kind='four',intervals=intervals),dict(id=i,kind='two-tangencies',intervals=[isolate(c2),isolate(c1)]),dict(id=i,kind='miss',intervals=[])])
    return rows
