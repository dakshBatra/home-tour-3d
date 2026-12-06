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
bpy.context.view_layer.update()
# leaves must not come out on the other side of a wall
for rm_,(x0_,x1_,y0_,y1_) in dict(living=(-11.8,11.75,19.2,35.56),stairs=(11.75,20.3,22.0,37.19),fbal=(-12.6,20.85,-6.6,-.19),rbal=(-12.6,12.94,51.95,57.)).items():
    for o_ in TAGS.get(rm_,()):
        if o_.type=='MESH' and o_.data.materials and o_.data.materials[0] and o_.data.materials[0].name=='plant':
            m_=o_.matrix_world; i_=m_.inverted()
            for v_ in o_.data.vertices:
                p_=m_@v_.co/F if 0 else (m_@v_.co)*(1/F); q_=Vector((min(max(p_.x,x0_),x1_),min(max(p_.y,y0_),y1_),p_.z))
                if (q_-p_).length>1e-4: v_.co=i_@(q_*F)
# one leaf of the washing-area shelf plant hangs right in front of the washing_2 camera
import bmesh
for o_ in TAGS['wash']:
    if o_.type=='MESH' and o_.name.startswith('bloom'):
        b_=bmesh.new(); b_.from_mesh(o_.data); m_=o_.matrix_world; n0=len(b_.faces)
        bad=[f_ for f_ in b_.faces if ((m_@f_.calc_center_median())*(1/F)-Vector((-4.22,48.44,4.71))).length<.12]
        if bad: bmesh.ops.delete(b_,geom=bad,context='FACES'); b_.to_mesh(o_.data); print('LEAF',o_.name,n0,len(b_.faces))
        b_.free()
COP=[]
for o_ in list(TAGS['stairs'])+list(TAGS['stairs_cp']):
    for k_ in(-1,1):
        c=o_.copy(); col.objects.link(c); c.parent=None; c.matrix_world=Matrix.Translation((0,0,k_*RS*F))@o_.matrix_world; c['lev']=k_; COP.append(c)
TAGS['stairs_copies']=COP; MOB={}
for t_,obs in TAGS.items():
    if t_=='stairs_copies': continue
    for o_ in obs:
        if o_.get('mv'): MOB.setdefault(o_['mv'],[]).append((o_,o_.matrix_world.copy()))
ADJ={'Master bedroom door':('bed1','living'),'Main door':('living','stairs'),'Bedroom-2 door':('bed2','living'),'Store door':('store','bed2')}
def adj(m): return ADJ.get(m['label']) or {'toilet1':('toilet1','dress1'),'toilet2':('toilet2','dress2')}[m['room']]
def pose(id_,q):
    m=MV[id_]
    if m['t']=='hinge': p=Vector((*m['pivot'],0))*F; X_=Matrix.Translation(p)@Matrix.Rotation(math.radians(m['ang']*q),4,'Z')@Matrix.Translation(-p)
    elif m['t']=='slide': X_=Matrix.Translation((m['vec'][0]*q*F,m['vec'][1]*q*F,0))
    else: return
    for o_,b_ in MOB.get(id_,()): o_.matrix_world=X_@b_
def doors(rooms,allopen=False):
    for id_,m in MV.items():
        if m['kind']!='door' or m['label']=='Balcony door': continue
        if m['label']=='Shower door': pose(id_,.31); continue
        pose(id_,1 if allopen or all(a in rooms or (a=='living' and 'kitchen' in rooms) for a in adj(m)) else 0)
def setup(k):
    pos,tg,lens,rooms,sn,ex=V[k]; rooms=rooms.split()
    for t,obs in TAGS.items():
        vis=t in('shell','ceil','out') or t in rooms or (t in('stairs_copies','stairs_cap') and 'stairs' in rooms)
        for o_ in obs: o_.hide_render=not vis
    doors(rooms)
    for rm,ls in DAY.items():
        for l in ls: l.hide_render=rm not in rooms
    sun.hide_render=False; d=Vector((-.38,1,-.46)) if sn<=0 else Vector((-.30,-1,-.42)); sun.rotation_quaternion=d.to_track_quat('-Z','Y')
    c=bpy.data.cameras.new(k); c.lens=lens; c.sensor_width=36; c.clip_start=.02; ob=bpy.data.objects.new(k,c); col.objects.link(ob); ob.location=Vector(pos)*F
    d=Vector(tg)-Vector(pos); sh=(tg[2]-pos[2])*.02; d.z=0; ob.rotation_mode='QUATERNION'; ob.rotation_quaternion=d.to_track_quat('-Z','Y'); c.shift_y=sh; sc.camera=ob; sc.view_settings.exposure=ex; vs=sc.view_settings; vs.use_white_balance=True; vs.white_balance_temperature=WB.get(k.split('_')[0],6500); vs.white_balance_tint=8

import time
if 'save' in WANT: bpy.ops.wm.save_as_mainfile(filepath=OUT+'/house.blend')
names=list(V) if 'all' in WANT else [k for k in V if any(k.startswith(x) for x in WANT)]
for k in names:
    if 'skip' in WANT and os.path.exists(f'{OUT}/{k}.png'): continue
    t0=time.time(); setup(k); sc.render.filepath=f'{OUT}/{k}.png'; bpy.ops.render.render(write_still=True); print('DONE',k,round(time.time()-t0))
