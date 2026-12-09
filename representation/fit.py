"""Equal-information model selection, localized THB and positive rational bases."""
import numpy as np
from scipy.optimize import least_squares
from math import comb
from discovery.fit import grid
from certified.thb import hierarchy
from robust.thb import tensor
from information.fit import choose_sites,ridge
from robust.model import multistart
from freeform.learn import radial


def rational(u,v,kind):
    def bern(x):return np.column_stack([comb(3,i)*x**i*(1-x)**(3-i) for i in range(4)])
    b=np.einsum('ij,ik->ijk',bern(u),bern(v)).reshape(len(u),16)
    i,j=np.mgrid[:4,:4];w=[np.ones((4,4)),1+.8*i*j/9,1+2*((i>0)&(i<3)&(j>0)&(j<3))][kind].ravel()
    b=b*w;return b/b.sum(1)[:,None]


def spline(box=None):
    b,C,_=hierarchy() if box is None else hierarchy((box,tuple(x+d for x,d in zip(box,(.125,-.125,.125,-.125)))))
    return lambda u,v:tensor(b,u,v)@C


def gaussian(u,v,q):
    x,y,s,t=q;return np.exp(-((u-x)/s)**2-((v-y)/t)**2)


def candidates(obs,val):
    u,v,z=obs;x,y,w=val;rows=[]
    def add(name,fn):rows.append((name,fn,float(max(abs(fn(x,y)-w)))))
    def linear(name,D):
        A=D(u,v);c=ridge(A,z,0.);f=lambda u,v:D(u,v)@c;add(name,f);return f
    f=linear('thb',spline());i=int(np.argmax(abs(f(x,y)-w)));a,b=[float(np.clip(np.floor((t-.375)*8)/8,0,.25)) for t in (x[i],y[i])]
    linear('thb-local',spline((a,a+.75,b,b+.75)))
    p,_=multistart(obs,val);add('rbf',lambda u,v:radial(p,u,v))
    for k in range(3):
        D=lambda u,v,k=k:rational(u,v,k);linear('nurbs-'+str(k),D)
    # Fit rational backbone plus one local radial function; variable projection.
    k=int(min((r for r in rows if r[0].startswith('nurbs')),key=lambda r:r[2])[0][-1]);A=rational(u,v,k);r=z-A@np.linalg.lstsq(A,z,rcond=None)[0];i=int(np.argmax(abs(r)))
    def fit(q):
        M=np.column_stack([A,gaussian(u,v,q)]);c=np.linalg.lstsq(M,z,rcond=1e-11)[0];return M@c-z,c
    for s in (.06,.16,.3):
        opt=least_squares(lambda q:fit(q)[0],[u[i],v[i],s,s],bounds=([0,0,.025,.025],[1,1,.8,.8]),max_nfev=100,ftol=1e-10,gtol=1e-10,xtol=1e-10);q=opt.x;c=fit(q)[1];add('hybrid-'+str(k)+'-'+str(s),lambda u,v,c=c,q=q,k=k:rational(u,v,k)@c[:16]+c[16]*gaussian(u,v,q))
    return rows


def fixtures(seed):
    rng=np.random.default_rng(seed);D=spline();out=[]
    for family,n in [('thb',2),('gaussian',2),('rational',2),('hybrid',2),('wave-ood',2)]:
        for i in range(n):
            c=.7+rng.uniform(-.12,.12,82 if family=='thb' else 16);q=[*rng.uniform(.28,.72,2),*rng.uniform(.10,.19,2)];amp=float(rng.uniform(.13,.24));k=i+1
            if family=='thb':f=lambda u,v,c=c:D(u,v)@c
            elif family=='gaussian':f=lambda u,v,q=q,a=amp:.7+.05*u-.03*v+a*gaussian(u,v,q)
            elif family in ('rational','hybrid'):
                # Scalar independent cubic Bernstein expansion for truth.
                def f(u,v,c=c,k=k,q=q,a=amp if family=='hybrid' else 0.):
                    num=np.zeros_like(u);den=np.zeros_like(u)
                    for m in range(4):
                        for n in range(4):
                            w=1+.8*m*n/9 if k==1 else 1+2*(0<m<3 and 0<n<3)
                            b=comb(3,m)*comb(3,n)*u**m*(1-u)**(3-m)*v**n*(1-v)**(3-n)*w;num+=b*c[4*m+n];den+=b
                    return num/den+a*gaussian(u,v,q)
            else:f=lambda u,v,a=amp:.7+a*.3*np.sin(14*np.pi*u)*np.cos(10*np.pi*v)
            out.append((family+'-'+str(i),family,f))
    return out


def study(seed):
    a=grid(13,9);v=grid(12,8,True);p=grid(24,16,True);d=grid(121,65);D=spline();A=D(*a);V=D(*v);P=D(*p);ids=choose_sites(A,P,V,np.zeros(len(v[0])),33,'leverage');xy=tuple(np.r_[x,y[ids]] for x,y in zip(a,p));rows=[];models={}
    for key,family,f in fixtures(seed):
        obs=(*xy,f(*xy));val=(*v,f(*v));opts=candidates(obs,val);name,fn,e=min(opts,key=lambda r:r[2]);dense=f(*d);row=dict(id=key,family=family,readings=246,selected=name,validation=e,abstain=e>5e-5,options=[dict(name=n,validation=s,dense=float(max(abs(g(*d)-dense)))) for n,g,s in opts]);row['dense']=float(max(abs(fn(*d)-dense)));rows.append(row);models[key]=(f,opts[0][1],fn);print(key,name,e,row['dense'],flush=True)
    return rows,models


def noise(seed):
    from certified.selection import design
    rng=np.random.default_rng(seed);u,v=grid(24,16,True);a,b=grid(121,65);M=design(u,v);Q=design(a,b);rows=[]
    for mode in ('reversible','nonreversing'):
        for i in range(12):
            c=np.r_[.7,rng.uniform(-.1,.1,5),rng.uniform(.1,.2),rng.uniform(-.2,-.1)];z=M@c;field=.001+.001*np.sin(2*np.pi*u)+.0015*M[:,6];e=rng.normal(0,.001,(2,len(u)));plus=z+field+e[0];same=z+field+e[1];opposite=z+(-field if mode=='reversible' else field)+e[1]
            def fit(y):return float(max(abs(Q@np.linalg.lstsq(M,y,rcond=None)[0]-Q@c)))
            rows.append(dict(mode=mode,readings=768,same=fit((plus+same)/2),paired=fit((plus+opposite)/2)))
    # Exact ambiguity: geometry+field and geometry+delta, field-delta give same readings.
    return dict(rows=rows,ambiguity_delta=.0015,gate=.0001)
