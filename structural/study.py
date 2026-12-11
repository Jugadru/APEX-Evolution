"""Competing feature hypotheses at equal scalar budget; no oracle parameters in fitting."""
import numpy as np
from scipy.optimize import least_squares
from scipy.linalg import lstsq
from discovery.fit import grid
from freeform.learn import poly
from freeform.oracle import sampled_jumps
from freeform.legacy_check import original_estimate
from freeform.bench import shape
from itertools import permutations
from fractions import Fraction as F

KINDS=(3,5,7,9,0)
def phi(u,v,q,k):
    x,y,s,t=q;z=((u-x)/s)**2+((v-y)/t)**2
    return np.exp(-z) if k==0 else np.maximum(1-z,0)**k

def predict(r,u,v):
    return np.column_stack([poly(u,v)]+[phi(u,v,q,k) for k,q in zip(r['kinds'],r['params'])])@np.array(r['coeff'])

def beam(u,v,z):
    A=poly(u,v);Q=np.linalg.qr(A,mode='reduced')[0];x,y=grid(17,17);bank={}
    for k in KINDS:
        pp=[];mm=[]
        for s in (.06,.12,.22,.32):
            d=((u[:,None]-x)/s)**2+((v[:,None]-y)/s)**2;B=np.exp(-d) if k==0 else np.maximum(1-d,0)**k;B-=Q@(Q.T@B);B/=np.maximum(np.linalg.norm(B,axis=0),1e-12);mm.append(B);pp.extend([[a,b,s,s] for a,b in zip(x,y)])
        bank[k]=(np.column_stack(mm),pp)
    def solve(ks,p):
        M=np.column_stack([A]+[phi(u,v,q,k) for q,k in zip(np.reshape(p,(-1,4)),ks)]);c,_,rank,_=lstsq(M,z,cond=1e-11,lapack_driver='gelsy');return M@c-z,c,rank
    def model(ks,p,ok):
        r,c,rank=solve(ks,p);return dict(kinds=list(ks),params=np.reshape(p,(-1,4)).tolist(),coeff=c.tolist(),rank=int(rank),success=bool(ok and rank==len(c)),rss=float(np.linalg.norm(r)))
    base=model([],[],True);allrows=[base];parents=[base]
    for depth in range(1,4):
        children=[]
        for par in parents:
            residual=z-predict(par,u,v)
            for k,(B,pp) in bank.items():
                j=int(np.argmax(abs(B.T@residual)));ks=par['kinds']+[k];p=par['params']+[pp[j]]
                opt=least_squares(lambda p:solve(ks,p)[0],np.ravel(p),bounds=([0,0,.025,.025]*depth,[1,1,.65,.65]*depth),max_nfev=110,ftol=1e-10,gtol=1e-10,xtol=1e-10)
                children.append(model(ks,opt.x,opt.success))
        allrows.extend(children);parents=sorted([r for r in children if r['success']],key=lambda r:r['rss'])[:2]
        if not parents:break
    return allrows

def acquire(f,seed,active):
    rng=np.random.default_rng(seed);a=grid(13,9);v=grid(12,8,True);ids=rng.permutation(96);u,w=[np.r_[p,q[ids[:48]]] for p,q in zip(a,v)];x,y=[q[ids[48:]] for q in v];z=f(u,w);pool=rng.uniform(0,1,(512,2));pilot=beam(u,w,z) if active else []
    if active:
        eligible=sorted([r for r in pilot if r['success']],key=lambda r:r['rss'])[:8];pred=np.array([predict(r,*pool.T) for r in eligible]);spread=np.ptp(pred,axis=0);dist=np.min(np.sum((pool[:,None]-np.column_stack([u,w])[None,:])**2,axis=2),axis=1);chosen=[]
        for _ in range(33):
            score=(spread/max(spread.max(),1e-15)+.1)*np.sqrt(dist);j=int(np.argmax(score));chosen.append(j);dist=np.minimum(dist,np.sum((pool-pool[j])**2,axis=1));dist[chosen]=0
        extra=pool[chosen]
    else:extra=pool[:33]
    u,w=np.r_[u,extra[:,0]],np.r_[w,extra[:,1]];z=np.r_[z,f(*extra.T)];rows=beam(u,w,z);eligible=[r for r in rows if r['success']]
    for r in eligible:r['validation']=float(max(abs(predict(r,x,y)-f(x,y))))
    best=min(r['validation'] for r in eligible);r=min((r for r in eligible if r['validation']<=best+1e-9),key=lambda r:(len(r['kinds']),r['validation']));return r,rows,extra.tolist()

def param_bound(r,terms):
    # Conditional global reference-vs-fit bound, not a certificate from observations alone.
    if len(r['kinds'])!=len(terms):return None
    c=list(map(F,r['coeff']));base=abs(c[0]-F(.7))+sum(abs(t) for t in c[1:6]);bounds=[]
    for order in permutations(terms):
        if any(k!=t[0] for k,t in zip(r['kinds'],order)):continue
        b=base
        for k,q,a,(kk,t,amp) in zip(r['kinds'],r['params'],c[6:],order):
            q,t=list(map(F,q)),list(map(F,t));amp=F(amp);m=min(q[2:]+t[2:]);L=2*max(k,1)/m;b+=abs(a-amp)+abs(amp)*L*sum(abs(x-y) for x,y in zip(q,t))
        bounds.append(b)
    return float(min(bounds)) if bounds else None

def study(seed,regression):
    rng=np.random.default_rng(seed);tasks=[('reg-'+r['id'],[(3 if k=='compact' else 0,q,a) for k,q,a in r['truth']]) for r in regression if r['id'] in ('fresh-4','fresh-5','triple-ood')]
    for i,ks in enumerate([(3,5),(5,7),(0,9,3),(7,5,0)]):
        terms=[]
        for j,k in enumerate(ks):
            q=[float(rng.uniform(.32,.48)+.13*j),float(rng.uniform(.37,.62)),float(rng.uniform(.16,.25)),float(rng.uniform(.16,.25))];terms.append((k,q,float(rng.uniform(.025,.065))*(-1 if j==1 else 1)))
        tasks.append(('fresh-'+str(i),terms))
    d=grid(121,65);seams=sorted(set([1/3,2/3]+[j/16 for j in range(1,16)]));dummy=dict(family='gaussian',params=[1]*5);rows=[];meshes={}
    for i,(key,terms) in enumerate(tasks):
        def f(u,v):return .7+sum(a*phi(u,v,q,k) for k,q,a in terms)
        row=dict(id=key,terms=terms,readings=246,reference_c2=max(sampled_jumps(f,seams,h=.001)+sampled_jumps(f,seams,h=.0005)+original_estimate(f,seams)));meshes[key+'-reference']=shape(dummy,f)
        for mode in ('random','active'):
            r,opts,sites=acquire(f,seed+i,mode=='active');g=lambda u,v:predict(r,u,v);err=float(max(abs(g(*d)-f(*d))));c2=max(sampled_jumps(g,seams,h=.001)+sampled_jumps(g,seams,h=.0005)+original_estimate(g,seams));row[mode]=dict(**r,error=err,c2=c2,passed=bool(err<=1e-4 and r['validation']<=5e-5 and c2<=.003),conditional_global_bound=param_bound(r,terms),sites=sites,options=opts);meshes[key+'-'+mode]=shape(dummy,g)
        rows.append(row);print(key,[(m,row[m]['error'],row[m]['c2'],row[m]['kinds']) for m in ('random','active')],flush=True)
    return rows,meshes
