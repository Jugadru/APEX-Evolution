"""Known-correspondence non-height XYZ patches. Separate scope from height QA."""
import json,sys
from pathlib import Path
import numpy as np
from discovery.fit import grid,P
from discovery.visual import compare,visual_pass

def design(u,v,harmonic):
    if harmonic:
        return np.column_stack([np.ones_like(u),u,v,v*v,np.sin(1.5*np.pi*u),np.cos(1.5*np.pi*u),v*np.sin(1.5*np.pi*u),v*np.cos(1.5*np.pi*u)])
    return np.column_stack([u**i*v**j for i in range(4) for j in range(4)])
def truth(t,u,v):
    r,a,b=t;w=1.5*np.pi*u;rr=r+a*v
    return np.column_stack([rr*np.sin(w),1.2*v-.6,b+rr*np.cos(w)])
def mesh(fn):
    # Open diagnostic sheet, no solid/thickness/production claim.
    u,v=grid(65,17);p=fn(u,v);f=[]
    for i in range(64):
        for j in range(16):k=i*17+j;f.append([k,k+17,k+18,k+1])
    return dict(vertices=p.tolist(),faces=f)
def run(root,seed):
    root.mkdir(parents=True,exist_ok=True);rng=np.random.default_rng(seed);records=[];meshes={}
    for i in range(3):
        t=[float(rng.uniform(.3,.55)),float(rng.uniform(.02,.08)),.65];key=f'xyz-{i}';ref=lambda u,v:truth(t,u,v);u,v=grid(13,9);z=ref(u,v);a,b=grid(121,65);row=dict(id=key,params=t)
        for label,h in [('reference',None),('baseline',False),('adaptive',True)]:
            if h is None:fn=ref
            else:
                c=np.linalg.lstsq(design(u,v,h),z,rcond=None)[0];fn=lambda u,v,c=c,h=h:design(u,v,h)@c
            m=mesh(fn);meshes[key+'-'+label]=m;row[label]=dict(dense_error=float(np.max(np.linalg.norm(fn(a,b)-ref(a,b),axis=1))))
            # central differences on interior, check sampled regularity (not global injectivity).
            x,y=grid(31,21,True);eps=1e-5;du=(fn(x+eps,y)-fn(x-eps,y))/(2*eps);dv=(fn(x,y+eps)-fn(x,y-eps))/(2*eps);row[label]['min_jacobian']=float(np.min(np.linalg.norm(np.cross(du,dv),axis=1)))
        records.append(row)
    (root/'input_meshes.json').write_text(json.dumps(meshes));(root/'xyz.json').write_text(json.dumps(dict(seed=seed,records=records),indent=2))
def evaluate(root):
    r=json.loads((root/'xyz.json').read_text());n=json.loads((root/'native.json').read_text());out=[]
    for t in r['records']:
        key=t['id'];ref=key+'-reference';row=dict(id=key)
        for label in ('baseline','adaptive'):
            k=key+'-'+label;d=np.asarray(n[k]['vertices'])-np.asarray(n[ref]['vertices']);e=float(np.max(np.linalg.norm(d,axis=1)));v={x:compare(root,k,ref,n[k],n[ref],x) for x in ('side','front','oblique')};row[label]=dict(native_error=e,views=v,pass_scoped=bool(e<=P['height'] and t[label]['dense_error']<=P['height'] and t[label]['min_jacobian']>.1 and visual_pass(v)))
        out.append(row)
    (root/'xyz-visual.json').write_text(json.dumps(dict(rows=out,runtime=json.loads((root/'runtime.json').read_text())),indent=2))
if __name__=='__main__':
    root=Path(sys.argv[2]);run(root,int(sys.argv[3])) if sys.argv[1]=='prepare' else evaluate(root)
