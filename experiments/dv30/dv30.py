"""DV30: locality on a developable folded panel. Synthetic only, SI units."""
import json, math, sys, time
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
import trimesh

RADIUS=.23; PEAK=.035
# Fixed gates from DV24; plus protected sheet exact preservation at tolerance.
GATES={'peak_error_m':.00005,'outside_m':.000001,'normal_dot':.8,'protected_m':.000001}
CASES=[(.03,.50,0.),(.07,.43,.04),(.15,.57,-.035)]
METHODS=('xy_compact','xyz_compact','intrinsic_gaussian','intrinsic_compact')

def base(s,y,r):
    s,y=np.broadcast_arrays(s,y); a=s<=1; b=s>=1+math.pi*r
    t=np.clip((s-1)/r,0,math.pi)
    x=np.where(a,s,np.where(b,2+math.pi*r-s,1+r*np.sin(t)))
    z=np.where(a,r,np.where(b,-r,r*np.cos(t)))
    n=np.stack([np.where(a|b,0,np.sin(t)),np.zeros_like(s),np.where(a,1,np.where(b,-1,np.cos(t)))],-1)
    return np.stack([x,y,z],-1),n

def field(s,y,r,cx,cy,method):
    p,n=base(s,y,r); d_intrinsic=np.hypot(s-cx,y-cy)
    if method=='xy_compact': d=np.linalg.norm(p[...,:2]-[cx,cy],axis=-1)
    elif method=='xyz_compact': d=np.linalg.norm(p-[cx,cy,r],axis=-1)
    else: d=d_intrinsic
    q=d/RADIUS
    w=np.exp(-4*q*q) if method=='intrinsic_gaussian' else np.maximum(1-q,0)**4*(4*q+1)
    return p+PEAK*w[...,None]*n

def run(out):
    out.mkdir(parents=True,exist_ok=True); rows=[]; start=time.perf_counter()
    for case,(r,cx,cy) in enumerate(CASES):
        # uniform arclength samples on each segment, no duplicated seams
        for res in (51,101):
            s=np.unique(np.r_[np.linspace(0,1,res),np.linspace(1,1+math.pi*r,res),np.linspace(1+math.pi*r,2+math.pi*r,res)])
            y=np.linspace(-.3,.3,res); S,Y=np.meshgrid(s,y,indexing='ij'); p,n=base(S,Y,r)
            ids=np.arange(S.size).reshape(S.shape); a=ids[:-1,:-1].ravel(); b=ids[1:,:-1].ravel(); c=ids[1:,1:].ravel(); d=ids[:-1,1:].ravel(); faces=np.vstack([np.c_[a,b,c],np.c_[a,c,d]])
            # outward orientation: at upper sheet ds cross dy = +z
            intrinsic=np.hypot(S-cx,Y-cy); protected=S>=1+math.pi*r
            for method in METHODS:
                t=time.perf_counter(); v=field(S,Y,r,cx,cy,method); disp=np.linalg.norm(v-p,axis=-1)
                # finite-difference normal check on an independent staggered dense grid, excluding seams
                ss=(s[1:]+s[:-1])/2; yy=(y[1:]+y[:-1])/2; U,V=np.meshgrid(ss,yy,indexing='ij'); h=1e-6
                du=(field(U+h,V,r,cx,cy,method)-field(U-h,V,r,cx,cy,method))/(2*h)
                dv=(field(U,V+h,r,cx,cy,method)-field(U,V-h,r,cx,cy,method))/(2*h)
                nn=np.cross(du,dv); nn/=np.linalg.norm(nn,axis=-1)[...,None]; _,ref=base(U,V,r)
                dot=float(np.min(np.sum(nn*ref,axis=-1)))
                mesh=trimesh.Trimesh(vertices=v.reshape(-1,3),faces=faces,process=False)
                peak=float(np.linalg.norm(field(cx,cy,r,cx,cy,method)-base(cx,cy,r)[0])); outside=float(disp[intrinsic>=RADIUS].max()); leak=float(disp[protected].max())
                checks={'peak':abs(peak-PEAK)<=GATES['peak_error_m'],'outside':outside<=GATES['outside_m'],'protected':leak<=GATES['protected_m'],'normals':dot>=GATES['normal_dot'],'mesh':bool(mesh.is_winding_consistent and np.min(mesh.area_faces)>1e-12 and len(mesh.split(only_watertight=False))==1)}
                row=dict(case=case,r=r,cx=cx,cy=cy,res=res,method=method,vertices=len(mesh.vertices),triangles=len(faces),peak_m=peak,outside_m=outside,protected_m=leak,min_normal_dot=dot,checks=checks,passed=all(checks.values()),seconds=time.perf_counter()-t); rows.append(row)
                if case==0 and res==51: mesh.export(out/(method+'.obj'))
    report={'gates':GATES,'cases':CASES,'rows':rows,'elapsed_s':time.perf_counter()-start,'scope':'Exact intrinsic metric only for this unrolled developable panel; sampled checks, not global thickness/intersections or general mesh geodesic solver.'}
    (out/'results.json').write_text(json.dumps(report,indent=2)); print(json.dumps({m:{'pass':sum(x['passed'] for x in rows if x['method']==m),'max_protected_mm':1000*max(x['protected_m'] for x in rows if x['method']==m),'max_outside_mm':1000*max(x['outside_m'] for x in rows if x['method']==m),'min_dot':min(x['min_normal_dot'] for x in rows if x['method']==m)} for m in METHODS},indent=2))
    assert all(x['passed'] for x in rows if x['method']=='intrinsic_compact')
    assert any(not x['checks']['protected'] for x in rows if x['method']=='xy_compact')
    assert any(not x['checks']['protected'] for x in rows if x['method']=='xyz_compact')
    assert any(not x['checks']['outside'] for x in rows if x['method']=='intrinsic_gaussian')

if __name__=='__main__': run(Path(sys.argv[1] if len(sys.argv)>1 else 'results'))
