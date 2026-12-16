# packs the 4th floor (theatre and the open living area) into t_geo.bin / t_lmA.webp / t_lmB.webp / t_grid.bin / t_scr.webp / t_head.json
import bpy,sys,os,json,pickle,zlib,math,numpy as np
A=sys.argv[sys.argv.index('--')+1:]; BK,PK,OUT,SCR=A[:4]; os.makedirs(OUT,exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True)
Z=pickle.load(open(BK+'/geo.pkl','rb')); FIN,PAL,MATS,RECT,MV,RES=[Z[k] for k in('FIN','PAL','MATS','RECT','MV','RES')]; CH=pickle.load(open(BK+'/charts.pkl','rb'))
H0=json.load(open(PK+'/head.json')); HS=json.load(open(PK+'/s_head.json'))
LAY=('lamp','sky','west','east'); MX=12.0; GM=3.0; enc=lambda a:np.clip((np.clip(a,0,MX)/MX)**(1/GM)*255+.5,0,255).astype('u1'); lum=lambda a:a[...,0]*.2126+a[...,1]*.7152+a[...,2]*.0722
baked=np.array([not(PAL[m] is None or PAL[m]['es']>=1 or m in('mirror','glass2','cgl')) for m in MATS])
# ---- vertex light
VC={k:{l:np.zeros((len(g['pos']),3),'f4') for l in LAY} for k,g in FIN.items() if k[1]=='vc'}; got={k:np.zeros(len(FIN[k]['pos']),bool) for k in VC}
for l in LAY:
    for i in(0,1):                                                   # 1: inside the kitchen cupboards, baked with them open
        ref,a=pickle.load(open(f'{BK}/{l}_vc{i}.pkl','rb')); a=np.nan_to_num(a)
        for kk,vi,k in ref: VC[kk][l][vi]=a[k:k+len(vi)]; got[kk][vi]=True
def edges(g): e=np.concatenate([g['idx'][:,[0,1]],g['idx'][:,[1,2]],g['idx'][:,[2,0]]]); return np.concatenate([e,e[:,::-1]])
def lapl(e,c,it):
    n=len(c); w=np.bincount(e[:,0],minlength=n)[:,None]
    for _ in range(it): s=np.stack([np.bincount(e[:,0],c[e[:,1],q],n) for q in range(3)],1); c=np.where(w>0,c*.45+.55*s/np.maximum(w,1),c)
    return c
def fillv(e,C,ok,it=6):
    n=len(ok); ok=ok.copy()
    for _ in range(it):
        m=ok[e[:,1]]&~ok[e[:,0]]
        if not m.any(): break
        a,b=e[m,0],e[m,1]; w=np.bincount(a,minlength=n); q=w>0
        for l in LAY:
            for j in range(3): C[l][q,j]=(np.bincount(a,C[l][b,j],n)/np.maximum(w,1))[q]
        ok|=q
for k in VC:
    g=FIN[k]; e=edges(g)
    for l in LAY: c=np.clip(VC[k][l],0,MX); t=np.percentile(lum(c),99.7); VC[k][l]=c*np.minimum(1,max(t,1e-4)*1.5/np.maximum(lum(c),1e-9))[:,None]
    fillv(e,VC[k],((VC[k]['lamp']+VC[k]['sky']).sum(1)>.003)|~baked[g['aux'][:,0]])
    for l in LAY: VC[k][l]=lapl(e,VC[k][l],2)
# ---- lightmap
LM={}
for l in LAY:
    a=np.load(f'{BK}/{l}_lm0_dn.npy').astype('f4'); b=np.load(f'{BK}/{l}_lm1_dn.npy').astype('f4')
    for r,mv,ins,rm in CH:
        if ins: x,y,w,h,_=r; a[max(0,y-3):y+h+3,max(0,x-3):x+w+3]=b[max(0,y-3):y+h+3,max(0,x-3):x+w+3]
    LM[l]=np.maximum(a,0)
def basis(h,w,deg): X,Y=np.meshgrid(np.linspace(-1,1,w),np.linspace(-1,1,h)); return np.stack([X**i*Y**j for i in range(deg+1) for j in range(deg+1-i)],-1).reshape(h*w,-1)
def polyf(a,deg):
    h,w,_=a.shape; B=basis(h,w,deg); f=a.reshape(-1,3).astype('f8'); c=np.linalg.lstsq(B,f,rcond=None)[0]; p=(B@c).reshape(h,w,3); return np.clip(p,np.percentile(f,3,0),np.percentile(f,97,0)).astype('f4')
def putc(l,r,a):
    x,y,w,h,_=r; b=np.pad(a,((3,3),(3,3),(0,0)),mode='edge'); y0,x0=max(0,y-3),max(0,x-3); t=LM[l][y0:y+h+3,x0:x+w+3]; t[:]=b[y0-y+3:,x0-x+3:][:t.shape[0],:t.shape[1]]
for r,mv,ins,rm in CH:
    x,y,w,h,_=r
    for l in LAY:
        d=LM[l][y:y+h,x:x+w].copy()
        if 12<=w*h<700 and min(w,h)>=4: p=polyf(d,2); s=np.sqrt(((lum(d)-lum(p))**2).mean())/max(lum(d).mean(),1e-5); d=p if s<.25 else d*.5+p*.5
        putc(l,r,d)
mean={}
for rr in('theatre','living','kitchen','bed1'):
    acc={l:np.zeros(3) for l in LAY}; cnt=0
    for r,mv,ins,rm in CH:
        x,y,w,h,_=r
        if rm!=rr or ins or LM['lamp'][y:y+h,x:x+w].max()<.01: continue
        cnt+=w*h
        for l in LAY: acc[l]+=LM[l][y:y+h,x:x+w].reshape(-1,3).sum(0)
    mean[rr]={l:(acc[l]/max(cnt,1)).round(4).tolist() for l in LAY}
print('MEAN',mean)
for k,g in FIN.items():
    if k[1]!='vc': continue
    c=VC[k]; nb=~baked[g['aux'][:,0]]|~got[k]
    for l in LAY: c[l][nb]=mean[k[0]][l]
    q=(g['aux'][:,0]==(MATS.index('door') if 'door' in MATS else -1))&(g['pos'][:,2]<7.3)          # door frames were baked with the doors shut
    for l in LAY: c[l][q]=np.maximum(c[l][q],np.array(mean[k[0]][l])*.38)
# ---- palette: share the house and the ground floor entries, add only what is new
HI={}
for i,p in enumerate(H0['pal']): HI.setdefault(p['n'],i)
for i,p in enumerate(HS['pal']): HI.setdefault(p['n'],len(H0['pal'])+i)
B0=len(H0['pal'])+len(HS['pal']); mp=np.zeros(256,int); PALX=[]
for i in sorted({int(i) for g in FIN.values() for i in np.unique(g['aux'][g['idx'].ravel(),0])}):
    m=MATS[i]
    if m in HI: mp[i]=HI[m]; continue
    p=PAL[m]; e=dict(n=m); mp[i]=B0+len(PALX)
    if p: e.update(c=[round(q,4) for q in p['color']],r=round(p['rough'],3),m=round(p['metal'],3),e=[round(q*p['es'],3) for q in p['emit']] if p['es'] else [0,0,0],sh=p['sheen'],co=p['coat'],b=p['bump'],bs=p['bscale'])
    PALX.append(e)
print('palette',B0,'+',len(PALX),[q['n'] for q in PALX]); assert B0+len(PALX)<=256
for k,g in FIN.items(): g['aux'][:,0]=mp[g['aux'][:,0]]
# ---- walking map of the 4th floor: the house map with the theatre rooms and the open living area cleared, then the 4th floor drawn in
GX0,GY0,GS,GW,GH=H0['grid']; GW,GH=int(GW),int(GH); n=GW*GH; b=np.unpackbits(np.fromfile(PK+'/grid.bin','u1')); occ,tall,furn=[b[i*n:(i+1)*n].reshape(GH,GW).astype(bool) for i in range(3)]
ix=lambda v,o:int(round((v-o)/GS))
for x0,x1,y0,y1 in((-3.2,12.7,35.8,51.7),(-11.6,-3.2,35.8,52.1),(12.7,13.18,37.8,44.83),(13.18,20.08,37.43,44.83),(-11.6,13.1,.02,19.4),(-11.6,11.35,19.0,35.8)):
    for a in(occ,tall,furn): a[ix(y0,GY0):ix(y1,GY0),ix(x0,GX0):ix(x1,GX0)]=False
CAR={int(mp[MATS.index('tcar')])} if 'tcar' in MATS else set()                     # carpet is walked on, not furniture
def raster(tri,z0,z1,img):
    L=np.maximum(np.maximum(np.linalg.norm(tri[:,1]-tri[:,0],axis=1),np.linalg.norm(tri[:,2]-tri[:,0],axis=1)),np.linalg.norm(tri[:,2]-tri[:,1],axis=1)); k=np.clip(np.ceil(L/.07),1,700).astype(int)
    for kk in np.unique(k):
        t=tri[k==kk]; a,b_=np.meshgrid(np.arange(kk+1)/kk,np.arange(kk+1)/kk); m=a+b_<=1.0001; a=a[m];b_=b_[m]
        for s in range(0,len(t),max(1,int(2e6/len(a)))):
            q=t[s:s+max(1,int(2e6/len(a)))]; P=q[:,0,None]+(q[:,1]-q[:,0])[:,None]*a[None,:,None]+(q[:,2]-q[:,0])[:,None]*b_[None,:,None]; P=P.reshape(-1,3); P=P[(P[:,2]>z0)&(P[:,2]<z1)]
            x=((P[:,0]-GX0)/GS).astype(int); y=((P[:,1]-GY0)/GS).astype(int); o=(x>=0)&(x<GW)&(y>=0)&(y<GH); img[y[o],x[o]]=True
for k,g in FIN.items():
    if k[1]=='tr': continue
    t=g['pos'][g['idx']].astype('f8'); raster(t,.6,6,occ); raster(t,6,6.7,tall); c=~np.isin(g['aux'][g['idx'][:,0],0],list(CAR)); raster(t[c],.25,4.5,furn)
open(OUT+'/t_grid.bin','wb').write(zlib.compress(np.packbits(np.concatenate([occ.ravel(),tall.ravel(),furn.ravel()])).tobytes(),9))
# ---- geometry blob, same number format as the house
blob=bytearray(); P0=np.array(H0['P0']); PS=H0['PS']
def put(a):
    global blob; blob+=a.tobytes()
def planes(a,nb): a=a.astype('<u4'); return np.concatenate([((a>>(8*i))&255).astype('u1') for i in range(nb)])
zz=lambda d:np.where(d>=0,d*2,-d*2-1); GR=[]
for k in sorted(FIN):
    g=FIN[k]; idx=g['idx']
    if not len(idx): continue
    fl=idx.ravel(); u,f=np.unique(fl,return_index=True); order=u[np.argsort(f)]; m=np.zeros(len(g['pos']),int); m[order]=np.arange(len(order)); I=m[fl]
    p=np.round((g['pos'][order]-P0)/PS).astype('i8'); nr=np.round(g['nrm'][order]/np.maximum(np.linalg.norm(g['nrm'][order],axis=1,keepdims=True),1e-9)*127).astype('i8'); off=len(blob)
    put(planes(zz(np.diff(I,prepend=0)),3))
    for c in range(3): put(planes(zz(np.diff(p[:,c],prepend=0)),3))
    put((nr+128).astype('u1').T.copy()); put(g['aux'][order][:,:3].astype('u1').T.copy())
    if k[1]=='lm': put(planes(np.round(g['uv'][order]*65535).astype('i8').T.ravel(),2))
    if k[1]=='vc': c=VC[k]; put(enc(c['lamp'][order]).T.copy()); put(np.stack([enc(lum(c[l][order])) for l in('sky','west','east')],1).T.copy())
    GR.append([k[0],k[1],len(order),len(I),off])
open(OUT+'/t_geo.bin','wb').write(zlib.compress(bytes(blob),9)); print('blob',len(blob)>>10,'KB ->',os.path.getsize(OUT+'/t_geo.bin')>>10,'KB tris',sum(q[3] for q in GR)//3)
def save(a,name,q):
    h,w=a.shape[:2]; im=bpy.data.images.new(name,w,h,alpha=False); im.colorspace_settings.name='Non-Color'; b=np.ones((h,w,4),'f4'); b[...,:3]=a[...,:3].astype('f4')/255; im.pixels.foreach_set(b.ravel()); im.update(); im.filepath_raw=f'{OUT}/{name}.webp'; im.file_format='WEBP'; im.save(filepath=f'{OUT}/{name}.webp',quality=q); print(name,os.path.getsize(f'{OUT}/{name}.webp')//1024,'KB')
save(enc(LM['lamp']),'t_lmA',98); hf=lambda a:(a[::2,::2]+a[1::2,::2]+a[::2,1::2]+a[1::2,1::2])/4; save(np.stack([enc(lum(hf(LM[l]))) for l in('sky','west','east')],2),'t_lmB',98)
# picture on the screen: the house itself
im=bpy.data.images.load(SCR); im.scale(1024,576); im.filepath_raw=OUT+'/t_scr.webp'; im.file_format='WEBP'; im.save(filepath=OUT+'/t_scr.webp',quality=84); print('t_scr',os.path.getsize(OUT+'/t_scr.webp')//1024,'KB')
json.dump(dict(groups=GR,pal=PALX,base=B0,rect=dict(theatre=[-11.8,20.5,35.56,52.13]),mean=mean,res=RES,grid=H0['grid']),open(OUT+'/t_head.json','w'),default=lambda o:float(o) if hasattr(o,'item') else list(o)); print('head',os.path.getsize(OUT+'/t_head.json'),'B')
