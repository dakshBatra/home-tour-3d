# street panoramas seen from the two balconies at three floor heights (sky left transparent)
import sys,os,math,json
D=os.path.dirname(os.path.abspath(__file__)); A=sys.argv[sys.argv.index('--')+1:]; OUT=A[0]; PW=int(A[1]); SP=int(A[2]); W,SMP,WANT=800,4,[]; os.makedirs(OUT,exist_ok=True)
for f in('lib.py','lib2.py','shell.py','views.py'): exec(compile(open(D+'/'+f).read(),f,'exec'))
for t,obs in TAGS.items():
    for o in obs: o.hide_render=t not in('out','sun')
for ls in DAY.values():
    for l in ls: l.hide_render=True
sun.data.energy=3.2; sun.data.color=(1,.95,.88); sun.data.angle=.03; sun.rotation_quaternion=Vector((-.45,.12,-.75)).to_track_quat('-Z','Y')
sc.render.film_transparent=True; cy.samples=SP; cy.use_adaptive_sampling=True; cy.use_denoising=True
nm=bpy.data.materials.new('night'); nm.use_nodes=True; nt=nm.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); oi=nt.nodes.new('ShaderNodeObjectInfo'); mt=nt.nodes.new('ShaderNodeMath'); mt.operation='GREATER_THAN'; mt.inputs[1].default_value=.62; nt.links.new(oi.outputs['Random'],mt.inputs[0]); m2=nt.nodes.new('ShaderNodeMath'); m2.operation='MULTIPLY'; m2.inputs[1].default_value=1.0; nt.links.new(mt.outputs[0],m2.inputs[0]); b.inputs['Emission Color'].default_value=(1,1,1,1); nt.links.new(m2.outputs[0],b.inputs['Emission Strength'])
cam=bpy.data.cameras.new('p'); cam.type='PANO'; q=cam if hasattr(cam,'panorama_type') else cam.cycles; q.panorama_type='EQUIRECTANGULAR'
q.longitude_min=-math.radians(100); q.longitude_max=math.radians(100); q.latitude_min=-math.radians(62); q.latitude_max=math.radians(38)
co=bpy.data.objects.new('p',cam); col.objects.link(co); sc.camera=co; sc.render.resolution_x=PW; sc.render.resolution_y=PW//2
vs=sc.view_settings; vs.view_transform='Standard'; vs.look='None'; vs.exposure=-.9; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
w.node_tree.nodes
for side,y,rz in(('w',-5.6,180),('e',55.6,0)):
    co.rotation_euler=(R(90),0,R(rz))
    for fl in(0,1,2):
        co.location=(4*F,y*F,(5.2+fl*RS)*F); sc.render.filepath=f'{OUT}/{side}{fl}.png'; bpy.ops.render.render(write_still=True); print('PANO',side,fl,flush=True)
# lit windows at night
M_=M['bglass']; 
for o in TAGS['out']:
    if o.type=='MESH' and o.data.materials and o.data.materials[0]==M_: o.data.materials[0]=nm
sc.world=None; sun.hide_render=True; sc.render.resolution_x=PW//2; sc.render.resolution_y=PW//4; sc.render.image_settings.color_mode='BW'; cy.samples=24; sc.render.film_transparent=False
for side,y,rz in(('w',-5.6,180),('e',55.6,0)):
    co.rotation_euler=(R(90),0,R(rz))
    for fl in(0,1,2): co.location=(4*F,y*F,(5.2+fl*RS)*F); sc.render.filepath=f'{OUT}/n{side}{fl}.png'; bpy.ops.render.render(write_still=True)
print('PANOS OK')
