import sys,os,math
D=os.path.dirname(os.path.abspath(__file__)); MD=D+'/../model'; A=sys.argv[sys.argv.index('--')+1:]
exec(open(MD+'/lib.py').read()); exec(open(MD+'/lib2.py').read()); import bmesh
exec(open(D+'/cars.py').read()); cmat()
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=next(n for n in nt.nodes if n.type=='BACKGROUND'); bg.inputs[0].default_value=(.75,.8,.9,1); bg.inputs[1].default_value=.7
box('g',-200,200,-200,200,-.2,0,'road')
def area(x,y,z,sx,sy,e): l=light('AREA',(x,y,z),e,(1,1,1)); l.data.shape='RECTANGLE'; l.data.size=sx*F; l.data.size_y=sy*F
for k in range(4): area(-24+16*k,0,14,3,24,900)
names=dict(xev=xev9e,xuv=xuv700,hy=hycross,cr=crysta); n=0
CS=[]
for i,k in enumerate(A[1].split(',')): c=names[k](); c.place(-24+i*16,-8,-90); CS.append(c); print(k,'tris',sum(sum(len(f)-2 for f in p[3]) for p in c.parts),flush=True)
sc.render.engine='CYCLES'; cy=sc.cycles; cy.samples=40; cy.use_denoising=True
pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='METAL'; pr.get_devices()
for d in pr.devices: d.use=True
cy.device='GPU'; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.2
def shot(nm,pos,tg,lens,w=1500,h=500):
    c=bpy.data.cameras.new(nm); c.lens=lens; ob=bpy.data.objects.new(nm,c); col.objects.link(ob); ob.location=Vector(pos)*F; ob.rotation_mode='QUATERNION'; ob.rotation_quaternion=(Vector(tg)-Vector(pos)).to_track_quat('-Z','Y'); sc.camera=ob; sc.render.resolution_x=w; sc.render.resolution_y=h; sc.render.filepath=f'{A[0]}/{nm}.png'; bpy.ops.render.render(write_still=True)
m=len(CS)
for k,c in zip(A[1].split(','),CS):
    d={}
    for q in c.parts: d[q[0]]=d.get(q[0],0)+sum(len(f)-2 for f in q[3])
    print(k,sorted(d.items(),key=lambda a:-a[1])[:14])
for i,k in enumerate(A[1].split(',')):
    x=-24+16*i
    for c in CS: pass
    for ob in list(bpy.data.objects):
        if ob.name.startswith('car_'): 
            v=ob.data.vertices[0].co[0]/F if ob.data.vertices else 0; ob.hide_render=abs(v-x)>7
    shot(k+'_f',(x-11,-17,4.6),(x-.2,-.8,2.3),38,900,560); shot(k+'_s',(x-30,0,3.4),(x,0,2.7),62,900,560); shot(k+'_r',(x+11.5,17,5.2),(x+.2,.6,2.4),38,900,560); shot(k+'_n',(x,-25,3.4),(x,-5,2.6),70,900,560)
