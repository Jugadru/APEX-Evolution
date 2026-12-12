"""Differential feature inference at fixed scalar cost; derivative sensors simulated."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from scipy.linalg import lstsq
from discovery.fit import grid
from structural.study import phi,KINDS
from freeform.bench import shape
from freeform.oracle import sampled_jumps
from freeform.legacy_check import original_estimate


def basis(u,v,ch):
    z=np.zeros_like(u);o=np.ones_like(u)
    return np.where((ch==0)[:,None],np.column_stack([o,u,v,u*v,u*u,v*v]),np.where((ch==1)[:,None],np.column_stack([z,o,z,v,2*u,z]),np.column_stack([z,z,o,u,z,2*v])))


def atom(u,v,ch,q,k):
    x,y,s,t=q;X=(u-x)/s;Y=(v-y)/t;r=X*X+Y*Y
    b=np.exp(-r) if k==0 else np.maximum(1-r,0)**k
    d=b if k==0 else k*np.maximum(1-r,0)**(k-1)
    return np.where(ch==0,b,np.where(ch==1,-2*X*d/s,-2*Y*d/t))


def matrix(u,v,ch,ks,qs):
    return np.column_stack([basis(u,v,ch)]+[atom(u,v,ch,q,k) for k,q in zip(ks,qs)])


def predict(r,u,v,ch):return matrix(u,v,ch,r['kinds'],r['params'])@r['coeff']


def beam(u,v,ch,z):
    # Fixed units: derivatives multiplied by .1, both target and design.
    w=np.where(ch==0,1.,.1);A=basis(u,v,ch)*w[:,None];Z=z*w;Q=np.linalg.qr(A,mode='reduced')[0];X,Y=grid(15,15);bank={}
    for k in KINDS:
        pp=np.array([[x,y,s,s] for s in (.08,.16,.27) for x,y in zip(X,Y)]);B=np.column_stack([atom(u,v,ch,q,k) for q in pp])*w[:,None];B-=Q@(Q.T@B);B/=np.maximum(np.linalg.norm(B,axis=0),1e-12);bank[k]=(B,pp)
    def solve(ks,p):
        M=matrix(u,v,ch,ks,np.reshape(p,(-1,4)))*w[:,None];c,_,rank,_=lstsq(M,Z,cond=1e-11,lapack_driver='gelsy');return M@c-Z,c,rank
    def row(ks,p,ok):
        r,c,rank=solve(ks,p);return dict(kinds=list(ks),params=np.reshape(p,(-1,4)).tolist(),coeff=c.tolist(),rank=int(rank),success=bool(ok and rank==len(c)),rss=float(np.linalg.norm(r)))
    def opt(ks,p):
        n=len(ks);o=least_squares(lambda q:solve(ks,q)[0],np.ravel(p),bounds=([0,0,.025,.025]*n,[1,1,.65,.65]*n),max_nfev=100,ftol=1e-10,gtol=1e-10,xtol=1e-10);return row(ks,o.x,o.success)
    allrows=[row([],[],True)];parents=allrows[:]
    for depth in range(1,4):
        children=[]
        for p in parents:
            r=(z-predict(p,u,v,ch))*w
            for k,(B,pp) in bank.items():
                j=int(np.argmax(abs(B.T@r)));children.append(opt(p['kinds']+[k],p['params']+[pp[j].tolist()]))
        allrows+=children;parents=sorted([r for r in children if r['success']],key=lambda r:r['rss'])[:2]
        if not parents:break
    # One family mutation pass per count, using only fit residual.
    for n in (2,3):
        eligible=[r for r in allrows if r['success'] and len(r['kinds'])==n]
        if not eligible:continue
        r=min(eligible,key=lambda r:r['rss'])
        for i,k in enumerate(r['kinds']):
            for new in KINDS:
                if new==k:continue
                ks=r['kinds'].copy();ks[i]=new;p=np.array(r['params']);p[i,2:]=np.clip(p[i,2:]*np.sqrt(max(new,1)/max(k,1)),.025,.65);allrows.append(opt(ks,p))
    return allrows


def identifiability(r,u,v,ch):
    w=np.where(ch==0,1.,.1);ks=r['kinds'];q=np.array(r['params']);c=np.array(r['coeff']);M=matrix(u,v,ch,ks,q);J=[M]
    for i in range(len(ks)):
        for j in range(4):
            p=q[i].copy();m=p.copy();p[j]+=1e-6;m[j]-=1e-6;J.append(((atom(u,v,ch,p,ks[i])-atom(u,v,ch,m,ks[i]))*c[6+i]/2e-6)[:,None])
    A=np.column_stack(J)*w[:,None];norm=np.linalg.norm(A,axis=0);sv=np.linalg.svd(A/np.maximum(norm,1e-30),compute_uv=False);return dict(columns=A.shape[1],rank=int(np.sum(sv>sv[0]*1e-9)),ratio=float(sv[-1]/sv[0]),min_column_norm=float(min(norm)))


def acquire(f,seed,mode):
    rng=np.random.default_rng(seed);pool=rng.uniform(0,1,(512,2));v=np.array(grid(8,6,True)).T;initial=pool[:90];ch=np.zeros(90,int)
    if mode=='position':sites=pool[:198];ch=np.zeros(198,int)
    else:
        if mode=='active':
            models=sorted([r for r in beam(*initial.T,ch,f(*initial.T,ch)) if r['success']],key=lambda r:r['rss'])[:8];u,y=pool.T
            preds=[np.array([predict(r,u,y,np.full(len(u),c)) for r in models]) for c in range(3)];spread=np.ptp(preds[0],axis=0)+.1*(np.ptp(preds[1],axis=0)+np.ptp(preds[2],axis=0));dist=np.min(np.sum((pool[:,None]-initial[None,:])**2,axis=2),axis=1);chosen=[]
            for _ in range(36):
                j=int(np.argmax((.1+spread/max(spread.max(),1e-15))*np.sqrt(dist)));chosen.append(j);dist=np.minimum(dist,np.sum((pool-pool[j])**2,axis=1));dist[chosen]=0
            extra=pool[chosen]
        else:extra=pool[90:126]
        sites=np.vstack([initial,np.repeat(extra,3,axis=0)]);ch=np.r_[ch,np.tile(np.arange(3),36)]
    z=f(*sites.T,ch);rows=beam(*sites.T,ch,z);val=f(*v.T,np.zeros(len(v),int));eligible=[r for r in rows if r['success']]
    for r in eligible:r['validation']=float(max(abs(predict(r,*v.T,np.zeros(len(v),int))-val)))
    best=min(r['validation'] for r in eligible);r=min((r for r in eligible if r['validation']<=best+1e-9),key=lambda r:(len(r['kinds']),r['validation']));return r,identifiability(r,*sites.T,ch),sites,ch,rows


def truth(terms,u,v,ch):
    # Separate formula for simulated observations (including slopes).
    out=np.where(ch==0,.7,0.)
    for k,q,a in terms:
        x,y,s,t=q;d=((u-x)/s)**2+((v-y)/t)**2;f=np.exp(-d) if k==0 else np.maximum(0,1-d)**k;g=np.exp(-d) if k==0 else k*np.maximum(0,1-d)**(k-1);out=out+a*np.where(ch==0,f,np.where(ch==1,-2*(u-x)/s**2*g,-2*(v-y)/t**2*g))
    return out


def study(seed,old):
    rng=np.random.default_rng(seed);tasks=[('reg-reserve-2',r['terms']) for r in old if r['id']=='reserve-2']
    for i,ks in enumerate([(3,5),(0,7,5),(3,5,9),(0,0,7)]):
        terms=[(k,[float(rng.uniform(.27,.40)+j*.13),float(rng.uniform(.39,.61)),float(rng.uniform(.14,.24)),float(rng.uniform(.15,.26))],float(rng.uniform(.025,.065))*(-1 if j==1 else 1)) for j,k in enumerate(ks)];tasks.append(('fresh-'+str(i),terms))
    # Compact feature much narrower than acquisition spacing, outside allowed width.
    tasks.append(('narrow-ood',[(3,[.513,.527,.012,.012],.025)]))
    d=grid(121,65);seams=sorted(set([1/3,2/3]+[j/16 for j in range(1,16)]));dummy=dict(family='gaussian',params=[1]*5);out=[];meshes={}
    for i,(key,terms) in enumerate(tasks):
        f=lambda u,v,ch:truth(terms,u,v,ch);ref=lambda u,v:f(u,v,np.zeros(len(u),int));row=dict(id=key,terms=terms,readings=246,reference_c2=max(sampled_jumps(ref,seams,h=.001)+sampled_jumps(ref,seams,h=.0005)+original_estimate(ref,seams)));meshes[key+'-reference']=shape(dummy,ref)
        for mode in ('position','mixed','active'):
            r,ident,sites,ch,opts=acquire(f,seed+i,mode);g=lambda u,v:predict(r,u,v,np.zeros(len(u),int));err=float(max(abs(g(*d)-ref(*d))));c2=max(sampled_jumps(g,seams,h=.001)+sampled_jumps(g,seams,h=.0005)+original_estimate(g,seams));row[mode]=dict(**r,identifiability=ident,error=err,c2=c2,passed=bool(err<=1e-4 and r['validation']<=5e-5 and c2<=.003),sites=sites.tolist(),channels=ch.tolist(),options=opts);meshes[key+'-'+mode]=shape(dummy,g)
        out.append(row);print(key,[(m,row[m]['error'],row[m]['c2'],row[m]['kinds']) for m in ('position','mixed','active')],flush=True)
    return out,meshes


if __name__=='__main__':
    p=Path(sys.argv[1]);p.mkdir(exist_ok=False);r,m=study(int(sys.argv[2]),json.load(open(sys.argv[3])));(p/'math.json').write_text(json.dumps(r));(p/'input_meshes.json').write_text(json.dumps(m))
