"""Frozen equal-budget feature experiments. Truth only in simulator and final QA."""
import numpy as np
from scipy.optimize import least_squares
from scipy.linalg import lstsq
from scipy.spatial import cKDTree
from discovery.fit import grid
from representation.fit import spline
from information.fit import choose_sites
from freeform.learn import poly
from certified.selection import design
from adaptive.coverage import study as prior_coverage
from freeform.oracle import sampled_jumps
from freeform.legacy_check import original_estimate

def radial(u,v,q):
    x,y,s,t=q
    return np.exp(-((u-x)/s)**2-((v-y)/t)**2)

def fit_models(obs,val):
    u,v,z=obs;x,y,w=val;D=spline();rows=[]
    def add(name,f,rank,success,complexity):
        e=float(max(abs(f(x,y)-w)))
        rows.append((name,f,e,rank,success,complexity))
    for label,B in [('poly',poly),('thb',D)]:
        A=B(u,v);c,_,r,_=lstsq(A,z,cond=1e-11,lapack_driver='gelsy')
        add(label,lambda u,v,c=c,B=B:B(u,v)@c,int(r),r==A.shape[1],A.shape[1])
        res=z-A@c;ids=[]
        for i in np.argsort(-abs(res)):
            if all(np.hypot(u[i]-u[j],v[i]-v[j])>.09 for j in ids):ids.append(i)
            if len(ids)==3:break
        def solve(q):
            M=np.column_stack([A,radial(u,v,q)]);c,_,rank,_=lstsq(M,z,cond=1e-11,lapack_driver='gelsy')
            return M@c-z,c,rank
        for i in ids:
            for s in (.05,.14):
                opt=least_squares(lambda q:solve(q)[0],[u[i],v[i],s,s],bounds=([0,0,.025,.025],[1,1,.6,.6]),max_nfev=100,ftol=1e-10,gtol=1e-10,xtol=1e-10)
                q=opt.x;c=solve(q)[1];rank=solve(q)[2]
                add(label+'-rbf',lambda u,v,c=c,q=q,B=B:B(u,v)@c[:-1]+c[-1]*radial(u,v,q),int(rank),bool(opt.success and rank==A.shape[1]+1),A.shape[1]+5)
    eligible=[r for r in rows if r[4]];best=min(r[2] for r in eligible);selected=min((r for r in eligible if r[2]<=best+1e-10),key=lambda r:(r[5],r[2]))
    return selected,rows

def hybrid(seed):
    rng=np.random.default_rng(seed);D=spline();a=grid(13,9);v=grid(12,8,True);p=grid(24,16,True);d=grid(121,65)
    # 48 probes become fit points; 48 remain held validation.
    idx=rng.permutation(96);fit,check=idx[:48],idx[48:]
    base=tuple(np.r_[x,y[fit]] for x,y in zip(a,v));val=tuple(y[check] for y in v)
    M=D(*base);P=D(*p);V=D(*val);ids=choose_sites(M,P,V,np.zeros(len(check)),33,'leverage');xy=tuple(np.r_[x,y[ids]] for x,y in zip(base,p))
    tasks=[]
    # Exact previous out-of-basis Gaussian generators from adaptive.study.region.
    old=np.random.default_rng(2916860838);boxes=[(x,x+.75,y,y+.75) for x in (0,.125,.25) for y in (0,.125,.25)]
    widths=[spline(b)(*a).shape[1] for b in boxes]
    for i in range(10):
        j=int(old.integers(9));old.uniform(-.1,.1,widths[j])
        if i>=8:
            u0,v0=old.uniform(.2,.8,2);s,t=old.uniform(.08,.18,2);q=(u0,v0,s,t)
            tasks.append(('reg-'+str(i),'gaussian',lambda u,v,q=q:.7+.13*radial(u,v,q)))
    for i in range(4):
        c=.7+rng.uniform(-.015,.015,M.shape[1]);q=(*rng.uniform(.2,.8,2),*rng.uniform(.065,.16,2));amp=float(rng.uniform(.06,.16))*(-1 if i%2 else 1)
        tasks.append(('fresh-'+str(i),'hybrid',lambda u,v,c=c,q=q,amp=amp:D(u,v)@c+amp*radial(u,v,q)))
    q=(*rng.uniform(.3,.7,2),.045,.045)
    tasks.append(('compact-ood','compact',lambda u,v:.7+.025*np.maximum(1-((u-q[0])/q[2])**2-((v-q[1])/q[3])**2,0)**3))
    rows=[];models={}
    for key,family,f in tasks:
        selected,opts=fit_models((*xy,f(*xy)),(*val,f(*val)));name,g,e,rank,success,n=selected
        dense=f(*d);err=float(max(abs(g(*d)-dense)));basefn=next(r[1] for r in opts if r[0]=='thb');seams=sorted(set([1/3,2/3]+[i/16 for i in range(1,16)]))
        c2=max(sampled_jumps(g,seams,h=.001)+sampled_jumps(g,seams,h=.0005)+original_estimate(g,seams))
        rows.append(dict(id=key,family=family,readings=246,selected=name,rank=rank,optimizer_success=success,validation=e,dense=err,baseline=float(max(abs(basefn(*d)-dense))),c2=c2,passed=bool(e<=5e-5 and err<=1e-4 and c2<=.003),options=[dict(name=n,validation=s,rank=r,success=t,dense=float(max(abs(h(*d)-dense)))) for n,h,s,r,t,_ in opts]));models[key]=(f,basefn,g)
    return rows,models

def hidden(seed):
    # Same three-scale prior as PR58; compare fixed policy with adaptive follow-up.
    rng=np.random.default_rng(seed);sites=np.array(prior_coverage(17)['sites']);obs=np.vstack([np.column_stack(grid(13,9)),np.column_stack(grid(12,8,True))]);tree=cKDTree(obs)
    rows=[]
    for radius in (.015,.025,.035):
        centers=rng.uniform(radius,1-radius,(3000,2));centers=centers[tree.query(centers)[0]>=radius][:100]
        for c in centers:
            f=lambda p:.002*np.maximum(1-np.sum((np.asarray(p)-c)**2,axis=-1)/radius**2,0)**3
            values=[];visited=[];found=False
            for i in range(33):
                if found and i>=24:
                    j=int(np.argmax(values));center=visited[j];k=i-24;h=.012 if k<4 else .006;ang=k*np.pi/2
                    p=np.clip(center+h*np.array([np.cos(ang),np.sin(ang)]),0,1)
                else:p=sites[i]
                visited.append(p);values.append(float(f(p)));found=found or values[-1]>=1e-4
            fixed=f(sites);rows.append(dict(radius=radius,readings=246,fixed_peak=float(max(fixed)),adaptive_peak=max(values),fixed_detect=bool(max(fixed)>=1e-4),adaptive_detect=bool(max(values)>=1e-4)))
    return rows

def bias(seed):
    rng=np.random.default_rng(seed);P=design(*grid(24,16,True));Q=design(*grid(121,65));G=np.eye(8)*1e-8;ids=[]
    for _ in range(256):
        k=int(np.argmax(np.einsum('ij,jk,ik->i',P,np.linalg.inv(G),P)));ids.append(k);G+=np.outer(P[k],P[k])
    M=P[ids];rows=[]
    for mismatch in (False,True):
        for i in range(12):
            c=np.r_[.7,rng.uniform(-.1,.1,5),.17,-.14];b=rng.uniform(-.003,.003,8);g=rng.uniform(-.0004,.0004,8);delta=rng.uniform(-.0005,.0005,8) if mismatch else np.zeros(8)
            noise=rng.normal(0,.001,(3,256));noise+=rng.choice([-1,1],noise.shape)*.02*(rng.random(noise.shape)<.01)
            Y=[M@(c+b+g)+noise[0],M@(c-b+g)+noise[1],M@(g+delta)+noise[2]]
            estimates=[]
            for robust in (False,True):
                C=[]
                for y in Y:
                    p=np.linalg.lstsq(M,y,rcond=None)[0]
                    if robust:
                        opt=least_squares(lambda x:M@x-y,p,loss='soft_l1',f_scale=.001,max_nfev=100)
                        p=opt.x
                    C.append(p)
                estimates.append(float(max(abs(Q@((C[0]+C[1])/2-C[2]-c)))))
            rows.append(dict(mismatch=mismatch,id=i,readings=768,linear=estimates[0],robust=estimates[1]))
    return rows
