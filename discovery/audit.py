"""Independent geometry/topology and one-sided C2 checks; no selection feedback."""
import math, collections
import numpy as np
from discovery.fit import P,grid,predict
from academy.verify import qa as old_qa, continuity as old_continuity
from academy.geometry import mesh as old_mesh

def truth(t,u,v):
    if 'old' in t:
        a,b,c,d,_,_=t['old']['coeff'];w=2*v-1
        return (((d*u+c)*u+b)*u+a+.16*math.sin(4*math.pi*u))*(1-.35*w*w)+.08*(w+1)*u
    a,b,c,d,e=t['params'];z=.65+.12*a*u+.09*b*v+.1*c*u*v-.08*d*v*v
    if t['family']=='polynomial':return z+.3*e*u**5*v**2-.2*b*u**2*v**3
    if t['family']=='local-knot':return z+1.5*a*max(u-.5,0)**3-2*b*max(v-.375,0)**3+.4*u*v*max(u-.5,0)**3
    if t['family']=='transverse-wave':return z+.09*c*math.sin(4*math.pi*v)*(.5+u*u)
    return z+.25*math.exp(-((u-.43*a)**2+(v-.55*b)**2)/.016)
def mesh(t,model=None):
    # Reuse the audited topology, replace top heights only.
    m=old_mesh(t.get('old',dict(family='global',coeff=[1,0,0,0,0,0])),'reference'); n=(P['grid_u']+1)*(P['grid_v']+1);u,v=grid(P['grid_u']+1,P['grid_v']+1)
    z=np.array([truth(t,x,y) for x,y in zip(u,v)]) if model is None else predict(model,u,v)
    m['vertices']=[(a,b,float(z[i])) if i<n else (a,b,c) for i,(a,b,c) in enumerate(m['vertices'])];return m

def c2(model):
    # Independently estimate one-sided derivatives with degree-5 local interpolants.
    # Always check legacy joins as well as every internal knot in both directions.
    jumps=np.zeros(3);h=0.0005; x=np.arange(1,7,dtype=float)
    for axis in (0,1):
        spec=model['spec'][axis];knots=set([1/3,2/3]+(list(spec[1]) if spec[0]=='spline' else []))
        for k in knots:
            for cross in np.linspace(0,1,9):
                sides=[]
                for sign in (-1,1):
                    t=k+sign*h*x;other=np.full(6,cross);u,v=(t,other) if axis==0 else (other,t)
                    c=np.polynomial.polynomial.polyfit(sign*x,predict(model,u,v),5)
                    sides.append(np.array([c[0],c[1]/h,2*c[2]/h**2]))
                jumps=np.maximum(jumps,abs(sides[0]-sides[1]))
    return jumps.tolist()
def audit(t,m,model):
    # Use previous topology oracle on a synthetic target of constant 1 after translating top heights,
    # plus independent pointwise target error and positive clearance on original native vertices.
    v=np.asarray(m['vertices']); n=(P['grid_u']+1)*(P['grid_v']+1);u,w=grid(P['grid_u']+1,P['grid_v']+1)
    if v.shape!=(2*n,3) or not np.isfinite(v).all():return dict(pass_geometry=False)
    expected=np.array([truth(t,x,y) for x,y in zip(u,w)]);err=float(max(abs(v[:n,2]-expected)))
    edges=collections.Counter();oriented=collections.Counter();deg=0;volume=0.;valid=True
    for f in m['faces']:
        if len(f)!=4 or len(set(f))!=4 or min(f)<0 or max(f)>=len(v):valid=False;break
        for a,b in zip(f,f[1:]+f[:1]):k=tuple(sorted((a,b)));edges[k]+=1;oriented[k]+=1 if a<b else -1
        for j in (1,2):
            a,b,c=v[[f[0],f[j],f[j+1]]];cross=np.cross(b-a,c-a);deg+=int(np.dot(cross,cross)<=1e-20);volume+=float(np.dot(a,cross)/6)
    coords=bool(np.max(abs(v[:n,0]-(2*u-1)))<1e-6 and np.max(abs(v[:n,1]-(1.2*w-.6)))<1e-6 and np.max(abs(v[n:,:2]-v[:n,:2]))<1e-6 and np.max(abs(v[n:,2]))<1e-6)
    manifold=valid and len(m['faces'])==2*P['grid_u']*P['grid_v']+2*(P['grid_u']+P['grid_v']) and all(c==2 and oriented[k]==0 for k,c in edges.items())
    a,b=grid(P['dense_u'],P['dense_v']);dense=float(max(abs(predict(model,a,b)-np.array([truth(t,x,y) for x,y in zip(a,b)])))) if model is not None else 0.
    continuity=c2(model) if model is not None else None
    out=dict(max_error=err,dense_error=dense,continuity=continuity,degenerate=deg,manifold=bool(manifold),volume=volume,clearance=float(v[:n,2].min()))
    out['pass_geometry']=bool(coords and manifold and not deg and volume>0 and out['clearance']>0 and max(err,dense)<=P['height'] and (continuity is None or max(continuity)<=P['continuity']))
    if 'old' in t:
        out['legacy_qa']=old_qa(t['old'],m);out['legacy_continuity']=old_continuity(m);out['legacy_pass']=bool(out['legacy_qa']['pass_geometry'] and max(out['legacy_continuity'])<=P['continuity'])
    return out
