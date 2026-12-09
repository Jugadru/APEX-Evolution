"""Physical tensor under different regular charts and rational Gaussian derivative enclosure."""
from fractions import Fraction as F
import numpy as np
from certified.oracle import expneg
from discovery.fit import grid


def graph(x,y,a,negative=0):
    g=a*np.exp(-((x-.15)/.35)**2-((y-.1)/.4)**2);return .7+.07*x+.05*y+g+.03*np.maximum(x,0)**3+negative*np.maximum(x,0)**2


def jets(x,y,a,negative=0,right=False):
    g=a*np.exp(-((x-.15)/.35)**2-((y-.1)/.4)**2);dx=x-.15;dy=y-.1
    gx=.07-2*g*dx/.35**2;gy=.05-2*g*dy/.4**2
    H=np.array([[g*(4*dx*dx/.35**4-2/.35**2)+(2*negative if right else 0),4*g*dx*dy/(.35*.4)**2],[4*g*dx*dy/(.35*.4)**2,g*(4*dy*dy/.4**4-2/.4**2)]])
    return np.array([gx,gy]),H


def tensor(g,H,T,K):
    J0=np.vstack([np.eye(2),g]);J=J0@T;n=np.cross(J[:,0],J[:,1]);n/=np.linalg.norm(n);G=J.T@J;B=n[2]*(T.T@H@T+np.einsum('i,ijk->jk',g,K));B+=np.einsum('i,ijk->jk',n[:2],K);D=J@np.linalg.inv(G);return D@B@D.T,n


def enclosure(a,y):
    # rational parameters and exact rational y; exponential bounded by certified expneg.
    a=F(float(a));x=F(-3,20);y=F(y)-F(1,10);s=F(7,20);t=F(2,5);l,r=expneg((x/s)**2+(y/t)**2);g=(a*l,a*r)
    def scale(k,base=F(0)):return (base+min(k*g[0],k*g[1]),base+max(k*g[0],k*g[1]))
    return [scale(-2*x/s**2,F(7,100)),scale(-2*y/t**2,F(1,20)),scale(4*x*x/s**4-2/s**2),scale(4*x*y/(s*t)**2),scale(4*y*y/t**4-2/t**2)]


def study(seed):
    rng=np.random.default_rng(seed);rows=[];meshes={}
    for i in range(3):
        a=float(rng.uniform(.08,.18));k=float(rng.uniform(.15,.45));shear=float(rng.uniform(.08,.18));key='seam-'+str(i);row=dict(id=key,amplitude=a,warp=k,shear=shear,metrics={})
        for label,neg in [('reference',0.),('adaptive',0.),('negative',.02)]:
            # Left and right charts share physical seam, right uses nonlinear x and shear in y.
            u,v=grid(65,17);u=2*u-1;x=.8*u;y=1.2*v-.6;m=u>0
            if label!='reference':x[m]=.8*(u[m]+k*u[m]*(1-u[m]));y[m]+=shear*u[m]*v[m]*(1-v[m])
            z=graph(x,y,a,neg);f=[[j*17+l,(j+1)*17+l,(j+1)*17+l+1,j*17+l+1] for j in range(64) for l in range(16)];meshes[key+'-'+label]=dict(vertices=np.column_stack([x,y,z]).tolist(),faces=f)
            dif=[];raw=[];normal=[];width=[];inside=True;lower=[]
            for j in range(17):
                v=j/16;y=1.2*v-.6;g,H=jets(0,y,a);gr,Hr=jets(0,y,a,neg,True);L=np.diag([.8,1.2]);R=np.array([[.8*(1+k),0],[shear*v*(1-v),1.2]]) if label!='reference' else L;K=np.zeros((2,2,2));K[0,0,0]=-.8*2*k if label!='reference' else 0;K[1,0,1]=K[1,1,0]=shear*(1-2*v) if label!='reference' else 0
                b,n=tensor(g,H,L,np.zeros_like(K));c,nr=tensor(gr,Hr,R,K);dif.append(float(np.linalg.norm(b-c)));normal.append(float(np.linalg.norm(n-nr)));raw.append(float(np.linalg.norm(L.T@H@L-R.T@Hr@R)))
                I=enclosure(a,F(6,5)*F(j,16)-F(3,5));actual=[*g,H[0,0],H[0,1],H[1,1]];width.extend(float(h-l) for l,h in I)
                # Exact decimal recipe vs binary64 independent numerical evaluation: compare with diagnostic 1e-12 allowance only.
                inside &= all(float(l)-1e-12<=w<=float(h)+1e-12 for (l,h),w in zip(I,actual));gx,gy=[max(abs(l),abs(h)) for l,h in I[:2]];s=1+gx*gx+gy*gy
                # Directional normal curvature difference along physical x: 2*neg / (sqrt(s)*(1+gx²)); use sqrt(s)<=s.
                lower.append(float(F(str(2*neg))/(s*(1+gx*gx))))
            row['metrics'][label]=dict(tensor_jump=max(dif),raw_hessian_jump=max(raw),normal_jump=max(normal),interval_width=max(width),numeric_consistent=bool(inside),negative_direction_lower=min(lower))
        rows.append(row)
    return rows,meshes
