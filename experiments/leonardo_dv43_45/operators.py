"""Scoped operator dispatch: metadata supplied by caller, no inferred anatomy."""
import numpy as np
from scipy.interpolate import RectBivariateSpline
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from shapely import Polygon, constrained_delaunay_triangles
from prior_operators import grid, faces, harmonic, invert, predict, norm

def select(s):
    if s.get('production') or s.get('global_collision_required'): return 'ABSTAIN'
    k=s.get('intent')
    if k=='fit' and s.get('registered_uv') and s.get('smooth'):return 'xyz_spline'
    if k=='retopology' and s.get('disk') and s.get('ordered_corners'):return 'harmonic_quad'
    if k=='trim' and s.get('planar_domain') and s.get('explicit_loops'):return 'constrained_trim'
    if k=='sculpt' and s.get('intrinsic_chart'):return 'chart_brush'
    if k=='repair' and s.get('height_chart') and s.get('sparse_corruption') and s.get('semantic_mask_known'):return 'local_repair'
    return 'ABSTAIN'

def xyz_spline(samples,u,v,query,degree=5):
    p=np.asarray(samples).reshape(len(u),len(v),3)
    return np.stack([RectBivariateSpline(u,v,p[:,:,k],kx=degree,ky=degree).ev(*query.T) for k in range(3)],1)

def harmonic_quad(x,f,corners,n=33,m=25):
    uv=harmonic(x,f,corners);t=uv[f];a=t[:,1]-t[:,0];b=t[:,2]-t[:,0];det=a[:,0]*b[:,1]-a[:,1]*b[:,0]
    if min(det)<=0:raise ValueError('nonpositive chart')
    q,g=faces(n,m);return invert(x,f,uv,grid(n,m)),q,g,float(min(det))

def constrained_trim(outer,inner,levels=3):
    poly=Polygon(outer,[inner]);
    if not poly.is_valid or poly.area<=0:raise ValueError('invalid trim')
    vertices=[];ix={};f=[]
    def idx(p):
        p=tuple(p)
        if p not in ix:ix[p]=len(vertices);vertices.append(p)
        return ix[p]
    for tri in constrained_delaunay_triangles(poly).geoms:
        pts=list(tri.exterior.coords)[:3];a,b,c=map(np.array,pts);e=b-a;g=c-a
        if e[0]*g[1]-e[1]*g[0]<0:pts[1],pts[2]=pts[2],pts[1]
        f.append([idx(p) for p in pts])
    for _ in range(levels):
        out=[]; mids={}
        def mid(a,b):
            k=tuple(sorted((a,b)))
            if k not in mids:mids[k]=idx((np.array(vertices[a])+vertices[b])/2)
            return mids[k]
        for a,b,c in f:
            i,j,k=mid(a,b),mid(b,c),mid(c,a);out.extend([[a,i,k],[i,b,j],[k,j,c],[i,j,k]])
        f=out
    return np.array(vertices),np.array(f),poly.area

def chart_brush(x,chart,seed,radius=.19,amplitude=.018,direction=(0,0,1)):
    d=np.linalg.norm(chart-chart[seed],axis=1);q=d/radius;w=np.maximum(1-q,0)**4*(1+4*q)
    return x+amplitude*w[:,None]*np.asarray(direction),d

def local_repair(xy,z,protected):
    flags=(abs(z-predict(xy,z,xy,32))>.002)&~protected
    fixed=z.copy()
    if flags.any():fixed[flags]=predict(xy,z,xy[flags],32,flags)
    post=(abs(fixed-predict(xy,fixed,xy,32))>.002)&~protected
    return fixed,flags,post

OPERATORS={'xyz_spline':xyz_spline,'harmonic_quad':harmonic_quad,'constrained_trim':constrained_trim,'chart_brush':chart_brush,'local_repair':local_repair}
def execute(spec,*args,**kwargs):
    name=select(spec)
    if name=='ABSTAIN':raise ValueError('unsupported contract: no edit authorized')
    return OPERATORS[name](*args,**kwargs)
