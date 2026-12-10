"""Post-freeze Blender diagnostic: same ray arithmetic and actual loop triangulation."""
import bpy,json,sys
from pathlib import Path
from mathutils import Vector
root=Path(sys.argv[sys.argv.index('--')+1]);request=json.loads((root/'ray_requests.json').read_text());data=json.loads((root/'native.json').read_text());out={'rays':[],'diagonals':{}}
bpy.ops.wm.read_factory_settings(use_empty=True);center=Vector((0,0,.6));size=80
bpy.ops.object.camera_add();cam=bpy.context.object
for r in request:
    cam.location={'side':(0,-5,.6),'front':(5,0,.6),'oblique':(3,-4,3)}[r['view']];rot=(center-cam.location).to_track_quat('-Z','Y');direction=rot@Vector((0,0,-1));right=rot@Vector((1,0,0));up=rot@Vector((0,1,0));y,x=divmod(r['pixel'],size);origin=cam.location+right*((x+.5-size/2)*3.4/size)+up*((y+.5-size/2)*3.4/size);out['rays'].append(dict(**r,origin=list(origin),direction=list(direction)))
for key,n in data.items():
    if not key.startswith(('reg-seam','fresh-seam')):continue
    mesh=bpy.data.meshes.new(key);mesh.from_pydata(n['vertices'],[],n['faces']);mesh.update();mesh.calc_loop_triangles();assert all(list(v.co)==p for v,p in zip(mesh.vertices,n['vertices']));bits=[];ts=mesh.loop_triangles
    for i,p in enumerate(mesh.polygons):
        a,b,c,d=p.vertices;t0=set(ts[2*i].vertices);t1=set(ts[2*i+1].vertices);assert ts[2*i].polygon_index==i and ts[2*i+1].polygon_index==i;diag=t0&t1;assert diag in ({a,c},{b,d});assert t0|t1=={a,b,c,d};bits.append('0' if diag=={a,c} else '1')
    out['diagonals'][key]=''.join(bits);bpy.data.meshes.remove(mesh)
(root/'ray_capture.json').write_text(json.dumps(out,separators=(',',':')))
