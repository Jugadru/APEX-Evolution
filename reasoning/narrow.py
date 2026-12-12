"""Narrow single-feature survey and local probing, same scalar cost, no oracle sites."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from scipy.linalg import lstsq
from guided.study import basis,atom,truth,predict
from discovery.fit import grid
from freeform.bench import shape
from freeform.oracle import sampled_jumps
from freeform.legacy_check import original_estimate
from fractions import Fraction as F


def acquire(f,seed,mode):
    rng=np.random.default_rng(seed);sites=rng.uniform(0,1,(90,2));pool=np.array(grid(81,81)).T;validation=np.array(grid(8,6,True)).T
    def measure(p):return f(*p.T,np.zeros(len(p),int))
    def far(p,n):
        d=np.min(np.sum((pool[:,None]-p[None,:])**2,axis=2),axis=1);ids=[]
        for _ in range(n):
            j=int(np.argmax(d));ids.append(j);d=np.minimum(d,np.sum((pool-pool[j])**2,axis=1))
        return pool[ids]
    if mode=='random':sites=np.vstack([sites,rng.uniform(0,1,(108,2))])
    elif mode=='cover':sites=np.vstack([sites,far(sites,108)])
    else:
        sites=np.vstack([sites,far(sites,60)]);z=measure(sites);A=basis(*sites.T,np.zeros(len(sites),int));res=z-A@np.linalg.lstsq(A,z,rcond=None)[0];j=int(np.argmax(abs(res)))
        if abs(res[j])>1e-4:
            c=sites[j];q=np.array([np.clip(c+h*np.array([np.cos(k*np.pi/4),np.sin(k*np.pi/4)]),0,1) for h in (.008,.016,.032,.064) for k in range(8)]);sites=np.vstack([sites,q]);z=measure(sites);A=basis(*sites.T,np.zeros(len(sites),int));res=z-A@np.linalg.lstsq(A,z,rcond=None)[0];c=sites[int(np.argmax(abs(res)))];sites=np.vstack([sites,np.array([np.clip(c+h*np.array([np.cos(k*np.pi/4),np.sin(k*np.pi/4)]),0,1) for h in (.004,.012) for k in range(8)])])
        else:sites=np.vstack([sites,far(sites,48)])
    assert len(sites)==198
    return sites,measure(sites),validation,measure(validation)


def fit(sites,z,v,w):
    u,y=sites.T;ch=np.zeros(len(sites),int);A=basis(u,y,ch);coef=np.linalg.lstsq(A,z,rcond=None)[0];res=z-A@coef;rows=[dict(kinds=[],params=[],coeff=coef.tolist(),success=True,rank=6)];ids=[]
    for j in np.argsort(-abs(res)):
        if all(np.linalg.norm(sites[j]-sites[i])>.03 for i in ids):ids.append(j)
        if len(ids)==3:break
    for k in (0,3,5,7,9):
        for j in ids:
            for s in (.03,.06):
                def solve(q):
                    M=np.column_stack([A,atom(u,y,ch,q,k)]);c,_,rank,_=lstsq(M,z,cond=1e-11,lapack_driver='gelsy');return M@c-z,c,rank
                opt=least_squares(lambda q:solve(q)[0],np.r_[sites[j],s,s],bounds=([0,0,.025,.025],[1,1,.3,.3]),max_nfev=120,ftol=1e-11,gtol=1e-11,xtol=1e-11);r,c,rank=solve(opt.x);rows.append(dict(kinds=[k],params=[opt.x.tolist()],coeff=c.tolist(),success=bool(opt.success and rank==7),rank=int(rank)))
    eligible=[r for r in rows if r['success']];ch=np.zeros(len(v),int)
    for r in eligible:r['validation']=float(max(abs(predict(r,*v.T,ch)-w)))
    best=min(r['validation'] for r in eligible);return min((r for r in eligible if r['validation']<=best+1e-9),key=lambda r:(len(r['kinds']),r['validation'])),rows


def study(seed,old):
    rng=np.random.default_rng(seed);tasks=[('reg-narrow',r['terms']) for r in old if r['id']=='fresh-3']
    for i in range(3):
        q=[*rng.uniform(.2,.8,2),*rng.uniform(.035,.055,2)];tasks.append(('reserve-'+str(i),[(3 if i<2 else 5,list(map(float,q)),float(rng.uniform(.035,.065))) ]))
    d=grid(121,65);s=sorted(set([1/3,2/3]+[j/16 for j in range(1,16)]));dummy=dict(family='gaussian',params=[1]*5);out=[];meshes={}
    for i,(key,terms) in enumerate(tasks):
        f=lambda u,v,ch:truth(terms,u,v,ch);ref=lambda u,v:f(u,v,np.zeros(len(u),int));row=dict(id=key,terms=terms,readings=246,reference_c2=max(sampled_jumps(ref,s,h=.001)+sampled_jumps(ref,s,h=.0005)+original_estimate(ref,s)));meshes[key+'-reference']=shape(dummy,ref);_,q,amp=terms[0];cx,cy,wx,wy=map(F,q)
        for mode in ('random','cover','probe'):
            sites,z,v,w=acquire(f,seed+i,mode);r,opts=fit(sites,z,v,w);g=lambda u,v:predict(r,u,v,np.zeros(len(u),int));err=float(max(abs(g(*d)-ref(*d))));c2=max(sampled_jumps(g,s,h=.001)+sampled_jumps(g,s,h=.0005)+original_estimate(g,s));inside=sum(((F(float(x))-cx)/wx)**2+((F(float(y))-cy)/wy)**2<1 for x,y in sites);row[mode]=dict(**r,error=err,c2=c2,passed=bool(err<=1e-4 and r['validation']<=5e-5 and c2<=.003),inside_support=inside,sites=sites.tolist(),values=z.tolist(),options=opts);meshes[key+'-'+mode]=shape(dummy,g)
        out.append(row);print(key,[(m,row[m]['error'],row[m]['c2'],row[m]['inside_support']) for m in ('random','cover','probe')],flush=True)
    return out,meshes

if __name__=='__main__':
    p=Path(sys.argv[1]);p.mkdir(exist_ok=False);r,m=study(int(sys.argv[2]),json.load(open(sys.argv[3])));(p/'math.json').write_text(json.dumps(r));(p/'input_meshes.json').write_text(json.dumps(m))
