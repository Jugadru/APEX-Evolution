"""Multistart radial fit; acquisition uses only observations, not dense QA."""
import numpy as np
from scipy.optimize import least_squares
from freeform.learn import poly, radial
from discovery.fit import grid

def jac(p,u,v):
    cols=[poly(u,v)]
    for a,x,y,s,t in np.reshape(p[6:],(-1,5)):
        dx=u-x;dy=v-y;e=np.exp(-(dx/s)**2-(dy/t)**2)
        cols.append(np.column_stack([e,2*a*e*dx/s**2,2*a*e*dy/t**2,2*a*e*dx**2/s**3,2*a*e*dy**2/t**3]))
    return np.column_stack(cols)

def derivatives(p,u,v):
    _,b,c,d,e,f=p[:6];du=b+d*v+2*e*u;dv=c+d*u+2*f*v
    duu=np.full_like(u,2*e);dvv=np.full_like(v,2*f);duv=np.full_like(u,d)
    for a,x,y,s,t in np.reshape(p[6:],(-1,5)):
        dx=u-x;dy=v-y;q=a*np.exp(-(dx/s)**2-(dy/t)**2)
        du-=2*q*dx/s**2;dv-=2*q*dy/t**2
        duu+=q*(4*dx**2/s**4-2/s**2);dvv+=q*(4*dy**2/t**4-2/t**2);duv+=4*q*dx*dy/(s*s*t*t)
    return np.column_stack([du,dv,duu,duv,dvv])

def multistart(obs,val,sigma=0.):
    u,v,z=obs;x,y,w=val;trend=np.linalg.lstsq(poly(u,v),z,rcond=None)[0];r=z-poly(u,v)@trend
    starts=[];ordered=np.argsort(-abs(r));ids=[]
    for i in ordered:
        if all(np.hypot(u[i]-u[j],v[i]-v[j])>.09 for j in ids):ids.append(i)
        if len(ids)==3:break
    rows=[]
    def solve(p):
        n=(len(p)-6)//5;lo=np.array([-4]*6+[-2,0,0,.02,.02]*n);hi=np.array([4]*6+[2,1,1,.8,.8]*n)
        q=least_squares(lambda p:radial(p,u,v)-z,np.clip(p,lo+1e-9,hi-1e-9),jac=lambda p:jac(p,u,v),bounds=(lo,hi),loss='soft_l1' if sigma else 'linear',f_scale=max(sigma,1e-8),x_scale='jac',max_nfev=120,ftol=1e-10,gtol=1e-10,xtol=1e-10)
        if not np.isfinite(q.x).all():return
        e=radial(q.x,x,y)-w;rmse=float(np.sqrt(np.mean(e*e)));score=rmse+sigma*.07*n
        rows.append((score,q.x,rmse,bool(q.success)))
    for i in ids:
        for s in (.04,.09,.18):solve(np.r_[trend,r[i],u[i],v[i],s,s])
    first=min(rows,key=lambda a:a[0])[1];rr=z-radial(first,u,v);order=np.argsort(-abs(rr))
    for i in order[:3]:
        for s in (.05,.16):solve(np.r_[first,rr[i],u[i],v[i],s,s])
    score,p,rmse,success=min(rows,key=lambda a:a[0]);J=jac(p,u,v);cov=np.linalg.pinv(J.T@J,rcond=1e-10)*sigma**2
    g,h=grid(31,25);D=jac(p,g,h);unc=float(np.max(np.sqrt(np.maximum(np.einsum('ij,jk,ik->i',D,cov,D),0))))
    return p,dict(attempts=len(rows),validation_rmse=rmse,rank=int(np.linalg.matrix_rank(J)),parameters=len(p),uncertainty_max_sigma=unc,optimizer_success=success)

def acquire(sample,obs,val,sigma=0.):
    # Add global staggered coverage (including low-residual regions), then local sites.
    u,v=grid(24,16,True);extra=sample(u,v);o=tuple(np.r_[a,b] for a,b in zip(obs,extra))
    p,info=multistart(o,val,sigma);r=o[2]-radial(p,*o[:2]);i=int(np.argmax(abs(r)));centers=[(o[0][i],o[1][i])]+[(x,y) for _,x,y,_,_ in np.reshape(p[6:],(-1,5))]
    sites=[]
    for x,y in centers:
        for dx in (-.035,-.0175,0,.0175,.035):
            for dy in (-.035,-.0175,0,.0175,.035):sites.append((np.clip(x+dx,0,1),np.clip(y+dy,0,1)))
    sites=np.unique(sites,axis=0);local=sample(*sites.T);o=tuple(np.r_[a,b] for a,b in zip(o,local));p,q=multistart(o,val,sigma);q['attempts']+=info['attempts'];q['fit_sites']=len(o[0]);return p,q
