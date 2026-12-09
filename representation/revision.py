"""Second frozen comparison: joint weight-family search, stable local refinement, finer XYZ meshes."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from representation.fit import rational,gaussian,spline,fixtures,candidates
from representation.seam import graph,study as seams
from information.fit import choose_sites,ridge
from discovery.fit import grid
from freeform.bench import shape
from freeform.oracle import sampled_jumps
from freeform.legacy_check import original_estimate
from discovery.visual import compare,visual_pass
from discovery.audit import audit


def select(obs,val):
    u,v,z=obs;x,y,w=val;rows=candidates(obs,val)
    def add(name,f):rows.append((name,f,float(max(abs(f(x,y)-w)))))
    f=rows[0][1];i=int(np.argmax(abs(f(x,y)-w)));a,b=[float(np.clip(np.floor((t-.375)*8)/8,0,.25)) for t in (x[i],y[i])];D=spline((a,a+.75,b,b+.75));M=D(u,v)
    for lam in (1e-8,1e-5,1e-3):
        c=ridge(M,z,lam);add('local-ridge-'+str(lam),lambda u,v,c=c:D(u,v)@c)
    for k in range(3):
        A=rational(u,v,k);r=z-A@np.linalg.lstsq(A,z,rcond=None)[0];ids=[]
        for i in np.argsort(-abs(r)):
            if all(np.hypot(u[i]-u[j],v[i]-v[j])>.12 for j in ids):ids.append(i)
            if len(ids)==2:break
        def fit(q):
            M=np.column_stack([A,gaussian(u,v,q)]);c=np.linalg.lstsq(M,z,rcond=1e-11)[0];return M@c-z,c
        for i in ids:
            for s in (.06,.16,.3):
                opt=least_squares(lambda q:fit(q)[0],[u[i],v[i],s,s],bounds=([0,0,.025,.025],[1,1,.8,.8]),max_nfev=150,ftol=1e-11,gtol=1e-11,xtol=1e-11);q=opt.x;c=fit(q)[1];add('joint-'+str(k),lambda u,v,c=c,q=q,k=k:rational(u,v,k)@c[:16]+c[16]*gaussian(u,v,q))
    best=min(r[2] for r in rows);ties=[r for r in rows if r[2]<=best+1e-10]
    def complexity(r):return 16 if r[0].startswith('nurbs') else 21 if r[0].startswith(('joint','hybrid')) else 22 if r[0]=='rbf' else 82
    return min(ties,key=lambda r:(complexity(r),r[2])),rows


def prepare(root,seed):
    root.mkdir(exist_ok=False,parents=True);a=grid(13,9);v=grid(12,8,True);p=grid(24,16,True);d=grid(121,65);D=spline();ids=choose_sites(D(*a),D(*p),D(*v),np.zeros(len(v[0])),33,'leverage');xy=tuple(np.r_[x,y[ids]] for x,y in zip(a,p));rows=[];meshes={};dummy=dict(family='gaussian',params=[1]*5);s=sorted(set([1/3,2/3]+[i/16 for i in range(1,16)]))
    ts=[('reg-'+k,family,f) for k,family,f in fixtures(365996528) if family=='hybrid']+fixtures(seed)
    for key,family,f in ts:
        obs=(*xy,f(*xy));val=(*v,f(*v));(name,fn,e),opts=select(obs,val);dense=f(*d);err=float(max(abs(fn(*d)-dense)));row=dict(id=key,family=family,selected=name,validation=e,dense=err,readings=246,options=[dict(name=n,validation=t,dense=float(max(abs(g(*d)-dense)))) for n,g,t in opts]);row['c2']=max(sampled_jumps(fn,s,h=.001)+sampled_jumps(fn,s,h=.0005)+original_estimate(fn,s));row['pass_math']=bool(err<=1e-4 and e<=5e-5 and row['c2']<=.003);rows.append(row);meshes[key+'-reference']=shape(dummy,f);meshes[key+'-adaptive']=shape(dummy,fn);print(key,name,err,row['pass_math'],flush=True)
    sr,_=seams(seed);nu,nv=257,65
    for r in sr:
        for label,neg in [('reference',0.),('adaptive',0.),('negative',.02)]:
            u,v=grid(nu,nv);u=2*u-1;x=.8*u;y=1.2*v-.6;m=u>0;k=r['warp'];sh=r['shear']
            if label!='reference':x[m]=.8*(u[m]+k*u[m]*(1-u[m]));y[m]+=sh*u[m]*v[m]*(1-v[m])
            z=graph(x,y,r['amplitude'],neg);faces=[[j*nv+l,(j+1)*nv+l,(j+1)*nv+l+1,j*nv+l+1] for j in range(nu-1) for l in range(nv-1)];meshes[r['id']+'-'+label]=dict(vertices=np.column_stack([x,y,z]).tolist(),faces=faces)
    for name,data in [('math',rows),('seams',sr),('input_meshes',meshes)]: (root/(name+'.json')).write_text(json.dumps(data,indent=2))


def evaluate(root):
    rows=json.loads((root/'math.json').read_text());sr=json.loads((root/'seams.json').read_text());data=json.loads((root/'native.json').read_text());out=[];dummy=dict(family='gaussian',params=[1]*5)
    for r in rows:
        key=r['id'];ref=key+'-reference';k=key+'-adaptive';n=data[k];a=audit(dummy,n,None);e=float(np.max(np.linalg.norm(np.asarray(n['vertices'])-np.asarray(data[ref]['vertices']),axis=1)));v={x:compare(root,k,ref,n,data[ref],x) for x in ('side','front','oblique')};out.append(dict(id=key,vertex_error=e,views=v,passed=bool(r['pass_math'] and e<=1e-4 and a['manifold'] and not a['degenerate'] and a['volume']>0 and a['clearance']>0 and visual_pass(v))))
    so=[]
    for r in sr:
        key=r['id'];ref=key+'-reference';o=dict(id=key)
        for label in ('adaptive','negative'):
            k=key+'-'+label;v={x:compare(root,k,ref,data[k],data[ref],x) for x in ('side','front','oblique')};o[label]=dict(views=v,visual_pass=visual_pass(v),analytic_g2=r['metrics'][label]['tensor_jump']<=.003)
        so.append(o)
    (root/'visual.json').write_text(json.dumps(dict(height=out,seams=so,runtime=json.loads((root/'runtime.json').read_text())),indent=2))
if __name__=='__main__':
    p=Path(sys.argv[2]);prepare(p,int(sys.argv[3])) if sys.argv[1]=='prepare' else evaluate(p)
