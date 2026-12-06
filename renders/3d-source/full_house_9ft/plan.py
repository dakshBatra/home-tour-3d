# full-floor cut-away views, built from exactly the same model. args: OUT W SMP
import sys,os,math
D=os.path.dirname(os.path.abspath(__file__)); A=sys.argv[sys.argv.index('--')+1:]
OUT,W,SMP,WANT=A[0],int(A[1]),int(A[2]),A[3].split(',')
WANT=['__none']; W0=A[3].split(',')
for f in('lib.py','lib2.py','shell.py','living.py','kitchen.py','bed1.py','bed2.py','wet.py','service.py','views.py'): exec(compile(open(D+'/'+f).read(),f,'exec'))
import bmesh
CUT=7.0*F; bpy.context.view_layer.update()
doors([],True); [pose(i_,.5) for i_,m_ in MV.items() if m_['label']=='Lift']; bpy.context.view_layer.update()
for o in TAGS['stairs_copies']:
    if o.get('lev')==-1 and o.type=='MESH': o.data=o.data.copy()
    elif o.get('lev')==1: o.hide_render=True
bpy.context.view_layer.update()
for t,obs in TAGS.items():
    for o in obs:
        if t in('out','ceil','sun','day','stairs_cap','stairs_cp') or o.get('up') or o.get('lev')==1: o.hide_render=True; continue
        if o.type=='LIGHT': o.hide_render=True; continue
        if o.type!='MESH': continue
        wi_=globals().get('wi_',0)+1; cz=CUT+(wi_%400)*.00008 if len(o.data.vertices)==8 else CUT
        mw=o.matrix_world; zs=[(mw@v.co).z for v in o.data.vertices]
        if not zs: continue
        if min(zs)>=CUT-.01 or o.name.startswith(('tray','lip','cove','dl','st_up','balc')): o.hide_render=True; continue
        if max(zs)<=cz: continue
        im=mw.inverted(); co=im@Vector((0,0,cz)); no=(mw.to_3x3().transposed()@Vector((0,0,1))).normalized()
        bm=bmesh.new(); bm.from_mesh(o.data); solid=len(o.data.vertices)==8
        r=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=co,plane_no=no,clear_outer=True)
        if solid:
            o.data.materials.append(M['cap']); es=[e for e in r['geom_cut'] if isinstance(e,bmesh.types.BMEdge)]; fr=bmesh.ops.edgenet_fill(bm,edges=es)
            for f_ in fr['faces']: f_.material_index=1 if o.name.startswith('wall') else 0
        bm.to_mesh(o.data); bm.free()
ROOM[0]='plan'
box('base',-400,400,-400,400,-.95,-.8,'base')
bg.inputs[1].default_value=1
for l_ in list(nt.links):
    if l_.to_node==bg and l_.to_socket==bg.inputs[0]: nt.links.remove(l_)
bg.inputs[0].default_value=(1,.97,.93,1); bg.inputs[1].default_value=.75
s=light('SUN',(0,0,60),3.2,(1,.94,.85)); s.data.angle=.09; s.rotation_mode='QUATERNION'; s.rotation_quaternion=Vector((.35,.45,-1)).to_track_quat('-Z','Y')
vs=sc.view_settings; vs.use_white_balance=False
def shot(name,cam,rx,ry,ex): sc.camera=cam; sc.render.resolution_x=rx; sc.render.resolution_y=ry; vs.exposure=ex; sc.render.filepath=f'{OUT}/{name}.png'; bpy.ops.render.render(write_still=True); print('DONE',name)
LAB=[]
def label(x,y,txt,sub_,sz=.95):
    for q,(t,s_,dy,m) in enumerate(((txt,sz,.0,'ink'),(sub_,sz*.62,-sz*.95,'ink'))):
        c=bpy.data.curves.new('t','FONT'); c.body=t; c.size=s_*F; c.align_x='CENTER'; c.align_y='CENTER'; o=bpy.data.objects.new('t',c); col.objects.link(o); c.materials.append(M[m]); o.rotation_euler=(0,0,R(ROT)); a=R(ROT); o.location=((x-dy*math.sin(a))*F,(y+dy*math.cos(a))*F,CUT+.42*F); LAB.append(o)
    w=max(len(txt)*sz*.33,len(sub_)*sz*.2)+.25; h=sz*1.04; b=box('plate',-w,w,-h,h,CUT/F+.3,CUT/F+.38,'plate',.03); a=R(ROT); b.rotation_euler=(0,0,a); b.location=((x+.38*sz*math.sin(a))*F,(y-.38*sz*math.cos(a))*F,b.location.z); LAB.append(b)
    for q_ in LAB: q_.visible_shadow=False
def ortho(name,x,y,sc_,rot): c=bpy.data.cameras.new(name); c.type='ORTHO'; c.ortho_scale=sc_*F; o=bpy.data.objects.new(name,c); col.objects.link(o); o.location=(x*F,y*F,60*F); o.rotation_euler=(0,0,R(rot)); return o
cx,cy_=(-12+20.87)/2,(-5.37+55.38)/2
def persp(name,pos,tg,lens): c=bpy.data.cameras.new(name); c.lens=lens; o=bpy.data.objects.new(name,c); col.objects.link(o); o.location=Vector(pos)*F; o.rotation_mode='QUATERNION'; o.rotation_quaternion=(Vector(tg)-Vector(pos)).to_track_quat('-Z','Y'); return o
H_=W*9//16
if 'persp' in W0:
    shot('full_floor_dollhouse_1',persp('p1',(-46,-22,58),(5.4,20.2,0),33.5),W,H_,.1)
    shot('full_floor_dollhouse_2',persp('p2',(62,66,60),(5.6,28.4,0),34.5),W,H_,.1)
if 'top' in W0:
    ROT=90
    tc_=ortho('top',cx,cy_,68,90); shot('full_floor_top',tc_,W,H_,.1)
    for a in((3.2,9.6,'MASTER BEDROOM',"13'-2\" x 19'-0\""),(-6,9.0,'KITCHEN',"11'-3\" x 13'-4\"  +  wet 6'-0\""),(6,25.2,'LIVING',"23'-0\" x 16'-0\""),(-3.2,27.2,'DINING','with living',.8),(1.4,45.0,'BEDROOM-2',"16'-0\" x 16'-0\""),(-6.6,40.5,'STORE',"8'-0\" x 10'-0\"",.75),(-6.2,49.6,'WASHING',"8'-0\" x 9'-0\"",.7),(16.0,3.2,'DRESS',"7'-0\" x 6'-10\"",.65),(16.2,10.6,'TOILET',"7'-0\" x 8'-0\"",.65),(15.6,41.0,'DRESS',"7'-0\" x 7'-6\"",.65),(16.0,49.2,'TOILET',"7'-0\" x 9'-6\"",.65),(16.2,29.5,'STAIRS',"8'-0\" x 14'-7\"",.7),(17.0,18.8,'LIFT',"6'-3\" x 5'-7\"",.65),(4.4,-2.6,'BALCONY','front (west)',.75),(3.0,53.6,'BALCONY','rear (east)',.65)): label(*a)
    c=bpy.data.curves.new('n','FONT'); c.body='N'; c.size=2*F; c.align_x='CENTER'; o=bpy.data.objects.new('n',c); col.objects.link(o); c.materials.append(M['ink']); o.rotation_euler=(0,0,R(90)); o.location=(-9.2*F,57.4*F,CUT)
    mesh('arr',[(-13.2,57.4,0),(-11.3,56.6,0),(-11.75,57.4,0),(-11.3,58.2,0)],[(0,1,2,3)],'ink').location=(0,0,CUT)
    shot('full_floor_top_labelled',tc_,W,H_,.1)
