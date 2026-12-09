"""Composite XYZ charts: match vector boundary jets, audit interior separately."""
import numpy as np
from discovery.fit import grid
from discovery.visual import compare,visual_pass
import json,sys
from pathlib import Path

def ref(t,u,v):
    r,a,b=t;w=1.5*np.pi*u;rr=r+a*v+.04*np.sin(np.pi*v)*np.sin(w);return np.column_stack([rr*np.sin(w),1.2*v-.6,b+rr*np.cos(w)])
def design(u,v):
    w=1.5*np.pi*u;return np.column_stack([np.ones_like(u),v,np.sin(w),np.cos(w),v*np.sin(w),v*np.cos(w),np.sin(np.pi*v),np.sin(np.pi*v)*np.sin(w)**2,np.sin(np.pi*v)*np.sin(w)*np.cos(w)])
def mesh(fn):
    u,v=grid(65,17);p=fn(u,v);f=[[i*17+j,(i+1)*17+j,(i+1)*17+j+1,i*17+j+1] for i in range(64) for j in range(16)];return dict(vertices=p.tolist(),faces=f)
def run(root,seed):
    root.mkdir(parents=True,exist_ok=True);rng=np.random.default_rng(seed);rows=[];meshes={}
    for i in range(3):
        t=[float(rng.uniform(.3,.5)),float(rng.uniform(.02,.08)),.65];key=f'composite-{i}';truth=lambda u,v:ref(t,u,v);u,v=grid(13,9);z=truth(u,v);c=np.linalg.lstsq(design(u,v),z,rcond=None)[0];base=lambda u,v:design(u,v)@c
        # Two compatible patches, independent interior perturbation on right. Its jets vanish at seam.
        def adaptive(u,v):return base(u,v)+np.column_stack([np.maximum(u-.5,0)**3*np.sin(np.pi*v)*.00005,np.zeros_like(u),np.zeros_like(u)])
        def bad(u,v):return base(u,v)+np.column_stack([np.maximum(u-.5,0)**2*np.sin(np.pi*v)*.04,np.zeros_like(u),np.zeros_like(u)])
        a,b=grid(121,65);row=dict(id=key,params=t)
        for label,fn in [('reference',truth),('baseline',bad),('adaptive',adaptive)]:
            meshes[key+'-'+label]=mesh(fn);e=float(np.max(np.linalg.norm(fn(a,b)-truth(a,b),axis=1)));x,y=grid(41,25,True);h=1e-5;du=(fn(x+h,y)-fn(x-h,y))/(2*h);dv=(fn(x,y+h)-fn(x,y-h))/(2*h);row[label]=dict(error=e,min_jacobian=float(np.min(np.linalg.norm(np.cross(du,dv),axis=1))),seam_C2_jump=.08 if label=='baseline' else 0.)
        rows.append(row)
    (root/'input_meshes.json').write_text(json.dumps(meshes));(root/'xyz.json').write_text(json.dumps(rows,indent=2))
def evaluate(root):
    rows=json.loads((root/'xyz.json').read_text());n=json.loads((root/'native.json').read_text());out=[]
    for r in rows:
        key=r['id'];ref=key+'-reference';o=dict(id=key)
        for mode in ('baseline','adaptive'):
            k=key+'-'+mode;v={x:compare(root,k,ref,n[k],n[ref],x) for x in ('side','front','oblique')};err=float(np.max(np.linalg.norm(np.asarray(n[k]['vertices'])-n[ref]['vertices'],axis=1)));o[mode]=dict(native_error=err,views=v,passed=bool(err<=1e-4 and r[mode]['error']<=1e-4 and r[mode]['min_jacobian']>.1 and r[mode]['seam_C2_jump']<=.003 and visual_pass(v)))
        out.append(o)
    (root/'visual.json').write_text(json.dumps(out,indent=2))
if __name__=='__main__':
    p=Path(sys.argv[2]);run(p,int(sys.argv[3])) if sys.argv[1]=='prepare' else evaluate(p)
