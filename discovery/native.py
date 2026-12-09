"""Blender-native mesh buffers, Cycles silhouettes, ray-cast depth/face normals."""
import bpy, json, sys, time, math
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
root=Path(sys.argv[sys.argv.index('--')+1]);data=json.loads((root/'input_meshes.json').read_text());size=80
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=1;s.render.threads_mode='FIXED';s.render.threads=2;s.render.resolution_x=s.render.resolution_y=size;s.render.resolution_percentage=100;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';s.render.image_settings.file_format='PNG'
bpy.ops.object.camera_add();cam=bpy.context.object;cam.data.type='ORTHO';cam.data.ortho_scale=3.4;s.camera=cam
mat=bpy.data.materials.new('Mask');mat.use_nodes=True;n=mat.node_tree.nodes;n.clear();e=n.new('ShaderNodeEmission');o=n.new('ShaderNodeOutputMaterial');mat.node_tree.links.new(e.outputs[0],o.inputs[0]);e.inputs[0].default_value=(1,1,1,1)
views={'side':(0,-5,.6),'front':(5,0,.6),'oblique':(3,-4,3)};center=Vector((0,0,.6));out={};start=time.perf_counter()
for key,d in data.items():
    mesh=bpy.data.meshes.new(key);mesh.from_pydata(d['vertices'],[],d['faces']);mesh.update();obj=bpy.data.objects.new(key,mesh);s.collection.objects.link(obj);obj.data.materials.append(mat);mesh.calc_loop_triangles();v=[list(x.co) for x in mesh.vertices];f=[list(p.vertices) for p in mesh.polygons];tris=[list(t.vertices) for t in mesh.loop_triangles];tree=BVHTree.FromPolygons(v,tris,all_triangles=True);out[key]={'vertices':v,'faces':f,'triangles':len(tris),'views':{}}
    for name,loc in views.items():
        cam.location=loc;rot=(center-cam.location).to_track_quat('-Z','Y');cam.rotation_euler=rot.to_euler();s.render.filepath=str(root/(key+'-'+name+'.png'));bpy.ops.render.render(write_still=True)
        direction=rot@Vector((0,0,-1));right=rot@Vector((1,0,0));up=rot@Vector((0,1,0));pixels=[]
        for y in range(size):
            for x in range(size):
                origin=cam.location+right*((x+.5-size/2)*3.4/size)+up*((y+.5-size/2)*3.4/size);hit,normal,idx,dist=tree.ray_cast(origin,direction,20)
                pixels.append(None if hit is None else [dist,*normal])
        out[key]['views'][name]=pixels
    bpy.data.objects.remove(obj,do_unlink=True);bpy.data.meshes.remove(mesh)
(root/'native.json').write_text(json.dumps(out,separators=(',',':')));(root/'runtime.json').write_text(json.dumps(dict(blender=bpy.app.version_string,build_hash=bpy.app.build_hash.decode(),seconds=time.perf_counter()-start,models=len(out),renders=3*len(out),rays=3*len(out)*size*size)))
