# packs the site (street, yard, stilt parking, cars, facade bands, terrace) into s_*.bin / s_*.webp / s_head.json
import bpy,sys,os,json,pickle,zlib,math,numpy as np
A=sys.argv[sys.argv.index('--')+1:]; BK,OUT,PK=A[:3]; os.makedirs(OUT,exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True)
Z=pickle.load(open(BK+'/geo.pkl','rb')); FIN,PAL,MATS,ROOMS,RECT,MV,RES,RS=[Z[k] for k in('FIN','PAL','MATS','ROOMS','RECT','MV','RES','RS')]; CH=pickle.load(open(BK+'/charts.pkl','rb')); H0=json.load(open(PK+'/head.json'))
LAY=('lamp','sky','west','east'); MX=12.0; GM=3.0; enc=lambda a:np.clip((np.clip(a,0,MX)/MX)**(1/GM)*255+.5,0,255).astype('u1'); lum=lambda a:a[...,0]*.2126+a[...,1]*.7152+a[...,2]*.0722
baked=np.array([not(PAL[m] is None or PAL[m]['es']>=1 or m in('mirror','glass2','cgl')) for m in MATS])
# ---- vertex light
VC={k:{l:np.zeros((len(g['pos']),3),'f4') for l in LAY} for k,g in FIN.items() if k[1] in('vc','vd')}; got={k:np.zeros(len(FIN[k]['pos']),bool) for k in VC}
for l in LAY:
    for kd,i in(('vc',0),('vd',0),('vc',1)):
        if not os.path.exists(f'{BK}/{l}_{kd}{i}.pkl'): continue
        ref,a=pickle.load(open(f'{BK}/{l}_{kd}{i}.pkl','rb')); a=np.nan_to_num(a)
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
    g=FIN[k]; e=edges(g); car=k[0]=='cars'
    for l in LAY:
        c=np.clip(VC[k][l],0,MX); t=np.percentile(lum(c),99.7) if not car else np.percentile(lum(c),99.5); VC[k][l]=c*np.minimum(1,max(t,1e-4)*1.5/np.maximum(lum(c),1e-9))[:,None]
    fillv(e,VC[k],((VC[k]['lamp']+VC[k]['sky']).sum(1)>.002)|~baked[g['aux'][:,0]])
    for l in LAY: VC[k][l]=lapl(e,VC[k][l],4 if car else 2)
# ---- lightmaps: denoised picture, small patches replaced by smooth fits, edges padded
LM={l:np.maximum(np.load(f'{BK}/{l}_lm0_dn.npy').astype('f4'),0) for l in LAY}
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
# ---- mean light per area
acc={r:{l:np.zeros(3) for l in LAY} for r in ROOMS}; cnt={r:0 for r in ROOMS}
for r,mv,ins,rm in CH:
    if mv or rm not in acc: continue
    x,y,w,h,_=r
    if LM['lamp'][y:y+h,x:x+w].max()+LM['sky'][y:y+h,x:x+w].max()<.01: continue
    cnt[rm]+=w*h
    for l in LAY: acc[rm][l]+=LM[l][y:y+h,x:x+w].reshape(-1,3).sum(0)
for rm in ROOMS:
    if cnt[rm]<50:
        for k in VC:
            if k[0]==rm: cnt[rm]+=len(VC[k]['lamp']); [acc[rm].__setitem__(l,acc[rm][l]+VC[k][l].sum(0)) for l in LAY]
mean={r:{l:(acc[r][l]/max(cnt[r],1)).round(4).tolist() for l in LAY} for r in ROOMS}; mean['cars']=mean['gpark']
for r in ROOMS: print('MEAN',r,{l:[round(float(q),3) for q in mean[r][l]] for l in LAY})
rof=lambda k:MV[k]['room'] if k in MV else k
for k in VC:
    nb=~baked[FIN[k]['aux'][:,0]]|~got[k]
    for l in LAY: VC[k][l][nb]=mean[rof(k[0])][l]
    if k[0] in MV:      # gates are lit the same on both sides
        for l in LAY: m=VC[k][l].mean(0); VC[k][l]=VC[k][l]*.4+m*.6
# ---- palette (only what is used), numbers continue after the house palette
T0={p['n']:p for p in H0['pal'] if p.get('t') is not None}; HI={p['n']:i for i,p in enumerate(H0['pal'])}; NEW=dict(gtile=(20,.25),stonec=(21,.25),asph=(22,.125),grasst=(23,.1)); used=sorted({int(i) for g in FIN.values() for i in np.unique(g['aux'][g['idx'].ravel(),0])}); B0=len(H0['pal']); mp=np.zeros(256,int); PALX=[]
for i in used:
    m=MATS[i]; p=PAL[m]; e=dict(n=m)
    if m in HI and m not in NEW: mp[i]=HI[m]; continue      # same material as in the house: share its entry
    mp[i]=B0+len(PALX)
    if p: e.update(c=[round(q,4) for q in p['color']],r=round(p['rough'],3),m=round(p['metal'],3),e=[round(q*p['es'],3) for q in p['emit']] if p['es'] else [0,0,0],sh=p['sheen'],co=p['coat'],b=p['bump'],bs=p['bscale'])
    if m in NEW: e.update(t=NEW[m][0],s=NEW[m][1],g='',big=0,b=0)
    elif m in T0: e.update({q:T0[m][q] for q in('t','s','g','big') if q in T0[m]})
    PALX.append(e)
print('palette',B0,'+',len(PALX)); assert B0+len(PALX)<=256
gt={MATS.index(m) for m in('gtile',) if m in MATS}
for k,g in FIN.items(): q=np.isin(g['aux'][:,0],list(gt)); g['aux'][q,1:3]=0; g['aux'][:,0]=mp[g['aux'][:,0]]
# ---- walking map of the ground floor
GX0,GY0,GS,GW,GH=-40.,-50.,.1,900,1120; occ=np.zeros((GH,GW),bool); tall=occ.copy(); furn=occ.copy(); REAL=os.environ.get('STREET')!='invented' and os.path.exists(os.path.dirname(os.path.abspath(__file__))+'/real_street.json')
GZ=(lambda y:np.where(y>-.37,0,np.where(y>-9.62,(y+.37)*.6/9.25,np.where(y>-10.37,-.6,np.where(y>-16.0,-.6+(y+10.37)*.72/5.63,np.where(y>-17.2,-1.32-(-16-y)*.38/1.2,np.where(y>-36.4,-1.7,-1.55))))))) if REAL else \
   (lambda y:np.where(y>-.37,0,np.where(y>-9.62,(y+.37)*.6/9.25,np.where(y>-10.37,-.6,np.where(y>-16.0,-.6+(y+10.37)*.72/5.63,np.where(y>-21.4,-1.32,np.where(y>-47.6,-1.7,-1.34)))))))
def raster(tri,z0,z1,img):
    n=np.maximum(np.maximum(np.linalg.norm(tri[:,1]-tri[:,0],axis=1),np.linalg.norm(tri[:,2]-tri[:,0],axis=1)),np.linalg.norm(tri[:,2]-tri[:,1],axis=1)); k=np.clip(np.ceil(n/.07),1,900).astype(int)
    for kk in np.unique(k):
        t=tri[k==kk]; a,b=np.meshgrid(np.arange(kk+1)/kk,np.arange(kk+1)/kk); m=a+b<=1.0001; a=a[m];b=b[m]
        for s in range(0,len(t),max(1,int(2e6/len(a)))):
            q=t[s:s+max(1,int(2e6/len(a)))]; P=q[:,0,None]+(q[:,1]-q[:,0])[:,None]*a[None,:,None]+(q[:,2]-q[:,0])[:,None]*b[None,:,None]; P=P.reshape(-1,3); z=P[:,2]-GZ(P[:,1]); P=P[(z>z0)&(z<z1)]; x=((P[:,0]-GX0)/GS).astype(int); y=((P[:,1]-GY0)/GS).astype(int); o=(x>=0)&(x<GW)&(y>=0)&(y<GH); img[y[o],x[o]]=True
for k,g in FIN.items():
    if k[0] in MV or k[0] in('far','row','fac','terr') or not len(g['idx']): continue
    t=g['pos'][g['idx']].astype('f8'); lo,hi=t.min(1),t.max(1); q=(hi[:,0]>GX0)&(lo[:,0]<GX0+GW*GS)&(hi[:,1]>GY0)&(lo[:,1]<GY0+GH*GS)&(lo[:,2]<8); t=t[q]; raster(t,.6,6,occ); raster(t,6,6.7,tall); raster(t,.25,4.5,furn)
b=np.unpackbits(np.fromfile(PK+'/grid.bin','u1')); x0,y0,s_,w0,h0=H0['grid']; o1,t1,f1=[b[i*w0*h0:(i+1)*w0*h0].reshape(h0,w0).astype(bool) for i in range(3)]
X0,X1,Y0,Y1=11.7,20.7,15.5,37.3       # lift and stair hall are the same as upstairs
ix=lambda v,o:int(round((v-o)/GS)); A_=np.s_[ix(Y0,GY0):ix(Y1,GY0),ix(X0,GX0):ix(X1,GX0)]; B_=np.s_[ix(Y0,y0):ix(Y1,y0),ix(X0,x0):ix(X1,x0)]
occ[A_]|=o1[B_]; tall[A_]|=t1[B_]
# keep walkers in our street (the houses across the road are only looked at), and inside the map
occ[:ix(-42.6 if REAL else -49.6,GY0)]=True; occ[:,:4]=True; occ[:,-4:]=True; occ[-4:]=True
open(OUT+'/s_grid.bin','wb').write(zlib.compress(np.packbits(np.concatenate([occ.ravel(),tall.ravel(),furn.ravel()])).tobytes(),9)); print('grid',os.path.getsize(OUT+'/s_grid.bin')//1024,'KB')
im=np.stack([occ,furn,tall],2).astype('f4')[::2,::2]; q=bpy.data.images.new('g',im.shape[1],im.shape[0]); q.pixels.foreach_set(np.concatenate([im,np.ones(im.shape[:2]+(1,))],2).astype('f4').ravel()); q.filepath_raw=BK+'/grid.png'; q.file_format='PNG'; q.save()
# ---- geometry blob
blob=bytearray(); P0=np.array([-1520.,-1520.,-25.])
def put(a):
    global blob; blob+=a.tobytes()
def planes(a,nb): a=a.astype('<u4'); return np.concatenate([((a>>(8*i))&255).astype('u1') for i in range(nb)])
zz=lambda d:np.where(d>=0,d*2,-d*2-1); GR=[]
# houses across the park sit behind the camera of the opening shot: own meshes, so they can be left out there
for rm,kd in(('row','lm'),('row','vc'),('far','vc'),('far','vd')):
    g=FIN.get((rm,kd))
    if g is None: continue
    w=g['pos'][g['idx']][:,:,1].max(1)<-111.9; h=g['pos'][g['idx']][:,:,2].max(1)>-.5; q=w&h; FIN[(rm,kd+'!')]=dict(g,idx=g['idx'][q]); g['idx']=g['idx'][~q]; print('west part',rm,kd,q.sum())
    if kd!='lm': VC[(rm,kd+'!')]=VC[(rm,kd)]
for k in sorted(FIN,key=lambda k:(k[0] in MV,ROOMS.index(k[0]) if k[0] in ROOMS else 0,k)):
    g=FIN[k]; idx=g['idx']; rm=rof(k[0]); W_=k[1][-1]=='!'; kd=k[1].rstrip('!')
    if not len(idx): continue
    PS=dict(far=.05,row=.02,park=.01).get(rm,.002); fl=idx.ravel(); u,f=np.unique(fl,return_index=True); order=u[np.argsort(f)]; m=np.zeros(len(g['pos']),int); m[order]=np.arange(len(order)); I=m[fl]; pos=g['pos'][order].astype('f8')
    if rm=='fac': pos=pos-[0,0,2*RS]
    p=np.round((pos-P0)/PS).astype('i8'); n=np.round(g['nrm'][order]/np.maximum(np.linalg.norm(g['nrm'][order],axis=1,keepdims=True),1e-9)*127).astype('i8'); off=len(blob); put(planes(zz(np.diff(I,prepend=0)),3))
    for c in range(3): put(planes(zz(np.diff(p[:,c],prepend=0)),3))
    put((n+128).astype('u1').T.copy()); put(g['aux'][order][:,:3].astype('u1').T.copy())
    if kd=='lm': put(planes(np.round(g['uv'][order]*65535).astype('i8').T.ravel(),2))
    if kd in('vc','vd'): c=VC[k]; put(enc(c['lamp'][order]).T.copy()); put(np.stack([enc(lum(c[l][order])) for l in('sky','west','east')],1).T.copy())
    GR.append([('s_' if k[0] in MV else '')+k[0],kd,len(order),len(I),off,PS]+([1] if W_ else []))
open(OUT+'/s_geo.bin','wb').write(zlib.compress(bytes(blob),9)); print('blob',len(blob)>>10,'KB ->',os.path.getsize(OUT+'/s_geo.bin')>>10,'KB','tris',sum(q[3] for q in GR)//3)
def save(a,name,q):
    h,w=a.shape[:2]; im=bpy.data.images.new(name,w,h,alpha=False); im.colorspace_settings.name='Non-Color'; b=np.ones((h,w,4),'f4'); b[...,:3]=a[...,:3].astype('f4')/255; im.pixels.foreach_set(b.ravel()); im.update(); im.filepath_raw=f'{OUT}/{name}.webp'; im.file_format='WEBP'; im.save(filepath=f'{OUT}/{name}.webp',quality=q); print(name,os.path.getsize(f'{OUT}/{name}.webp')//1024,'KB')
save(enc(LM['lamp']),'s_lmA',98); hf=lambda a:(a[::2,::2]+a[1::2,::2]+a[::2,1::2]+a[1::2,1::2])/4; save(np.stack([enc(lum(hf(LM[l]))) for l in('sky','west','east')],2),'s_lmB',98)
json.dump(dict(groups=GR,pal=PALX,rooms=ROOMS,rect=RECT,mean=mean,nt=24,P0=P0.tolist(),grid=[GX0,GY0,GS,GW,GH],street=dict(real=1,turn=round(json.load(open(os.path.dirname(os.path.abspath(__file__))+'/real_street.json'))['bearing'],1)) if REAL else None,mv={'s_'+k:v for k,v in MV.items() if any(q[0]=='s_'+k for q in GR)}),open(OUT+'/s_head.json','w'),default=lambda o:float(o) if hasattr(o,'item') else list(o)); print('head',os.path.getsize(OUT+'/s_head.json')//1024,'KB'); print('MV',{k:{a:b for a,b in v.items()} for k,v in MV.items()})
