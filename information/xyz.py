"""Independently observed polynomial XYZ patches; exact encoded-source stencil intervals."""
from fractions import Fraction as F
import numpy as np
from discovery.fit import grid
from freeform.oracle import weights
from discovery.visual import compare,visual_pass


def design(u,v):return np.column_stack([u**i*v**j for i in range(4) for j in range(3)])
def joint(u,v):
    A=design(u,v);return np.column_stack([A[:,:9],A[:,9:]*(u[:,None]<0),A[:,9:]*(u[:,None]>=0)])

def mesh(fn):
    u,v=grid(65,17);p=fn(2*u-1,v);f=[[i*17+j,(i+1)*17+j,(i+1)*17+j+1,i*17+j+1] for i in range(64) for j in range(16)];return dict(vertices=p.tolist(),faces=f)

def source(seed):
    rng=np.random.default_rng(seed);rows=[];meshes={}
    for i in range(3):
        c=rng.uniform(-.025,.025,(15,3));c[0]=[0,-.6,.65];c[1]=[0,1.2,0];c[2]=0;c[3]=[0,0,.36];c[6]=[.45,0,0]
        ref=lambda u,v:joint(u,v)@c
        # Each patch has its own observations; no identical seam observations.
        u,v=grid(11,9,True);ul=u-1;ur=u;left=ref(ul,v)+rng.normal(0,1e-6,(len(u),3));right=ref(ur,v)+rng.normal(0,1e-6,(len(u),3))
        l=np.linalg.lstsq(design(ul,v),left,rcond=None)[0];r=np.linalg.lstsq(design(ur,v),right,rcond=None)[0]
        uncon=lambda u,v:np.where(u[:,None]<0,design(u,v)@l,design(u,v)@r)
        d=np.linalg.lstsq(joint(np.r_[ul,ur],np.r_[v,v]),np.vstack([left,right]),rcond=None)[0];adapt=lambda u,v:joint(u,v)@d
        bad=lambda u,v:adapt(u,v)+np.column_stack([.02*np.maximum(u,0)**2,np.zeros_like(u),np.zeros_like(u)])
        a,b=grid(121,65);a=2*a-1;key=f'xyz-{i}';row=dict(id=key,coeff=d.tolist(),reference_coeff=c.tolist(),independent_left=l.tolist(),independent_right=r.tolist(),readings=198)
        for name,fn in [('reference',ref),('independent',uncon),('adaptive',adapt),('negative',bad)]:
            meshes[key+'-'+name]=mesh(fn);x,y=grid(41,25,True);x=2*x-1;h=1e-5;du=(fn(x+h,y)-fn(x-h,y))/(2*h);dv=(fn(x,y+h)-fn(x,y-h))/(2*h);row[name]=dict(dense=float(np.max(np.linalg.norm(fn(a,b)-ref(a,b),axis=1))),min_jacobian=float(np.min(np.linalg.norm(np.cross(du,dv),axis=1))))
        row['independent']['seam_jump']=float(np.max(np.linalg.norm(2*design(np.zeros(65),np.linspace(0,1,65))[:,:3]@(l[6:9]-r[6:9]),axis=1)))
        rows.append(row)
    return rows,meshes


def rounding_cell(x):
    f=np.float32(x);assert float(f)==x
    a=F(float(np.nextafter(f,np.float32(-np.inf))));b=F(float(np.nextafter(f,np.float32(np.inf))));c=F(x)
    return (a+c)/2,(b+c)/2


def exact_value(c,u,v):
    # exact represented binary64 polynomial coefficients, rational parameter grid.
    a=[u**i*v**j for i in range(4) for j in range(3)];a=a[:9]+(a[9:]+[F(0)]*3 if u<0 else [F(0)]*3+a[9:]);return [sum(w*F(float(row[k])) for w,row in zip(a,c)) for k in range(3)]


def interval_audit(vertices,c,stride=1,negative=False):
    p=np.asarray(vertices).reshape(65,17,3);w=weights(list(map(F,range(1,5))),2);h=F(stride,32);mx=0.;low=0.;contained=True;maxraw=0.
    for j in range(17):
        for k in range(3):
            lo=hi=raw=F(0)
            for sign in (-1,1):
                for i,a in enumerate(w,1):
                    x=float(p[32+sign*i*stride,j,k]);l,r=rounding_cell(x);u=sign*i*h;exact=exact_value(c,u,F(j,16))[k]
                    if negative and k==0 and u>0:exact+=F(.02)*u*u
                    contained &= l<=exact<=r;g=a*sign/h**2;lo+=min(g*l,g*r);hi+=max(g*l,g*r);raw+=g*F(x)
            mx=max(mx,float(max(abs(lo),abs(hi))));low=max(low,float(max(lo,-hi,0)));maxraw=max(maxraw,float(abs(raw)))
    # Componentwise bound converted to conservative Euclidean bound; no claim of PL C2.
    return dict(contained=bool(contained),upper_vector=float(np.sqrt(3)*mx),lower_component=low,raw_component=maxraw,pass_bound=bool(contained and np.sqrt(3)*mx<=.003),detected_jump=bool(contained and low>.003))


def evaluate(root,rows,native):
    out=[]
    for r in rows:
        key=r['id'];ref=key+'-reference';row=dict(id=key)
        for name in ('independent','adaptive','negative'):
            k=key+'-'+name;v={x:compare(root,k,ref,native[k],native[ref],x) for x in ('side','front','oblique')};err=float(np.max(np.linalg.norm(np.asarray(native[k]['vertices'])-native[ref]['vertices'],axis=1)));row[name]=dict(views=v,native_error=err,scoped_pass=bool(err<=1e-4 and r[name]['dense']<=1e-4 and r[name]['min_jacobian']>.1 and visual_pass(v)))
            if name!='independent':row[name]['intervals']=[interval_audit(native[k]['vertices'],r['coeff'],s,name=='negative') for s in (1,4)]
        out.append(row)
    return out
