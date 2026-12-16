import sys,os,math
D=os.path.dirname(os.path.abspath(__file__)); MD=D+'/../model'; A=sys.argv[sys.argv.index('--')+1:]; OUT=A[0]; W,SMP=1280,48; WANT=[]; import bmesh
exec(compile(open(D+'/tmodel.py').read(),'tmodel.py','exec')); D_=D; D=MD; exec(compile(open(MD+'/views.py').read(),'views.py','exec')); D=D_
V_=dict(a=((12.0,38.6,6.0),(-11,46,4.0),16),b=((-10.2,50.6,5.6),(12,40,3.0),15),c=((12.2,45.3,6.6),(-11,45.3,5.0),18),d=((7.0,39.2,5.3),(19,41.5,3.8),17),e=((-2.0,36.6,5.3),(10,48,3.0),15),f=((19.0,44.2,5.3),(12,38.5,3.8),14),g=((4.5,50.9,5.6),(-6,36,4),15),h=((10.6,45.3,5.0),(-11,45.3,5.0),20),
    i=((6.0,1.6,5.3),(1.5,40,3.6),16),j=((5.2,33.2,5.3),(4.5,4,3.0),16),k=((-8.6,6.5,5.3),(9,12,3.0),16),l=((9.0,49.5,6.0),(-3,22,3.2),16),m=((12.2,17.6,5.4),(-6,4,3.0),16))
sun.hide_render=True; bg.inputs[1].default_value=.15
for o in TAGS['stairs_cap']+TAGS['stairs_cp']: o.hide_render=True
for k in A[1].split(','):
    p,t,l_=V_[k]; c=bpy.data.cameras.new(k); c.lens=l_; c.clip_start=.02; ob=bpy.data.objects.new(k,c); col.objects.link(ob); ob.location=Vector(p)*F; ob.rotation_mode='QUATERNION'; ob.rotation_quaternion=(Vector(t)-Vector(p)).to_track_quat('-Z','Y'); sc.camera=ob; sc.view_settings.exposure=1.6; sc.render.filepath=f'{OUT}/t_{k}.png'; bpy.ops.render.render(write_still=True); print('R',k,flush=True)
