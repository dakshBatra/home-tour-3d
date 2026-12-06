# street panoramas from the two balconies at four floor heights, taken from the new street (sky transparent)
import sys,os,math
D=os.path.dirname(os.path.abspath(__file__)); MD=D+'/../model'; A=sys.argv[sys.argv.index('--')+1:]; OUT=A[0]; PW=int(A[1]); SP=int(A[2]); W,SMP=800,4; os.makedirs(OUT,exist_ok=True)
for f in('lib.py','lib2.py'): exec(compile(open(MD+'/'+f).read(),f,'exec'))
exec(compile(open(D+'/site.py').read(),'site.py','exec'))
v_=open(MD+'/views.py').read(); exec(v_[v_.index('w=bpy.data.worlds.new'):v_.index('# soft daylight')]); exec(v_[v_.index("sc.render.engine='CYCLES'"):v_.index('def setup')])
KEEP=('street','park','near','row','far','gyard','cars','sun')  # the two Innovas on the ramp show from the front balconies
for t,obs in TAGS.items():
    for o in obs: o.hide_render=t not in KEEP or o.type=='LIGHT' and t!='sun'
ES=[next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None) for m in M.values()]; ES=[(b,b.inputs['Emission Strength'].default_value) for b in ES if b]
for b,e in ES: b.inputs['Emission Strength'].default_value=0
sun.data.energy=3.2; sun.data.color=(1,.95,.88); sun.data.angle=.03; sun.rotation_quaternion=Vector((-.45,.12,-.75)).to_track_quat('-Z','Y')
sc.render.film_transparent=True; cy.samples=SP; cy.use_adaptive_sampling=True; cy.use_denoising=True
cam=bpy.data.cameras.new('p'); cam.type='PANO'; q=cam if hasattr(cam,'panorama_type') else cam.cycles; q.panorama_type='EQUIRECTANGULAR'; cam.clip_end=1000
q.longitude_min=-math.radians(100); q.longitude_max=math.radians(100); q.latitude_min=-math.radians(62); q.latitude_max=math.radians(38)
co=bpy.data.objects.new('p',cam); col.objects.link(co); sc.camera=co; sc.render.resolution_x=PW; sc.render.resolution_y=PW//2; sc.render.resolution_percentage=100
vs=sc.view_settings; vs.view_transform='Standard'; vs.look='None'; vs.exposure=-.9; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
for side,y,rz in(('w',-5.7,180),('e',55.7,0)):
    co.rotation_euler=(math.radians(90),0,math.radians(rz))
    for fl in(1,2,3,4): co.location=(4*F,y*F,(5.2+fl*RS)*F); sc.render.filepath=f'{OUT}/{side}{fl-1}.png'; bpy.ops.render.render(write_still=True); print('PANO',side,fl,flush=True)
for b,e in ES: b.inputs['Emission Strength'].default_value=min(e,1.2)
sc.world=None; sun.hide_render=True
for t,obs in TAGS.items():
    for o in obs:
        if o.type=='LIGHT' and t in KEEP and t!='sun': o.hide_render=False
sc.render.resolution_x=PW//2; sc.render.resolution_y=PW//4; sc.render.image_settings.color_mode='BW'; cy.samples=max(24,SP//2); sc.render.film_transparent=False; vs.exposure=0
for side,y,rz in(('w',-5.7,180),('e',55.7,0)):
    co.rotation_euler=(math.radians(90),0,math.radians(rz))
    for fl in(1,2,3,4): co.location=(4*F,y*F,(5.2+fl*RS)*F); sc.render.filepath=f'{OUT}/n{side}{fl-1}.png'; bpy.ops.render.render(write_still=True)
print('PANOS OK')
