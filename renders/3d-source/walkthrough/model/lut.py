# exact copy of Blender's display look (AgX Medium High Contrast) and white balance as tables
import bpy,sys,numpy as np,json
A=sys.argv[sys.argv.index('--')+1:]; OUT=A[0]; N=40
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; vs=sc.view_settings; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGB'; sc.render.image_settings.color_depth='16'
def show(a):
    h,w=a.shape[:2]; im=bpy.data.images.new('i',w,h,float_buffer=True,alpha=False); im.colorspace_settings.name='Linear Rec.709'; b=np.ones((h,w,4),'f4'); b[...,:3]=a; im.pixels.foreach_set(b.ravel()); im.update(); im.save_render(OUT+'/_l.png',scene=sc)
    r=bpy.data.images.load(OUT+'/_l.png',check_existing=False); r.colorspace_settings.name='Non-Color'; c=np.empty(h*w*4,'f4'); r.pixels.foreach_get(c); return c.reshape(h,w,4)[...,:3].astype('f8')
x=np.arange(N)/(N-1); v=.18*2**(x*16.5-10); g=np.stack(np.meshgrid(v,v,v,indexing='ij'),-1) # [r][g][b]
vs.view_transform='AgX'; vs.look='AgX - Medium High Contrast'
o=show(g.reshape(N,N*N,3)).reshape(N,N,N,3); o=o.transpose(2,1,0,3)      # texture order: z=b,y=g,x=r
np.clip(o*255+.5,0,255).astype('u1').tofile(OUT+'/lut.bin')
vs.view_transform='Standard'; vs.look='None'; lin=lambda s:np.where(s<=.04045,s/12.92,((s+.055)/1.055)**2.4)
WB=dict(living=5000,dining=4900,kitchen=5600,dress1=5200,dress2=4600,toilet1=4900,toilet2=5100,store=4800,stairs=5200,bedroom2=6000,master=6300,washing=5700,front=6900,rear=6700); R={}
vs.use_white_balance=True; vs.white_balance_tint=8
for k,t in WB.items():
    vs.white_balance_temperature=t; p=np.full((1,4,3),.3); 
    for i in range(3): p[0,i,i]+=.2
    q=lin(show(p))[0]; R[k]=((q[:3]-q[3])/.2).T.round(5).tolist()
json.dump(R,open(OUT+'/wb.json','w')); print('LUT',o[N-1,N-1,N-1],o[20,20,20],R['living'],R['master'])
