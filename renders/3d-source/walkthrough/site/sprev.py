import sys,os,math
D=os.path.dirname(os.path.abspath(__file__)); MD=D+'/../model'; A=sys.argv[sys.argv.index('--')+1:]; OUT=A[0]; W,SMP=1280,48; import bmesh
for f in('lib.py','lib2.py'): exec(compile(open(MD+'/'+f).read(),f,'exec'))
exec(compile(open(D+'/site.py').read(),'site.py','exec'))
v_=open(MD+'/views.py').read(); exec(v_[v_.index('w=bpy.data.worlds.new'):v_.index('# soft daylight')]); exec(v_[v_.index("sc.render.engine='CYCLES'"):v_.index('def setup')])
for o in TAGS['stairs_cp']+TAGS['stairs_cap']: o.hide_render=True
for o in list(TAGS['fac']):      # repeat the floor pieces
    for k in(-1,1,2): c=o.copy(); col.objects.link(c); c.location.z+=k*RS*F
nt=w.node_tree; DAYL=A[2]=='day'
if DAYL: sun.data.energy=5; sun.rotation_quaternion=Vector((-.45,.75,-.62)).to_track_quat('-Z','Y')
else: sun.hide_render=True; bg.inputs[0].links and nt.links.remove(bg.inputs[0].links[0]); bg.inputs[0].default_value=(.30,.42,.85,1); bg.inputs[1].default_value=.16
V_=dict(hero=((4.4,-96,34),(4.4,0,27),30),far=((-30,-330,105),(4,0,30),30),front=((4,-36,5),(4,0,8),20),park1=((10.6,-3.5,5.2),(-4,14,3),18),park2=((8,24,5.2),(-3,4,3),17),park3=((-8,52,5.2),(6,30,3.4),18),lob=((2,25,5.2),(12,24.3,5.4),18),terr=((30,-40,80),(4,8,60),30),yard=((16,-30,5),(17,0,6),22),nook=((17,24,5.2),(18,33,4),18),ramp=((-2,-30,5.4),(5,0,3.5),20),gate=((-5,-13,4.4),(2,1,4.6),18),ramp2=((19.5,-19,5.4),(9,-4,1.2),18),power=((9.6,16.5,5.6),(17,6,3.2),17),power2=((13.2,11.2,5.4),(18.5,9.5,4),13),park4=((10.5,2.6,5.4),(0,24,3.2),16),pass_=((-7.5,30,5.4),(-7.4,50,3.6),18),guest=((-2.3,31.6,5.3),(9,48,3.4),16),guest2=((10.8,39.0,5.4),(-2.5,50,3.6),15),guest3=((9.5,53.5,5.4),(1,34,3.4),16),gdress=((13.4,38.6,5.4),(18,43,4),13),gbath=((13.9,46.0,5.4),(18.4,53,3.6),13))
V_.update(d1=((-5,42,5),(-11,37,9.3),14),d2=((-5,42,5),(-11,49,9.3),14),drg=((-.3,36.4,5.3),(-9,48,3.6),14),drg2=((-10.4,50.9,5.3),(-1,38,3.8),14),room=((1.7,36.3,5.3),(11,47,3.4),14),room2=((11.9,50.9,5.3),(2,38,3.8),14),bath=((13.5,38.1,5.4),(18.5,46,3.6),12),wc=((13.6,47.5,5.4),(19,51.5,3.4),12),rear=((-9.5,57.6,5.4),(8,52,4),14),park5=((4.4,.6,5.4),(4.4,34,3.5),16),crysta=((16,-42,5),(3,-21,2),18),plan=((4.4,21,60),(4.4,21.01,0),0),util=((9.5,6.0,5.2),(17.6,14.6,3.6),17),ev=((-1.5,12.5,5.2),(-11,22.5,3.8),15))
for k in A[1].split(','):
    p,t,l_=V_[k]; c=bpy.data.cameras.new(k); c.lens=l_; c.clip_start=.02; c.clip_end=2000; ob=bpy.data.objects.new(k,c); col.objects.link(ob); ob.location=Vector(p)*F; ob.rotation_mode='QUATERNION'; ob.rotation_quaternion=(Vector(t)-Vector(p)).to_track_quat('-Z','Y'); sc.camera=ob;
    if k=='plan': c.type='ORTHO'; c.ortho_scale=76*F; c.clip_start=(60-8.7)*F; c.clip_start=52*F; ob.rotation_quaternion=(1,0,0,0); sc.render.resolution_x=640; sc.render.resolution_y=1400
    sc.view_settings.exposure=.2 if DAYL else 1.0; sc.render.filepath=f'{OUT}/s_{k}.png'; bpy.ops.render.render(write_still=True); print('R',k,flush=True)
