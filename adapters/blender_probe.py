import bpy, json, sys, math
from pathlib import Path
from mathutils import Vector
out=Path(sys.argv[sys.argv.index('--')+1]);out.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16)
obj=bpy.context.object; obj.name='Synthetic ellipsoid';obj.scale=(1.5,0.9,0.6)
bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
mesh=obj.data;mesh.calc_loop_triangles()
scene=bpy.context.scene;scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=8
scene.render.resolution_x=192;scene.render.resolution_y=192;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG';scene.world=bpy.data.worlds.new('World');scene.world.use_nodes=True;scene.world.node_tree.nodes.get('Background').inputs[0].default_value=(0.15,0.15,0.15,1)
bpy.ops.object.camera_add(location=(3,-4,2));cam=bpy.context.object;cam.rotation_euler=(-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=4;scene.camera=cam
bpy.ops.object.light_add(type='AREA',location=(1,-3,4));light=bpy.context.object;light.rotation_euler=(-light.location).to_track_quat('-Z','Y').to_euler();light.data.energy=400;light.data.shape='DISK';light.data.size=3
scene.render.filepath=str(out/'ellipsoid.png');bpy.ops.render.render(write_still=True)
report={'version':bpy.app.version_string,'vertices':len(mesh.vertices),'triangles':len(mesh.loop_triangles),'dimensions':list(obj.dimensions),'degenerate':sum(t.area<=1e-12 for t in mesh.loop_triangles),'render':'ellipsoid.png'}
(out/'native.json').write_text(json.dumps(report,indent=2));assert report['degenerate']==0 and all(abs(a-b)<1e-5 for a,b in zip(report['dimensions'],(3,1.8,1.2)))
