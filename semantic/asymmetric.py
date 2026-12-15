"""Restricted asymmetric Gaussian double contacts with exact local concavity."""
import json,sys
from fractions import Fraction as F
from certified.oracle import expneg
import numpy as np


def contact(c,s,t,d,k):
    # q_left(c)=d, q_right(c)=-d. Amplitudes k*s and k*t cancel derivatives.
    c,s,t,d,k=map(F,(c,s,t,d,k));assert 0<s<t and 0<d<=F(3,8) and k>0
    a,b=k*s,k*t;l,r=c-d*s,c+d*t;h=s/16;assert 0<c-h<c+h<1
    # On this neighborhood both absolute normalized distances are <=7/16.
    Q=d+h/s;assert Q<F(1,2);E=expneg(d*d);P=(a+b)*E[0],(a+b)*E[1]
    low_exp=expneg(Q*Q)[0];H=(4*Q*Q-2)*low_exp*(a/s**2+b/t**2)
    assert H<0
    # Derivative at c is identically zero, value exactly (a+b)exp(-d^2).
    # Strict concavity and exact derivative identity imply unique local double contact.
    return dict(center=str(c),centers=[str(l),str(r)],widths=[str(s),str(t)],amplitudes=[str(a),str(b)],q=str(d),neighborhood=[str(c-h),str(c+h)],level_interval=list(map(str,P)),second_upper=str(H),second_upper_float=float(H),unique_local_double=True)


def study(seed):
    r=np.random.default_rng(seed);return [contact(F(int(r.integers(40,61)),100),F(int(r.integers(9,14)),100),F(int(r.integers(18,25)),100),F(int(r.integers(2,4)),8),F(int(r.integers(1,5)),2)) for _ in range(6)]

if __name__=='__main__':print(json.dumps(study(int(sys.argv[1])),indent=2))
