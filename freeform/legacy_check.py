"""Supplemental frozen-model audit: preserve Discovery 0.2.1's 6-point stencil and cross samples."""
from fractions import Fraction as F
import json,sys
from pathlib import Path
import numpy as np
from discovery.fit import discover,predict,P
from freeform.bench import observe
from freeform.learn import select
from freeform.oracle import certificate

def pi_witness():
    def atan_inv(k,n):return sum((F((-1)**i,(2*i+1)*k**(2*i+1)) for i in range(n)),F(0))
    n=40;value=16*atan_inv(5,n)-4*atan_inv(239,n);err=F(16,(2*n+1)*5**(2*n+1))+F(4,(2*n+1)*239**(2*n+1))
    p=F('3.14159265358979323846264338327950288419716939937510');bound=abs(p-value)+err
    assert bound<F(1,10**49);return float(bound)
def original_estimate(fn,seams):
    h=.0005;x=np.arange(1,7,dtype=float);jumps=np.zeros(3)
    for axis in (0,1):
        for k in seams:
            for cross in np.linspace(0,1,9):
                sides=[]
                for sign in (-1,1):
                    t=k+sign*h*x;other=np.full(6,cross);u,v=(t,other) if axis==0 else (other,t)
                    c=np.polynomial.polynomial.polyfit(sign*x,fn(u,v),5);sides.append(np.array([c[0],c[1]/h,2*c[2]/h**2]))
                jumps=np.maximum(jumps,abs(sides[0]-sides[1]))
    return jumps.tolist()
def run(paths):
    out=[]
    for path in paths:
        r=json.loads((path/'math.json').read_text());rows=[]
        for row in r['records']:
            t=row['task'];obs,val=observe(t);name,fn,e=select(obs,val)[0]
            prior,_=discover(obs,val);old=lambda u,v:predict(prior,u,v);ov=float(max(abs(old(*val[:2])-val[2])))
            if ov<=e+1e-12:name,fn='previous',old
            assert name==row['selected']
            seams=sorted(set([1/3,2/3]+[i/8 for i in range(1,8)]));j=original_estimate(fn,seams);rows.append(dict(id=t['id'],method=name,jumps=j,pass_original_stencil=max(j)<=P['continuity']))
        out.append(dict(run=path.name,rows=rows))
    return dict(pi_bound=pi_witness(),certificate=certificate(),runs=out)
if __name__=='__main__':print(json.dumps(run([Path(s) for s in sys.argv[1:]]),indent=2))
