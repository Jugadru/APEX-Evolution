"""Capture actual represented orthographic rays and Blender loop diagonals."""
import bpy,json,sys
from pathlib import Path
from mathutils import Vector
root=Path(sys.argv[sys.argv.index('--')+1]);n=json.loads((root/'native.json').read_text());key=root.name;out={'rays':[],'diagonals':{}};bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.object.camera_add();cam=bpy.context.object;center=Vector((0,0,.6));ref=n[key+'-reference']
for label in ('coarse','fine'):
    if key+'-'+label not in n:continue
    a=n[key+'-'+label]
    for view,loc in [('side',(0,-5,.6)),('front',(5,0,.6)),('oblique',(3,-4,3))]:
        cam.location=loc;rot=(center-cam.location).to_track_quat('-Z','Y');d=rot@Vector((0,0,-1));right=rot@Vector((1,0,0));up=rot@Vector((0,1,0));pairs=[(i,p,q) for i,(p,q) in enumerate(zip(a['views'][view],ref['views'][view])) if p is not None and q is not None];worst=max(pairs,key=lambda z:abs(z[1][0]-z[2][0]));grazing=min(pairs,key=lambda z:abs(Vector(z[2][1:]).dot(d)))
        for kind,(i,p,q) in [('worst',worst),('grazing',grazing)]:
            y,x=divmod(i,80);o=cam.location+right*((x+.5-40)*3.4/80)+up*((y+.5-40)*3.4/80);out['rays'].append(dict(label=label,view=view,kind=kind,pixel=i,origin=list(o),direction=list(d),native_depth=[p[0],q[0]],incidence=abs(Vector(q[1:]).dot(d))))
for label in ('reference','coarse','fine'):
    if key+'-'+label not in n:continue
    data=n[key+'-'+label];mesh=bpy.data.meshes.new(label);mesh.from_pydata(data['vertices'],[],data['faces']);mesh.update();mesh.calc_loop_triangles();assert all(list(v.co)==p for v,p in zip(mesh.vertices,data['vertices']));bits=[];ts=mesh.loop_triangles
    for i,p in enumerate(mesh.polygons):
        a,b,c,d=p.vertices;t0=set(ts[2*i].vertices);t1=set(ts[2*i+1].vertices);assert ts[2*i].polygon_index==i and ts[2*i+1].polygon_index==i;diag=t0&t1;assert diag in ({a,c},{b,d}) and t0|t1=={a,b,c,d};bits.append('0' if diag=={a,c} else '1')
    out['diagonals'][label]=''.join(bits);bpy.data.meshes.remove(mesh)
(root/'ray_capture.json').write_text(json.dumps(out,separators=(',',':')))
