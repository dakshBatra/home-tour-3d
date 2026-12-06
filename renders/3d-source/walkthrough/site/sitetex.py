# colour tiles for paving, stone, asphalt and grass (made from noise, no pictures used)
import bpy,sys,numpy as np
A=sys.argv[sys.argv.index('--')+1:]; OUT=A[0]; N=1024; rg=np.random.default_rng(7)
def ns(f,s=0):      # tiling value noise with f cells
    g=np.random.default_rng(s+f).random((f,f)); u=np.arange(N)*f/N; i=u.astype(int); t=u-i; t=t*t*(3-2*t); a=g[i%f][:,i%f]; b=g[i%f][:,(i+1)%f]; c=g[(i+1)%f][:,i%f]; d=g[(i+1)%f][:,(i+1)%f]; return (a*(1-t)+b*t)*(1-t[:,None])+(c*(1-t)+d*t)*t[:,None]
fb=lambda fs,s=0:sum(ns(f,s)*w for f,w in fs)/sum(w for _,w in fs)
Y,X=np.mgrid[0:N,0:N]/N
def out(nm,c): return np.clip(c,0,1)
def col(v,stops):
    p=[s[0] for s in stops]; return np.stack([np.interp(v,p,[s[1][k] for s in stops]) for k in range(3)],2)
# 2 x 2 ft anti-skid tiles (picture is 4 ft)
v=fb(((8,1),(16,.8),(64,.6),(256,.9),(512,.8))); c=col(v,[(.3,(.31,.29,.265)),(.5,(.38,.357,.325)),(.7,(.45,.425,.39))]); tone=np.array([[1,.965],[.975,1.02]])[(Y*2).astype(int),(X*2).astype(int)]; c*=tone[...,None]; sp=rg.random((N,N)); c[sp>.985]*=.72; c[sp<.012]*=1.25
gx=np.minimum((X*2)%1,1-(X*2)%1)*2; gy=np.minimum((Y*2)%1,1-(Y*2)%1)*2; g=np.minimum(gx,gy); c*=(np.clip((g-.008)/.004,0,1)*.62+.38)[...,None]; T0=c
# stacked stone
H=16; r=(Y*H).astype(int); off=rg.random(H)*1; wd=rg.integers(2,5,H); u=(X*wd[r]+off[r]); b=np.floor(u).astype(int)%wd[r]; t=rg.random((H,8))[r,b]; v=fb(((16,1),(64,.8),(128,.8),(256,.6)),3); k=t*.55+v*.75; c=col(k,[(.25,(.13,.105,.085)),(.6,(.27,.222,.175)),(.95,(.46,.395,.32))]); e=np.minimum((Y*H)%1,1-(Y*H)%1)/H; f=np.minimum(u%1,1-u%1)/wd[r]; d=np.minimum(e,f); c*=(np.clip((d-.0016)/.004,0,1)*.75+.25)[...,None]; lit=np.clip(1.12-((Y*H)%1)*.0+((Y*H)%1-.5)*.25,.8,1.3); T1=c*lit[...,None]
# asphalt
v=fb(((8,1.2),(32,.6),(256,.8),(512,1.4)),5); c=col(v,[(.25,(.036,.037,.039)),(.5,(.060,.061,.064)),(.75,(.098,.098,.098))]); s=rg.random((N,N)); c[s>.975]*=1.7; T2=c
# grass
v=fb(((8,1),(32,.8),(128,1),(256,1.2),(512,1.2)),9); c=col(v,[(.25,(.020,.045,.010)),(.5,(.048,.092,.024)),(.75,(.100,.155,.045))]); T3=c
sr=lambda a:np.where(a<=.0031308,a*12.92,1.055*np.clip(a,1e-6,1)**(1/2.4)-.055)
a=np.concatenate([np.clip(sr(np.clip(q,0,1)),0,1) for q in(T0,T1,T2,T3)],0); h,w=a.shape[:2]; im=bpy.data.images.new('t',w,h,alpha=False); im.colorspace_settings.name='Non-Color'; q=np.ones((h,w,4),'f4'); q[...,:3]=a; im.pixels.foreach_set(q.ravel()); im.update(); im.filepath_raw=OUT+'/tile5.webp'; im.file_format='WEBP'; im.save(filepath=OUT+'/tile5.webp',quality=86); im.file_format='PNG'; im.filepath_raw=OUT+'/../shots/tile5.png'; im.save(); import os; print('tile5',os.path.getsize(OUT+'/tile5.webp')//1024,'KB')
