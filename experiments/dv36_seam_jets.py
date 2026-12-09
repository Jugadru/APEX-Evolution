"""Original synthetic seam experiment; analytic jets, not mesh certification."""
import json
import math
import numpy as np

# Frozen gates: world-space metres, radians, inverse metres.
G0, G1, G2 = 1e-9, 1e-7, 1e-8
BASE = (.8, .3, -.4, 0., 0.)  # z = a*x*x + b*x*y + c*y*y + d*x + e
IDENTITY = (1., 0., 0., 1.)  # x=s*u+q*u*u; y=r*u+t*v


def jet(v, coeff, chart):
    a,b,c,d,e = coeff
    s,q,r,t = chart
    y = t*v
    fx,fy = b*y+d,2*c*y
    p = np.array([0.,y,c*y*y+e])
    J = np.array([[s,0.],[r,t],[fx*s+fy*r,fy*t]])
    D = np.array([[2*q,0.,0.],[0.,0.,0.],
                  [2*a*s*s+2*b*s*r+2*c*r*r+2*q*fx,b*s*t+2*c*r*t,2*c*t*t]])
    return p,J,D


def geometry(j):
    p,J,D = j
    n = np.cross(J[:,0],J[:,1]); n /= np.linalg.norm(n)
    L,M,N = n@D
    B = np.array([[L,M],[M,N]])
    # Orthogonal world tangent basis; R maps chart velocities into that basis.
    Q,R = np.linalg.qr(J,mode='reduced'); inv = np.linalg.inv(R)
    S = Q@inv.T@B@inv@Q.T
    return p,n,S


def assess(coeff,chart,reverse=False):
    errors = np.zeros(4)
    for v in np.linspace(-.4,.4,41):
        left=jet(v,BASE,IDENTITY); right=jet(-v if reverse else v,coeff,chart)
        p,n,S=geometry(left); P,N,T=geometry(right)
        angle=math.atan2(np.linalg.norm(np.cross(n,N)),float(n@N))
        errors=np.maximum(errors,[np.linalg.norm(p-P),angle,np.linalg.norm(S-T,ord=2),np.linalg.norm(left[2]-right[2])])
    g0,g1,g2=errors[:3] <= (G0,G1,G2)
    level='G2' if g0 and g1 and g2 else 'G1' if g0 and g1 else 'G0' if g0 else 'FAIL_G0'
    return dict(level=level,position_m=float(errors[0]),normal_rad=float(errors[1]),tensor_per_m=float(errors[2]),raw_second_jet_difference=float(errors[3]))


def main():
    cases=[('same_chart',BASE,IDENTITY,False,'G2'),
           ('scaled_nonlinear_sheared',BASE,(2.,.7,.5,1.),False,'G2'),
           ('curvature_jump',(1.3,.3,-.4,0.,0.),IDENTITY,False,'G1'),
           ('normal_jump',(.8,.3,-.4,.1,0.),IDENTITY,False,'G0'),
           ('position_gap',(.8,.3,-.4,0.,.001),IDENTITY,False,'FAIL_G0'),
           ('reversed_winding',BASE,(1.,0.,0.,-1.),True,'G0')]
    results={}
    for name,coeff,chart,reverse,expected in cases:
        row=assess(coeff,chart,reverse); assert row['level']==expected,(name,row); results[name]=row
    assert results['scaled_nonlinear_sheared']['raw_second_jet_difference']>1
    # Independent analytic curvature at origin: graph has zero gradient,
    # so its world tangent curvature tensor is precisely the graph Hessian.
    _,_,S=geometry(jet(0.,BASE,(2.,.7,.5,1.)))
    expected=np.array([[1.6,.3,0.],[.3,-.8,0.],[0.,0.,0.]])
    assert np.max(np.abs(S-expected))<G2
    # Equal eigenvalues alone are insufficient at a point: rotate anisotropy.
    _,_,A=geometry(jet(0.,(.8,0.,-.4,0.,0.),IDENTITY))
    _,_,B=geometry(jet(0.,(-.4,0.,.8,0.,0.),IDENTITY))
    assert np.allclose(np.linalg.eigvalsh(A),np.linalg.eigvalsh(B),atol=G2,rtol=0)
    difference=float(np.linalg.norm(A-B,ord=2)); assert difference>G2
    print(json.dumps(dict(samples_per_seam=41,gates=[G0,G1,G2],cases=results,rotated_anisotropy_tensor_difference_per_m=difference,origin_hessian_check='PASS',assertions='PASS'),indent=2))


if __name__=='__main__':main()
