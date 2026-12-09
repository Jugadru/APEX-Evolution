"""Rational interval stencil; exact represented parameters, bounded exponential."""
from fractions import Fraction as F
from math import factorial
from freeform.oracle import weights,certificate
S=10**45

def expneg(x):
    assert x>=0
    if x>=150:return F(0),F(1,S)
    k=0
    while x>1:x/=2;k+=1
    term=F(1);s=term
    for i in range(1,42):term=-term*x/i;s+=term
    lo=s;hi=s-term*x/42
    def down(a):return F(a.numerator*S//a.denominator,S)
    def up(a):return -down(-a)
    lo,hi=down(lo),up(hi)
    for _ in range(k):lo,hi=down(lo*lo),up(hi*hi)
    return lo,hi

def value(p,u,v):
    a,b,c,d,e,f=p[:6];lo=hi=a+b*u+c*v+d*u*v+e*u*u+f*v*v
    for i in range(6,len(p),5):
        a,x,y,s,t=p[i:i+5];l,h=expneg(((u-x)/s)**2+((v-y)/t)**2);lo+=min(a*l,a*h);hi+=max(a*l,a*h)
    return lo,hi

def derivative_bound(p,axis,n=7):
    # d^n exp(-z^2)=H_n(z)exp(-z^2), recurrence H'= -2zH + H'.
    c=[1]
    for _ in range(n):
        q=[0]*(len(c)+1)
        for i,a in enumerate(c):
            q[i+1]-=2*a
            if i:q[i-1]+=i*a
        c=q
    # |z|^j exp(-z²) <= j! for integer j>=0 (split |z|<=1 and >1).
    B=sum(abs(a)*factorial(j) for j,a in enumerate(c))
    return sum(abs(p[i])*B/p[i+3+axis]**n for i in range(6,len(p),5))

def jump(p,axis,k,c,h=F(1,100000),d=2):
    p=list(map(F,p));w=weights(list(map(F,range(1,8))),d);B=derivative_bound(p,axis)
    lo=hi=F(0)
    for sign in (-1,1):
        for i,a in enumerate(w,1):
            x=k+sign*i*h;u,v=(x,c) if axis==0 else (c,x);l,r=value(p,u,v);a*=sign**d*sign/h**d
            lo+=min(a*l,a*r);hi+=max(a*l,a*r)
    err=2*B*h**(7-d)*sum(abs(a)*i**7 for i,a in enumerate(w,1))/factorial(7)
    return lo-err,hi+err,err

def study(p):
    # All historical coarse check seams and cross sections, both chart axes.
    seams=sorted(set([F(1,3),F(2,3)]+[F(i,8) for i in range(1,8)]));rows=[]
    for axis in (0,1):
        for k in seams:
            for c in (F(1,10),F(1,2),F(9,10)):
                l,r,e=jump(p,axis,k,c);rows.append([float(l),float(r),float(e)])
    return dict(sites=len(rows),max_abs_bound=max(max(abs(x[0]),abs(x[1])) for x in rows),max_truncation=max(x[2] for x in rows),contains_zero=all(x[0]<=0<=x[1] for x in rows),legacy=certificate())
