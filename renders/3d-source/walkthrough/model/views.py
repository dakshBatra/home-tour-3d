# name: (pos, target, lens, rooms shown, sun, exposure)
V={
 'living_1':((10.7,23.6,5.1),(-1.5,31.3,3.6),17,'living kitchen',0,.1),
 'living_2':((-1.4,20.4,5.1),(7.2,33.5,3.4),17,'living stairs',0,.1),
 'living_3':((.5,34.6,5.2),(7.2,20.8,3.3),17,'living stairs',0,.1),
 'dining_1':((-.6,21.0,5.1),(-9.0,30.0,3.4),17,'living kitchen',0,.1),
 'dining_2':((-.8,34.2,5.1),(-9.4,23.0,3.3),17,'living kitchen',-1,.1),
 'dining_3':((-11.0,20.2,5.2),(-4.6,31.5,3.2),17,'living stairs',0,.1),
 'kitchen_1':((-6.2,20.6,5.1),(-6.5,5.0,3.9),17,'kitchen living',-1,.1),
 'kitchen_2':((-2.75,.6,5.2),(-8.8,12.5,3.7),17,'kitchen living',-1,.1),
 'kitchen_3':((-3.0,18.8,5.2),(-9.6,7.5,3.6),17,'kitchen living',-1,.1),
}
if os.path.exists(D+'/views2.py'): exec(open(D+'/views2.py').read())
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputWorld')
bg=nt.nodes.new('ShaderNodeBackground'); tc=nt.nodes.new('ShaderNodeTexCoord'); sep=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'],sep.inputs[0])
r=ramp(nt,sep.outputs[2],[(0,(.72,.82,.92)),(.5,(.16,.36,.72))]); cn=nt.nodes.new('ShaderNodeTexNoise'); cn.inputs['Scale'].default_value=2.6; cn.inputs['Detail'].default_value=9; cm=nt.nodes.new('ShaderNodeMapping'); cm.inputs['Scale'].default_value=(1,1,3.5); nt.links.new(tc.outputs['Generated'],cm.inputs[0]); nt.links.new(cm.outputs[0],cn.inputs['Vector']); cr=ramp(nt,cn.outputs[0],[(.50,(0,0,0)),(.72,(.8,.8,.8))]); cx=nt.nodes.new('ShaderNodeMix'); cx.data_type='RGBA'; nt.links.new(cr.outputs[0],cx.inputs[0]); ci=[q for q in cx.inputs if q.type=='RGBA']; nt.links.new(r.outputs[0],ci[0]); ci[1].default_value=(.92,.93,.95,1); nt.links.new([q for q in cx.outputs if q.type=='RGBA'][0],bg.inputs[0]); bg.inputs[1].default_value=3; nt.links.new(bg.outputs[0],o.inputs[0])
ROOM[0]='sun'; sun=light('SUN',(0,0,40),7,(1,.82,.60)); sun.data.angle=.012; sun.rotation_mode='QUATERNION'
# soft daylight portals just outside each glazed opening (power follows glass area)
ROOM[0]='day'; DAY={}
def day(room,x0,x1,y,z0,z1,s,e):
    p=light('AREA',((x0+x1)/2,y,(z0+z1)/2),e,(.95,.96,1),rot=(R(90)*(1 if s>0 else -1),0,0)); p.data.shape='RECTANGLE'; p.data.size=(x1-x0)*F; p.data.size_y=(z1-z0)*F; p.visible_camera=False; p.visible_glossy=False; DAY.setdefault(room,[]).append(p)
day('bed1',.3,10.1,-.62,.4,8,1,150); day('kitchen',-9.4,-2.6,-.6,3.5,7.5,1,110); day('dress1',15.1,18,-.6,3.1,7.4,1,45); day('bed2',-1,9.8,52.4,.4,8,-1,150); day('toilet2',14.7,16.7,55.6,5.1,7.5,-1,35)
sc.render.engine='CYCLES'; cy=sc.cycles; cy.samples=SMP; cy.use_denoising=True; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.015; cy.max_bounces=10; cy.sample_clamp_indirect=6; cy.transparent_max_bounces=24
try:
    pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='METAL'; pr.get_devices()
    for dv in pr.devices: dv.use=True
    cy.device='GPU'
except Exception as e: print('gpu',e)
sc.render.resolution_x=W; sc.render.resolution_y=W*9//16; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
def setup(k):
    pos,tg,lens,rooms,sn,ex=V[k]; rooms=rooms.split()
    for t,obs in TAGS.items():
        vis=t in('shell','ceil','out') or t in rooms
        for o_ in obs: o_.hide_render=not vis
    for rm,ls in DAY.items():
        for l in ls: l.hide_render=rm not in rooms
    sun.hide_render=False; d=Vector((-.38,1,-.46)) if sn<=0 else Vector((-.30,-1,-.42)); sun.rotation_quaternion=d.to_track_quat('-Z','Y')
    c=bpy.data.cameras.new(k); c.lens=lens; c.sensor_width=36; c.clip_start=.02; ob=bpy.data.objects.new(k,c); col.objects.link(ob); ob.location=Vector(pos)*F
    d=Vector(tg)-Vector(pos); sh=(tg[2]-pos[2])*.02; d.z=0; ob.rotation_mode='QUATERNION'; ob.rotation_quaternion=d.to_track_quat('-Z','Y'); c.shift_y=sh; sc.camera=ob; sc.view_settings.exposure=ex; vs=sc.view_settings; vs.use_white_balance=True; vs.white_balance_temperature=WB.get(k.split('_')[0],6500); vs.white_balance_tint=8
