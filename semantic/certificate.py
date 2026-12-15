"""Exact conditional bounds on a compact curved panel, and asymmetric Gaussian cuts."""
from fractions import Fraction as F
from functools import lru_cache
import numpy as np
from structural.differential import isolate

E=F(1,2**22)
ANGLE=F(1745,100000)

def profile(q,p):return max(1-q*q,0)**p

def value(terms,x,y):
    return F(7,10)+(x-F(1,2))/4+(y-F(1,2))/8+sum(a*profile((y-c-b*(x-F(1,2))-k*(x-F(1,2))**2)/w,p) for p,a,c,b,k,w in terms)

@lru_cache(maxsize=None)
def bounds(terms,l,r):
    # Cover all u in [0,1], over one y strip. Compact derivatives vanish outside support.
    xx=xy=yy=F(0)
    for p,a,c,b,k,w in terms:
        span=abs(b)/2+abs(k)/4;ql=(l-c-span)/w;qr=(r-c+span)/w
        if ql>=1 or qr<=-1:continue
        mn=0 if ql<=0<=qr else min(ql*ql,qr*qr);mx=min(F(1),max(ql*ql,qr*qr));m=max(1-mn,0);a=abs(a);d=abs(b)+abs(k)
        # |phi'|<=2p |q| (1-q²)^(p-1), |phi''|<=2p (1-q²)^(p-1)+4p(p-1) q² (1-q²)^(p-2).
        # |q|<=1, use conservative exact bound.
        B1=2*p*m**(p-1);B2=2*p*m**(p-1)+4*p*(p-1)*mx*m**(p-2)
        xx+=a*(B2*d*d/w**2+B1*2*abs(k)/w);xy+=a*B2*d/w**2;yy+=a*B2/w**2
    return xx,xy,yy

def cell(terms,l,r,dx,e=E):
    xx,xy,yy=bounds(terms,l,r);dy=r-l;pos=e+(xx*dx*dx+2*xy*dx*dy+yy*dy*dy)/8
    # Right triangle gradient is given by two axis secants. For any point in rectangle.
    gx=xx*dx/2+xy*dy+2*e/dx;gy=yy*dy/2+xy*dx+2*e/dy
    return pos,gx*gx+gy*gy

def stations(terms,dx):
    def refine(l,r,k):
        pos,ang=cell(terms,l,r,dx)
        if (pos<=F(1,10000) and ang<=ANGLE**2) or k==10:return [l,r]
        m=(l+r)/2;return refine(l,m,k+1)[:-1]+refine(m,r,k+1)
    return refine(F(0),F(1),0)

def mesh(terms,x,y):
    ny=len(y);return dict(vertices=[[float(u-F(1,2)),float(v-F(1,2)),float(value(terms,u,v))] for u in x for v in y],faces=[[i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1] for i in range(len(x)-1) for j in range(ny-1)])

def certify(n,terms,x,y):
    nx,ny=len(x),len(y);assert n['faces']==[[i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1] for i in range(nx-1) for j in range(ny-1)] and n['triangles']==2*(nx-1)*(ny-1)
    e=F(0)
    for i,u in enumerate(x):
        for j,v in enumerate(y):
            a,b,z=map(F,n['vertices'][i*ny+j]);assert a==u-F(1,2) and b==v-F(1,2);e=max(e,abs(z-value(terms,u,v)))
    q=[cell(terms,l,r,x[1]-x[0],e) for l,r in zip(y[:-1],y[1:])];pos=max(t[0] for t in q);ang=max(t[1] for t in q)
    return dict(triangles=n['triangles'],vertex_error=float(e),position=float(pos),position_exact=str(pos),angle_deg=float(ang)**.5*180/np.pi,angular_squared=str(ang),passed=bool(e<=E and pos<=F(1,10000) and ang<=ANGLE**2))

def fixtures(seed):
    rng=np.random.default_rng(seed);rows=[];meshes={};x=[F(i,128) for i in range(129)];ref=[F(i,256) for i in range(257)]
    for i in range(2):
        terms=((5,F(int(rng.integers(1,3)),1000),F(3,8),F(1,16),F(int(rng.integers(1,3)),32),F(1,4)),(7,-F(int(rng.integers(1,3)),1000),F(5,8),-F(1,16),F(1,16),F(5,16)))
        y=stations(terms,F(1,128));k='trim-'+str(i);rows.append(dict(id=k,terms=[[str(t) for t in p] for p in terms],x=list(map(str,x)),y=list(map(str,y))));meshes[k+'-reference']=mesh(terms,ref,ref);meshes[k+'-candidate']=mesh(terms,x,y)
    return rows,meshes

def occlusion(seed):
    # Two exact profiles, same visible observations and jets outside hidden strip; known alternatives.
    rng=np.random.default_rng(seed);out=[];pool=[F(i,200) for i in range(201)]
    for i in range(12):
        c=F(int(rng.integers(45,56)),100);w=F(1,20);a=F(int(rng.integers(2,5)),100);visible=[x for x in pool if abs(x-c)>=w];hidden=[x for x in pool if abs(x-c)<w];assert all(profile((x-c)/w,5)==0 for x in visible)
        # Exact separation under bounded measurement error +/- .001.
        target=max(pool,key=lambda x:profile((x-c)/w,5));random=pool[int(rng.integers(len(pool)))];err=F(1,1000)
        out.append(dict(id=i,visible=len(visible),hidden=len(hidden),peak=float(a),active_unique=a*profile((target-c)/w,5)>2*err,random_unique=a*profile((random-c)/w,5)>2*err))
    return out

def rays(seed):
    rng=np.random.default_rng(seed);out=[]
    for i in range(4):
        terms=[(F(1),F(1,4),F(1,9)),(-F(int(rng.integers(3,7)),10),F(int(rng.integers(45,56)),100),F(1,7)),(F(4,5),F(3,4),F(1,10))]
        out.append(dict(id=i,terms=[[str(x) for x in t] for t in terms],**isolate(terms,-F(1,5))))
    return out
