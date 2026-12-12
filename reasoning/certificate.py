"""Conditional Taylor envelopes, finite-family ambiguity and symmetric Gaussian contacts."""
from fractions import Fraction as F
from certified.oracle import expneg
from structural.differential import isolate
import numpy as np


def cover(sites,H,depth):
    # Continuous residual Taylor bound on rational cells. Known componentwise
    # Hessian bound H for residual after subtracting a declared prior quadratic.
    sites=[tuple(map(F,p)) for p in sites];H=F(H);worst=F(0);leaves=0;unresolved=0
    def visit(x,y,h,k):
        nonlocal worst,leaves,unresolved
        R=min(abs(x+h/2-u)+abs(y+h/2-v)+h for u,v in sites);e=H*R*R/2
        if e<=F(1,10000) or k==depth:
            leaves+=1;worst=max(worst,e);unresolved+=e>F(1,10000);return
        h/=2
        for i in (0,1):
            for j in (0,1):visit(x+i*h,y+j*h,h,k+1)
    visit(F(0),F(0),F(1),0);return dict(leaves=leaves,unresolved=unresolved,upper=float(worst),exact=str(worst),passed=unresolved==0)


def envelopes(seed):
    rng=np.random.default_rng(seed);sites=[(F(i,5),F(j,5)) for i in range(6) for j in range(6)];rows=[]
    # Hypothesis: a priori residual Hessian bound after known quadratic trend.
    # Simulated true residual cubic coefficient <= H/6 on unit square.
    for i in range(6):
        H=F(int(rng.integers(1,5)),10000 if i<3 else 100);a=H/6
        z=[a*(u**3+v**3) for u,v in sites];g=[(3*a*u*u,3*a*v*v) for u,v in sites]
        # Verify exact residual jets and record all data, not use true a to tighten bound.
        rows.append(dict(id=i,H=str(H),readings=108,sites=[[str(x) for x in p] for p in sites],values=list(map(str,z)),gradients=[[str(x) for x in p] for p in g],fixed=cover(sites,H,4),adaptive=cover(sites,H,7)))
    return rows


def finite_bank(seed):
    # Exact finite dictionary of compact profiles, no claim about a continuous family.
    rng=np.random.default_rng(seed);centers=[F(i,40) for i in range(5,36)];width=F(1,20);amp=F(1,40)
    def jet(x,c):
        t=(x-c)/width;r=max(1-t*t,0);return amp*r**3,-6*amp*t*r*r/width
    bank=[None]+centers;rows=[];pool=[F(i,200) for i in range(201)]
    def value(x,c,ch):return F(0) if c is None else jet(x,c)[ch]
    for i in range(12):
        target=bank[int(rng.integers(len(bank)))];initial=[F(j,5) for j in range(6)];live=[c for c in bank if all(value(x,c,0)==value(x,target,0) for x in initial)];before=len(live);trace=[]
        for _ in range(12):
            # Minimize the largest exact signature class, independent of target.
            def score(q):
                x,ch=q;groups={}
                for c in live:
                    v=value(x,c,ch);groups[v]=groups.get(v,0)+1
                return max(groups.values())
            x,ch=min(((x,ch) for x in pool for ch in (0,1)),key=score);v=value(x,target,ch);live=[c for c in live if value(x,c,ch)==v];trace.append([str(x),ch,str(v)])
        rows.append(dict(id=i,target=str(target),before=before,remaining=len(live),readings=18,trace=trace,unique=len(live)==1))
    return rows


def tangencies(seed):
    rng=np.random.default_rng(seed);rows=[]
    for i in range(6):
        c=F(int(rng.integers(40,61)),100);s=F(1,5);d=F(int(rng.integers(4,12)),100);a=F(int(rng.integers(1,5)),5)
        # Symmetric equal-width positive pair. If 2d^2<s^2, tanh(z)<z
        # proves strict decrease away from c and unique global peak.
        assert 2*d*d<s*s;E=expneg((d/s)**2);peak=(2*a*E[0],2*a*E[1]);factor=4*a*(2*d*d-s*s)/s**4;second=(factor*E[1],factor*E[0]);assert second[1]<0
        terms=[(a,c-d,s),(a,c+d,s)];eps=F(1,10000);lo=peak[0]-eps;hi=peak[1]+eps
        two=isolate(terms,-lo,depth=18);miss=isolate(terms,-hi,depth=18)
        rows.append(dict(id=i,center=str(c),width=str(s),separation=str(d),amplitude=str(a),peak_interval=list(map(str,peak)),second_interval=list(map(str,second)),exact_double=True,two=two,miss=miss))
    return rows
