"""Run in Blender: native mesh and three calibrated silhouette renders per candidate."""
import bpy, json, sys, time
from pathlib import Path
from mathutils import Vector
root=Path(sys.argv[sys.argv.index('--')+1]);sys.path.insert(0,str(Path(__file__).resolve().parent));from geometry import P,tasks,mesh,METHODS
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=1;s.render.threads_mode='FIXED';s.render.threads=2;s.render.resolution_x=s.render.resolution_y=P['render_size'];s.render.resolution_percentage=100;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';s.render.image_settings.file_format='PNG'
bpy.ops.object.camera_add();cam=bpy.context.object;cam.data.type='ORTHO';cam.data.ortho_scale=3.4;s.camera=cam
mat=bpy.data.materials.new('Mask');mat.use_nodes=True;n=mat.node_tree.nodes;n.clear();e=n.new('ShaderNodeEmission');o=n.new('ShaderNodeOutputMaterial');mat.node_tree.links.new(e.outputs[0],o.inputs[0]);e.inputs[0].default_value=(1,1,1,1)
views={'side':(0,-5,.6),'front':(5,0,.6),'oblique':(3,-4,3)}; center=Vector((0,0,.6));out={};start=time.perf_counter()
for t in tasks():
    for method in ('reference',)+METHODS:
        key=t['id']+'-'+method;data=mesh(t,method);m=bpy.data.meshes.new(key);m.from_pydata(data['vertices'],[],data['faces']);m.update();obj=bpy.data.objects.new(key,m);s.collection.objects.link(obj);obj.data.materials.append(mat)
        m.calc_loop_triangles();out[key]={'vertices':[list(v.co) for v in m.vertices],'faces':[list(p.vertices) for p in m.polygons],'triangles':len(m.loop_triangles),'controls':data['controls']}
        for name,loc in views.items():
            cam.location=loc;cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler();s.render.filepath=str(root/(key+'-'+name+'.png'));bpy.ops.render.render(write_still=True)
        bpy.data.objects.remove(obj,do_unlink=True);bpy.data.meshes.remove(m)
(root/'native_meshes.json').write_text(json.dumps(out));(root/'runtime.json').write_text(json.dumps({'blender':bpy.app.version_string,'build_hash':bpy.app.build_hash.decode(),'wall_seconds':time.perf_counter()-start,'models':len(out),'renders':len(out)*len(views)}))
