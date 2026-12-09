"""Blender native OBJ import and coordinate audit of DV30 fixtures."""
import bpy, sys, json, math
from mathutils.kdtree import KDTree
from pathlib import Path
root=Path(sys.argv[sys.argv.index('--')+1]); report=[]
for path in sorted(root.glob('*.obj')):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.wm.obj_import(filepath=str(path),forward_axis='Y',up_axis='Z')
    objs=[x for x in bpy.context.scene.objects if x.type=='MESH']; assert len(objs)==1
    obj=objs[0]; mesh=obj.data
    ref=[]; count=0
    for line in path.read_text().splitlines():
        if line.startswith('v '): ref.append(tuple(map(float,line.split()[1:4])))
        elif line.startswith('f '): count+=1
    kd=KDTree(len(ref))
    for i,p in enumerate(ref): kd.insert(p,i)
    kd.balance(); ds=[]; matches=set()
    for v in mesh.vertices:
        _,i,d=kd.find(obj.matrix_world@v.co); ds.append(d); matches.add(i)
    err=max(ds)
    checks={'vertices':len(mesh.vertices)==len(ref)==len(matches),'faces':len(mesh.polygons)==count,'triangle_faces':all(len(p.vertices)==3 for p in mesh.polygons),'coordinate_error':err<=1e-6,'nondegenerate':min(p.area for p in mesh.polygons)>1e-12}
    report.append(dict(method=path.stem,vertices=len(ref),triangles=count,max_coordinate_error_m=err,checks=checks,passed=all(checks.values())))
(root/'blender.json').write_text(json.dumps({'version':bpy.app.version_string,'build_hash':bpy.app.build_hash.decode(),'results':report},indent=2)); print(json.dumps(report,indent=2)); assert len(report)==4 and all(x['passed'] for x in report)
