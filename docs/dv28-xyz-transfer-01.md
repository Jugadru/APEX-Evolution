# DV28-XYZ-T01 — transfer experiment (2026-12-09)

Status: confirmed within synthetic scope only. G7.4.0 preflight, not MP4-27 geometry, not DV26/DV29 completion. Source skill: ARTISTIC_MEMORY.md DV28 at c00555035d5f0c27626c09901396e79cadd8756c. Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, OPENBLAS_NUM_THREADS=1.

## Frozen criteria before execution
Position <= 1e-6 m, first derivative vector residual <= 1e-7 m/parameter, second <= 1e-6 m/parameter², independent one-sided six-point stencils at h=.002 on 33 boundary samples; minimum sampled Jacobian norm >= .005 m²/parameter² on 129x65; longitudinal derivative z >= .03 m/parameter (fixture-specific); rigid rotation/translation equivariance <= 1e-10 m. Cubic uses position/tangent; quintic uses additional second derivatives. Equal sampling, NOT equal input information. Two normal fixtures and one deliberately adverse third. G7.4 camera and geometry gates unchanged.

## Observed results
| case | degree | max second derivative error | min Jacobian | min longitudinal derivative | result |
|---|---:|---:|---:|---:|---|
| A | 3 | .21316664784133507 | .043201238057448285 | .24 | FAIL |
| A | 5 | 2.7454703243887493e-10 | .042786848528511154 | .2375 | PASS |
| B | 3 | .9766780430522134 | .055561797761402604 | .22 | FAIL |
| B | 5 | 1.5793933066895436e-10 | .056345942595344034 | .22 | PASS |
| adverse | 3 | 12.171741863839255 | .055561797761402604 | .22 | FAIL |
| adverse | 5 | 1.7393102774188872e-10 | .0007580711801449128 | -.3729990404844285 | FAIL |

All six: position residual zero; first derivative residual <=2.044e-13; equivariance residual <=2.487e-16 m. Three assertion groups passed. A quintic can exactly match jets yet fold in a declared direction and approach singularity. Do not infer full G2, global injectivity, Class-A or artistic fidelity from these numbers. No native import or vehicle model created. No production promotion. No external/private assets.

## Reproduction (original synthetic source, same operations)
Run with Python and pinned NumPy/SciPy. This is the numerical core of the locally executed script.
```python
import numpy as np
from scipy.interpolate import BPoly

def jets(v, case):
    v=np.asarray(v); z=np.zeros_like(v); o=np.ones_like(v)
    stack=lambda *p: np.stack(p,axis=-1)
    if case==0:
        a=stack(.050+.015*np.cos(np.pi*v), .18*(v-.5), z)
        b=stack(.055+.025*np.sin(np.pi*v), .18*(v-.5)+.025, .24*o)
        da=stack(-.15*o,.025*o,.24*o); db=stack(.16*o,.025*o,.24*o)
        dda=stack(.30+.02*np.sin(np.pi*v),.03*o,.04*o)
        ddb=stack(.32-.04*np.cos(np.pi*v),-.02*o,-.04*o)
    else:
        a=stack(.03*np.sin(np.pi*v),.21*(v-.5),z)
        b=stack(.08+.04*np.cos(np.pi*v),.19*(v-.5)+.02,.27*o)
        da=stack(.16*o,.02*o,.22*o); db=stack(-.09*o,-.03*o,.29*o)
        dda=stack(-.25*o,.04*np.sin(np.pi*v),.12*o)
        ddb=stack(.17*o,.03*np.cos(np.pi*v),-.09*o)
        if case==2:
            dda=dda.copy(); ddb=ddb.copy(); dda[...,2]=-12; ddb[...,2]=12
    return np.array([a,da,dda]),np.array([b,db,ddb])

def bridge(v,case,order):
    a,b=jets(v,case)
    return BPoly.from_derivatives([0.,1.],[a[:order],b[:order]])

def stencil(h,sign,d):
    t=sign*np.arange(6,dtype=float)
    A=np.array([t**k for k in range(6)])
    rhs=np.zeros(6); rhs[d]=1 if d==1 else 2
    return np.linalg.solve(A,rhs)/h**d

def measure(case,order):
    v=np.linspace(0,1,33); u=np.linspace(0,1,129); w=np.linspace(0,1,65)
    p=bridge(v,case,order); a,b=jets(v,case)
    endpoint=[]
    for x,sign,J in [(0,1,a),(1,-1,b)]:
        samples=p(x+sign*.002*np.arange(6))
        endpoint.append([float(np.max(np.linalg.norm((samples[0] if d==0 else np.tensordot(stencil(.002,sign,d),samples,axes=1))-J[d],axis=-1))) for d in range(3)])
    p2=bridge(w,case,order); surf=p2(u); du=p2.derivative()(u); dv=np.gradient(surf,w,axis=1,edge_order=2)
    jac=float(np.min(np.linalg.norm(np.cross(du,dv),axis=-1)))
    longitudinal=float(np.min(du[...,2])); e=np.max(endpoint,axis=0)
    Q=np.array([[0.,0.,1.],[1.,0.,0.],[0.,1.,0.]])
    T=np.array([.37,-.13,.25]); aj=a@Q.T; bj=b@Q.T; aj[0]+=T; bj[0]+=T
    q=BPoly.from_derivatives([0.,1.],[aj[:order],bj[:order]])
    equiv=float(np.max(np.linalg.norm(q(u)-(p(u)@Q.T+T),axis=-1)))
    passed=bool(np.all(e<=[1e-6,1e-7,1e-6]) and jac>=.005 and longitudinal>=.03 and equiv<=1e-10)
    return dict(case=case,degree=2*order-1,endpoint_max=e.tolist(),jacobian_min=jac,longitudinal_min=longitudinal,equivariance_max=equiv,passed=passed)
rows=[measure(c,o) for c in range(3) for o in (2,3)]
assert [r['passed'] for r in rows]==[False,True,False,True,False,False],rows
assert all(r['endpoint_max'][0]<=1e-6 and r['endpoint_max'][1]<=1e-7 for r in rows)
assert rows[5]['endpoint_max'][2]<=1e-6 and rows[5]['longitudinal_min']<.03
print(rows)
```

## Transfer rule
For integrated automotive panels: define semantic boundaries and jets in world-space; evaluate interior Jacobian, normal/curvature flow, boundaries/corners, nonadjacent intersections, protected neighboring components, and actual multi-view appearance. A directional derivative gate is specific to a monotone fixture, not a universal ban on folds. Use constrained jets, extra patches or a different representation if the chosen shape fails; preserve negative examples. Real MP4-27 experiments and independent art review remain NOT_RUN. No model weights changed.
