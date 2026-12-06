# bakes every patterned material to a colour tile, plus one exact picture for each artwork / feature panel
import sys,os,math,json
D=os.path.dirname(os.path.abspath(__file__)); A=sys.argv[sys.argv.index('--')+1:]; OUT=A[0]; N=int(A[1]); W,SMP,WANT=800,4,[]; os.makedirs(OUT,exist_ok=True)
for f in('lib.py','lib2.py','shell.py','living.py','kitchen.py','bed1.py','bed2.py','wet.py','service.py','views.py'): exec(compile(open(D+'/'+f).read(),f,'exec'))
import numpy as np
bpy.context.view_layer.update()
ART=[]
for tg,obs in TAGS.items():
    if tg=='out': continue
    for o in obs:
        if o.type=='MESH' and o.data.materials and o.data.materials[0].name in('art','artbw','artbl','rmarble'):
            co=[v.co/F for v in o.data.vertices]; mn=[min(c[i] for c in co) for i in range(3)]; mx=[max(c[i] for c in co) for i in range(3)]; sz=[b-a for a,b in zip(mn,mx)]; print('ART',tg,o.name,o.data.materials[0].name,[round(s,2) for s in sz],[round(q/F,2) for q in o.matrix_world.translation],[round(math.degrees(a)) for a in o.matrix_world.to_euler()]); ART.append((o,tg,mn,mx,sz))
for o in [o for o in bpy.data.objects if o.type in('MESH','LIGHT')]: o.hide_render=True
sc.world=None; cy.use_adaptive_sampling=False; cy.use_denoising=False; cy.samples=8
for m in M.values():
    nt=m.node_tree; b=next((n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'),None)
    if b and b.inputs['Base Color'].is_linked:
        e=nt.nodes.new('ShaderNodeEmission'); nt.links.new(b.inputs['Base Color'].links[0].from_socket,e.inputs[0]); o=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'); nt.links.new(e.outputs[0],o.inputs[0])
L=[]
def bake(name,m,pts,loc=(0,0,0),rot=None,keep=None):
    me=bpy.data.meshes.new('p'); me.from_pydata(pts,[],[(0,1,2,3)]); uv=me.uv_layers.new(); [setattr(uv.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]; me.materials.append(M[m]); ob=bpy.data.objects.new('p',me); col.objects.link(ob); ob.location=loc
    if rot is not None: ob.rotation_euler=rot
    im=bpy.data.images.new(name,N,N,alpha=False,float_buffer=False); nt=M[m].node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=im; nt.nodes.active=t
    bpy.ops.object.select_all(action='DESELECT'); ob.select_set(True); bpy.context.view_layer.objects.active=ob; sc.render.bake.margin=0; bpy.ops.object.bake(type='EMIT'); im.filepath_raw=f'{OUT}/{name}.png'; im.file_format='PNG'; im.save(); nt.nodes.remove(t); ob.hide_render=True; bpy.data.objects.remove(ob); L.append(name)
def xy(m,s,i=0,j=0,plane='xy',name=None):
    a,b=i*s,j*s; P=[(a,b),(a+s,b),(a+s,b+s),(a,b+s)]; bake(name or m,m,[(u,v,0.01) if plane=='xy' else (u,.01,v) for u,v in P])
META={}
for m,s in(('floor',3.04),('onyx',4.0)):
    for j in(0,1):
        for i in(0,1): xy(m,s,i-1,j-1,name=f'{m}_{i+2*j}')
    META[m]=dict(layer=L.index(m+'_0'),big=1,size=s/F,grain='z')
for m,s,pl in(('marble',2.6,'xy'),('tbeige',3.0,'xy'),('whitem',2.6,'xy'),('blackm',2.4,'xy'),('tw',3.2,'xy'),('wgrey',3.2,'xy'),('pave',3.2,'xy'),('rug',2.2,'xy'),('wood',2.0,'xz'),('walnut',2.0,'xz'),('walnutd',2.0,'xz'),('walnuty',2.0,'yy')):
    ov=.25; N0=N; N=int(N0*(1+ov)); xy(m,s*(1+ov),plane='xy' if pl=='yy' else pl,name=m+'_w'); N=N0; L[-1]=m; K=int(N0*ov)
    im=bpy.data.images.load(f'{OUT}/{m}_w.png'); im.colorspace_settings.name='Non-Color'; W_=im.size[0]; a=np.empty(W_*W_*4,'f4'); im.pixels.foreach_get(a); a=a.reshape(W_,W_,4)
    t=np.arange(K)/K; t=t*t*(3-2*t)       # cross-fade the surplus strip onto the opposite side so the tile repeats without a seam
    b=a[:,:N0].copy(); b[:,:K]=a[:,:K]*t[None,:,None]+a[:,N0:N0+K]*(1-t)[None,:,None]
    c=b[:N0].copy(); c[:K]=b[:K]*t[:,None,None]+b[N0:N0+K]*(1-t)[:,None,None]
    o_=bpy.data.images.new('s'+m,N0,N0,alpha=False); o_.colorspace_settings.name='Non-Color'; o_.pixels.foreach_set(c.astype('f4').ravel()); o_.update(); o_.filepath_raw=f'{OUT}/{m}.png'; o_.file_format='PNG'; o_.save()
    META[m]=dict(layer=L.index(m),size=s/F,grain={'wood':'z','walnut':'z','walnutd':'z','walnuty':'y'}.get(m,''))
META['walnutx']=dict(META['walnut'],grain='x'); META['walnutyl']=dict(META['walnut'],grain='y')
PIC=[]
for k,(o,tg,mn,mx,sz) in enumerate(ART):
    ax=sz.index(min(sz)); u,v=[i for i in range(3) if i!=ax]
    if sz[u]*sz[v]<.5: continue
    def P(a,b):
        q=[0,0,0]; q[ax]=mx[ax]*F; q[u]=a*F; q[v]=b*F; return tuple(q)
    nm=f'pic{k}'; bake(nm,o.data.materials[0].name,[P(mn[u],mn[v]),P(mx[u],mn[v]),P(mx[u],mx[v]),P(mn[u],mx[v])],loc=o.matrix_world.translation,rot=o.matrix_world.to_euler())
    t=[q/F for q in o.matrix_world.translation]; PIC.append(dict(layer=L.index(nm),name=o.name,mat=o.data.materials[0].name,ax=ax,o=[mn[u]+t[u],mn[v]+t[v]],s=[sz[u],sz[v]],c=[t[i]+(mn[i]+mx[i])/2 for i in range(3)]))
json.dump(dict(layers=L,meta=META,pic=PIC),open(OUT+'/tex.json','w')); print(len(L),L)
