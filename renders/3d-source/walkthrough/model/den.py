# denoise a float lightmap with OIDN through the compositor
import bpy,sys,numpy as np
A=sys.argv[sys.argv.index('--')+1:]; OUT=A[0]
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
ng=bpy.data.node_groups.new('c','CompositorNodeTree'); sc.compositing_node_group=ng; ng.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor')
n=ng.nodes.new('CompositorNodeImage'); d=ng.nodes.new('CompositorNodeDenoise'); o=ng.nodes.new('NodeGroupOutput'); ng.links.new(n.outputs[0],d.inputs[0]); ng.links.new(d.outputs[0],o.inputs[0])
sc.render.engine='BLENDER_WORKBENCH'; cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
sc.render.image_settings.file_format='OPEN_EXR'; sc.render.image_settings.color_depth='32'; sc.view_settings.view_transform='Raw'
# texels buried under skirtings, mouldings and furniture feet bake pure black: fill them from their lit neighbours
VAL={}
for i in(0,1):
    try: q=sum(np.load(f'{OUT}/{l}_lm{i}.npy')[...,:3].astype('f4').sum(2) for l in('lamp','sky')); VAL[i]=q>.004
    except FileNotFoundError: pass
import pickle; CH=pickle.load(open(OUT+'/charts.pkl','rb'))
def g1(a,s_,ax):
    n=int(2.6*s_+1); k=np.exp(-.5*(np.arange(-n,n+1)/s_)**2).astype('f4'); p=[(0,0)]*a.ndim; p[ax]=(n,n); b=np.pad(a,p); o=np.zeros_like(a); L=a.shape[ax]; sl=[slice(None)]*a.ndim
    for i,q in enumerate(k): sl[ax]=slice(i,i+L); o+=q*b[tuple(sl)]
    return o
rng=np.random.default_rng(1)
def fillc(a,ok):
    """a: h,w,3 light of one chart, ok: lit texels. hidden texels get the smooth average of the lit ones near them"""
    if ok.all() or not ok.any(): return a
    L=a.sum(2); out=a.copy()
    near=g1(g1((~ok).astype('f4'),.8,0),.8,1)>.02           # texels that touch a hidden one can be half covered: judge them by their neighbours
    core=ok&~near; w2=core.astype('f4')
    if w2.any():
        m=g1(g1(L*w2,2.5,0),2.5,1)/np.maximum(g1(g1(w2,2.5,0),2.5,1),1e-6); bad=ok&near&(L<.45*m); ok=ok&~bad
    todo=~ok; hid=todo.copy(); v=ok.astype('f4'); sm=g1(g1(a*v[...,None],2.5,0),2.5,1)/np.maximum(g1(g1(v,2.5,0),2.5,1),1e-6)[...,None]
    rt=np.clip(a[ok]/np.maximum(sm[ok],1e-5),0,4); rt=rt[rng.integers(0,len(rt),int(hid.sum()))]; rt/=np.maximum(rt.mean(0),1e-5)   # same grain as the lit texels, so the denoiser treats both alike
    for s_ in(1.5,3,6,14):
        if not todo.any(): break
        w=g1(g1(v,s_,0),s_,1); q=todo&(w>.35); 
        if q.any(): n=g1(g1(a*v[...,None],s_,0),s_,1); out[q]=n[q]/w[q][:,None]; todo&=~q
    if todo.any(): w=g1(g1(v,9,0),9,1); n=g1(g1(a*v[...,None],9,0),9,1); q=todo&(w>1e-3); out[q]=n[q]/w[q][:,None]; todo&=~q; out[todo]=a[ok].mean(0)
    out[hid]*=rt; return out
def fill(a,ok,i):
    o=np.zeros_like(a); dn=np.zeros(a.shape[:2],bool)
    for r,mv,ins,rm in CH:
        x,y,w,h,_=r
        if bool(ins)!=bool(i) and i==1: continue
        c=fillc(a[y:y+h,x:x+w],ok[y:y+h,x:x+w]); b=np.pad(c,((3,3),(3,3),(0,0)),mode='symmetric' if min(w,h)>=3 else 'edge'); y0,x0=max(0,y-3),max(0,x-3); t=o[y0:y+h+3,x0:x+w+3]; t[:]=b[y0-y+3:,x0-x+3:][:t.shape[0],:t.shape[1]]; dn[y0:y+h+3,x0:x+w+3]=True
    for _ in range(6):
        for dy,dx in((0,1),(0,-1),(1,0),(-1,0)): n=~dn&np.roll(dn,(dy,dx),(0,1)); o[n]=np.roll(o,(dy,dx),(0,1))[n]; dn|=n
    return o
for f in A[1:]:
    a=np.load(f'{OUT}/{f}.npy').astype('f4'); R=a.shape[0]; a=np.nan_to_num(a); a[...,:3]=fill(np.clip(a[...,:3],0,12),VAL[int(f[-1])],int(f[-1])); a[...,3]=1
    im=bpy.data.images.new(f,R,R,float_buffer=True,alpha=True,is_data=True); im.colorspace_settings.name='Non-Color'; im.pixels.foreach_set(a.ravel()); im.update(); im.filepath_raw=f'{OUT}/{f}_in.exr'; im.file_format='OPEN_EXR'; im.save()
    i2=bpy.data.images.load(f'{OUT}/{f}_in.exr'); print('  default cs',i2.colorspace_settings.name); i2.colorspace_settings.name='Linear Rec.709'; chk=np.empty(R*R*4,'f4'); i2.pixels.foreach_get(chk); print('  reread mean',chk.reshape(-1,4)[:,:3].mean()); n.image=i2
    sc.render.resolution_x=sc.render.resolution_y=R; sc.render.resolution_percentage=100; sc.render.filepath=f'{OUT}/{f}_dn.exr'; bpy.ops.render.render(write_still=True)
    r=bpy.data.images.load(f'{OUT}/{f}_dn.exr'); r.colorspace_settings.name='Linear Rec.709'; b=np.empty(R*R*4,'f4'); r.pixels.foreach_get(b); b=b.reshape(R,R,4)[...,:3]
    print(f,'in',a[...,:3].mean(),'p',np.percentile(a[::4,::4,:3],[50,90]),np.percentile(b[::4,::4],[50,90]),'out',b.mean(),'diff',np.abs(a[...,:3]-b).mean()); np.save(f'{OUT}/{f}_dn.npy',b.astype('f2'))
    p=np.clip(b[::-1],0,4)/4; p=p**(1/2.4); s=p[::2,::2]; h=bpy.data.images.new('p',R//2,R//2); h.pixels.foreach_set(np.concatenate([s[::-1],np.ones(s.shape[:2]+(1,))],2).astype('f4').ravel()); h.filepath_raw=f'{OUT}/{f}_dn.png'; h.file_format='PNG'; h.save()
