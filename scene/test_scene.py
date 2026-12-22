import bpy, math, os
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
scene=bpy.context.scene
scene.render.engine='CYCLES'; scene.cycles.samples=16; scene.cycles.device='CPU'
scene.render.resolution_x=540; scene.render.resolution_y=960; scene.render.fps=24
scene.frame_start=1; scene.frame_end=48
frames=os.path.join(os.getcwd(),'out','frames'); os.makedirs(frames,exist_ok=True)
scene.render.filepath=os.path.join(frames,'f')
scene.render.image_settings.file_format='PNG'
bpy.ops.mesh.primitive_monkey_add(size=2, location=(0,0,1))
suz=bpy.context.object
mat=bpy.data.materials.new('Ungu'); mat.use_nodes=True
mat.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(0.45,0.2,0.9,1)
suz.data.materials.append(mat)
for f in range(1,49):
    suz.rotation_euler=(0,0,(f-1)/48*math.tau); suz.keyframe_insert('rotation_euler',frame=f)
bpy.ops.mesh.primitive_plane_add(size=20, location=(0,0,-0.2))
bpy.ops.object.light_add(type='SUN', location=(4,-4,8)); bpy.context.object.data.energy=4
bpy.ops.object.camera_add(location=(0,-7,2.2), rotation=(math.radians(82),0,0))
scene.camera=bpy.context.object
world=bpy.data.worlds.new('W'); scene.world=world; world.use_nodes=True
world.node_tree.nodes['Background'].inputs[0].default_value=(0.05,0.07,0.15,1)
bpy.ops.render.render(animation=True)
import subprocess
subprocess.run(['ffmpeg','-y','-framerate','24','-i',os.path.join(frames,'f%04d.png'),'-c:v','libx264','-pix_fmt','yuv420p',os.path.join(os.getcwd(),'out','test-render.mp4')],check=True)
print('RENDER SELESAI')
