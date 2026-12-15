"""Curved semantic feature discovery; acquisition and model selection use observations only."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.linalg import lstsq
from scipy.optimize import least_squares
from discovery.fit import grid
from guided.study import basis
from freeform.bench import shape
from freeform.oracle import sampled_jumps
from freeform.legacy_check import original_estimate

FAMILIES=('radial','ridge','compact')

def atom(u,v,p,k):
    a,b,c,d=p
    if k=='radial':q=((u-a)/c)**2+((v-b)/d)**2
    else:q=((v-a-b*(u-.5)-c*(u-.5)**2)/d)**2
    return np.maximum(1-q,0)**5 if k=='compact' else np.exp(-q)

def matrix(u,v,ks,qs):return np.column_stack([basis(u,v,np.zeros(len(u),int))]+[atom(u,v,p,k) for k,p in zip(ks,qs)])

def predict(r,u,v):return matrix(u,v,r['kinds'],r['params'])@r['coeff']

def fit(u,v,z,families):
    A=matrix(u,v,[],[]);Q=np.linalg.qr(A,mode='reduced')[0];bank={}
    for k in families:
        if k=='radial':P=[[x,y,s,s] for x in np.linspace(.1,.9,9) for y in np.linspace(.1,.9,9) for s in (.08,.16,.28)]
        else:P=[[y,b,c,w] for y in np.linspace(.12,.88,13) for b in (-.4,0,.4) for c in (-.3,0,.3) for w in (.06,.12,.22)]
        B=np.column_stack([atom(u,v,p,k) for p in P]);B-=Q@(Q.T@B);B/=np.maximum(np.linalg.norm(B,axis=0),1e-12);bank[k]=(B,P)
    def solve(ks,q):
        M=matrix(u,v,ks,np.reshape(q,(-1,4)));c,_,rank,_=lstsq(M,z,cond=1e-11,lapack_driver='gelsy');return M@c-z,c,rank
    def row(ks,q,ok):
        e,c,rank=solve(ks,q);return dict(kinds=list(ks),params=np.reshape(q,(-1,4)).tolist(),coeff=c.tolist(),rank=int(rank),success=bool(ok and rank==len(c)),rss=float(np.linalg.norm(e)))
    def opt(ks,q):
        lo=[];hi=[]
        for k in ks:
            lo.extend([0,0,.025,.025] if k=='radial' else [0,-.8,-.8,.025]);hi.extend([1,1,.8,.8] if k=='radial' else [1,.8,.8,.5])
        r=least_squares(lambda x:solve(ks,x)[0],np.ravel(q),bounds=(lo,hi),max_nfev=150,ftol=1e-11,xtol=1e-11,gtol=1e-11);return row(ks,r.x,r.success)
    rows=[row([],[],True)];parents=rows[:]
    for depth in (1,2):
        children=[]
        for p in parents:
            residual=z-predict(p,u,v)
            for k,(B,P) in bank.items():
                ids=np.argsort(-abs(B.T@residual))[:4]
                for j in ids:children.append(opt(p['kinds']+[k],p['params']+[P[j]]))
        rows+=children;parents=sorted([r for r in children if r['success']],key=lambda r:r['rss'])[:3]
        if not parents:break
    return rows

def acquire(f,seed,mode):
    rng=np.random.default_rng(seed);pool=rng.uniform(0,1,(512,2));p=pool[:165];z=f(*p.T);families=('radial',) if mode=='radial' else FAMILIES
    if mode=='semantic-active':
        models=sorted([r for r in fit(*p.T,z,families) if r['success']],key=lambda r:r['rss'])[:8];spread=np.ptp(np.array([predict(r,*pool.T) for r in models]),axis=0);dist=np.min(np.sum((pool[:,None]-p[None,:])**2,axis=2),axis=1);chosen=[]
        for j in range(33):
            score=np.sqrt(dist)*(1 if j%3==0 else .1+spread/max(spread.max(),1e-15));i=int(np.argmax(score));chosen.append(i);dist=np.minimum(dist,np.sum((pool-pool[i])**2,axis=1))
        extra=pool[chosen]
    else:extra=pool[165:198]
    p=np.vstack([p,extra]);z=np.r_[z,f(*extra.T)];rows=fit(*p.T,z,families);v=grid(8,6,True);w=f(*v);eligible=[r for r in rows if r['success']]
    for r in eligible:r['validation']=float(max(abs(predict(r,*v)-w)))
    best=min(r['validation'] for r in eligible);r=min((r for r in eligible if r['validation']<=best+1e-9),key=lambda r:(len(r['kinds']),r['validation']));return r,rows,p

def truth(terms,u,v):
    # Separate scalar recipe for height oracle; no parameter labels given to fit.
    z=.7+.12*(u-.5)+.08*(v-.5)+.025*u*v
    for k,p,a in terms:
        x,y,s,t=p
        if k=='radial':q=((u-x)/s)**2+((v-y)/t)**2
        else:q=((v-(x+y*(u-.5)+s*(u-.5)**2))/t)**2
        z=z+a*(np.maximum(1-q,0)**5 if k=='compact' else np.exp(-q))
    return z

def normals(f,u,v):
    h=1e-5;gx=(f(u+h,v)-f(u-h,v))/(4*h);gy=(f(u,v+h)-f(u,v-h))/(2.4*h);n=np.column_stack([-gx,-gy,np.ones(len(u))]);return n/np.linalg.norm(n,axis=1)[:,None]

def reflection_metrics(f,g,u,v):
    n,m=normals(f,u,v),normals(g,u,v)
    def angle(a,b):return np.degrees(np.arctan2(np.linalg.norm(np.cross(a,b),axis=1),np.sum(a*b,axis=1)))
    a=angle(n,m);out=dict(normal_max=float(a.max()),normal_p95=float(np.percentile(a,95)))
    for i,inc in enumerate(([0,0,1],[.6,0,.8])):
        v=np.array(inc);r=v-2*(n@v)[:,None]*n;s=v-2*(m@v)[:,None]*m;a=angle(r,s);out['reflection_'+str(i)]=float(a.max())
    return out

def study(seed):
    rng=np.random.default_rng(seed);tasks=[]
    for i,ks in enumerate([('ridge',),('ridge','ridge'),('compact','radial'),('ridge','compact'),('ridge','ridge','radial')]):
        terms=[]
        for j,k in enumerate(ks):
            q=[float(rng.uniform(.28,.42)+.21*j),float(rng.uniform(-.32,.32)),float(rng.uniform(-.25,.25)),float(rng.uniform(.09,.17))] if k!='radial' else [float(rng.uniform(.3,.7)),float(rng.uniform(.35,.65)),.16,.14]
            terms.append((k,q,float(rng.uniform(.025,.055))*(-1 if j==1 else 1)))
        tasks.append(terms)
    u,v=grid(121,65);seams=sorted(set([1/3,2/3]+[i/16 for i in range(1,16)]));dummy=dict(family='gaussian',params=[1]*5);rows=[];meshes={}
    for i,terms in enumerate(tasks):
        key='panel-'+str(i);f=lambda u,v:truth(terms,u,v);row=dict(id=key,terms=terms,readings=246,reference_c2=max(sampled_jumps(f,seams,h=.001)+sampled_jumps(f,seams,h=.0005)+original_estimate(f,seams)));meshes[key+'-reference']=shape(dummy,f)
        for mode in ('radial','semantic','semantic-active'):
            r,opts,p=acquire(f,seed+i,mode);g=lambda u,v:predict(r,u,v);e=float(max(abs(g(u,v)-f(u,v))));c2=max(sampled_jumps(g,seams,h=.001)+sampled_jumps(g,seams,h=.0005)+original_estimate(g,seams));m=reflection_metrics(f,g,u,v);row[mode]=dict(**r,error=e,c2=c2,reflection=m,passed=bool(e<=1e-4 and r['validation']<=5e-5 and c2<=.003 and m['normal_max']<=1 and max(m['reflection_0'],m['reflection_1'])<=2),options=opts,sites=p.tolist());meshes[key+'-'+mode]=shape(dummy,g)
        rows.append(row);print(key,[(m,row[m]['error'],row[m]['c2'],row[m]['passed']) for m in ('radial','semantic','semantic-active')],flush=True)
    return rows,meshes

if __name__=='__main__':
    p=Path(sys.argv[1]);p.mkdir();r,m=study(int(sys.argv[2]));(p/'math.json').write_text(json.dumps(r));(p/'input_meshes.json').write_text(json.dumps(m))
