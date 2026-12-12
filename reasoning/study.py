"""Sequential scalar acquisition; committee covariance is a heuristic, not calibrated probability."""
import json,sys
from pathlib import Path
import numpy as np
from guided.study import beam,predict,truth,acquire,identifiability
from discovery.fit import grid
from freeform.bench import shape
from freeform.oracle import sampled_jumps
from freeform.legacy_check import original_estimate


def sequential(f,seed):
    rng=np.random.default_rng(seed);pool=rng.uniform(0,1,(512,2));sites=pool[:90].copy();ch=np.zeros(90,int);z=f(*sites.T,ch);used=np.zeros((3,512),bool);used[0,:90]=True;trace=[];target=grid(17,17)
    for stage in range(3):
        models=sorted([r for r in beam(*sites.T,ch,z) if r['success']],key=lambda r:r['rss'])[:8]
        T=np.array([predict(r,*target,np.zeros(len(target[0]),int)) for r in models]);T-=T.mean(0)
        P=np.array([[predict(r,*pool.T,np.full(len(pool),c))*(1 if c==0 else .1) for r in models] for c in range(3)]);P-=P.mean(1,keepdims=True)
        # Reduction in committee variance under a scalar linear update; no calibrated covariance claim.
        var=np.mean(P**2,axis=1);cov=np.einsum('mt,cmq->ctq',T,P)/len(models);gain=np.mean(cov**2,axis=1)/(var+1e-10);gain/=max(gain.max(),1e-30)
        dist=np.min(np.sum((pool[:,None]-sites[None,:])**2,axis=2),axis=1)
        for step in range(36):
            if step%4==0:c,j=0,int(np.argmax(np.where(used[0],-1,dist)))
            else:
                score=gain*(.05+np.sqrt(dist))[None,:];score[0]+=.02*np.sqrt(dist);score[used]=-1;c,j=np.unravel_index(np.argmax(score),score.shape)
            used[c,j]=True;p=pool[j:j+1];value=f(*p.T,np.array([c]));sites=np.vstack([sites,p]);ch=np.r_[ch,c];z=np.r_[z,value];dist=np.minimum(dist,np.sum((pool-p[0])**2,axis=1));trace.append(dict(stage=stage,channel=int(c),pool=int(j),value=float(value[0])))
    rows=beam(*sites.T,ch,z);v=grid(8,6,True);w=f(*v,np.zeros(48,int));eligible=[r for r in rows if r['success']]
    for r in eligible:r['validation']=float(max(abs(predict(r,*v,np.zeros(48,int))-w)))
    best=min(r['validation'] for r in eligible);r=min((r for r in eligible if r['validation']<=best+1e-9),key=lambda r:(len(r['kinds']),r['validation']))
    return r,identifiability(r,*sites.T,ch),sites,ch,rows,trace


def study(seed,old):
    rng=np.random.default_rng(seed);tasks=[('reg-fresh-1',r['terms']) for r in old if r['id']=='fresh-1']
    for i,ks in enumerate([(3,5),(0,7,5),(3,0,9),(3,)]):
        terms=[]
        for j,k in enumerate(ks):
            s,t=rng.uniform(.035,.055,2) if i==3 else rng.uniform(.12,.23,2);terms.append((k,[float(rng.uniform(.28,.4)+j*.13),float(rng.uniform(.36,.64)),float(s),float(t)],float(rng.uniform(.025,.06))*(-1 if j==1 else 1)))
        tasks.append(('fresh-'+str(i),terms))
    tasks.append(('narrow-ood',[(3,[.513,.527,.012,.012],.025)]));d=grid(121,65);s=sorted(set([1/3,2/3]+[j/16 for j in range(1,16)]));dummy=dict(family='gaussian',params=[1]*5);out=[];meshes={}
    for i,(key,terms) in enumerate(tasks):
        f=lambda u,v,ch:truth(terms,u,v,ch);ref=lambda u,v:f(u,v,np.zeros(len(u),int));row=dict(id=key,terms=terms,readings=246,reference_c2=max(sampled_jumps(ref,s,h=.001)+sampled_jumps(ref,s,h=.0005)+original_estimate(ref,s)));meshes[key+'-reference']=shape(dummy,ref)
        for mode in ('position','mixed','sequential'):
            if mode=='sequential':r,ident,sites,ch,opts,trace=sequential(f,seed+i)
            else:r,ident,sites,ch,opts=acquire(f,seed+i,mode);trace=[]
            g=lambda u,v:predict(r,u,v,np.zeros(len(u),int));err=float(max(abs(g(*d)-ref(*d))));c2=max(sampled_jumps(g,s,h=.001)+sampled_jumps(g,s,h=.0005)+original_estimate(g,s));row[mode]=dict(**r,identifiability=ident,error=err,c2=c2,passed=bool(err<=1e-4 and r['validation']<=5e-5 and c2<=.003),sites=sites.tolist(),channels=ch.tolist(),counts=np.bincount(ch,minlength=3).tolist(),trace=trace,options=opts);meshes[key+'-'+mode]=shape(dummy,g)
        out.append(row);print(key,[(m,row[m]['error'],row[m]['c2'],row[m]['counts']) for m in ('position','mixed','sequential')],flush=True)
    return out,meshes

if __name__=='__main__':
    p=Path(sys.argv[1]);p.mkdir(exist_ok=False);r,m=study(int(sys.argv[2]),json.load(open(sys.argv[3])));(p/'math.json').write_text(json.dumps(r));(p/'input_meshes.json').write_text(json.dumps(m))
