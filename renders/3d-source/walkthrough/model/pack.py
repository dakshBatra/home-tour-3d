# turns the baked data into the compact files that get embedded in index.html
import bpy,sys,os,json,pickle,zlib,math,numpy as np
A=sys.argv[sys.argv.index('--')+1:]; BK,TX,PN,LT,OUT=A[:5]; os.makedirs(OUT,exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
Z=pickle.load(open(BK+'/geo.pkl','rb')); FIN,PAL,MATS,ROOMS,RECT,MV,MIR,V,RES,RS=[Z[k] for k in('FIN','PAL','MATS','ROOMS','RECT','MV','MIR','V','RES','RS')]; CH=pickle.load(open(BK+'/charts.pkl','rb')); TJ=json.load(open(TX+'/tex.json'))
LAY=('lamp','sky','west','east'); MX=12.0; GM=3.0
enc=lambda a:np.clip((np.clip(a,0,MX)/MX)**(1/GM)*255+.5,0,255).astype('u1')
lum=lambda a:a[...,0]*.2126+a[...,1]*.7152+a[...,2]*.0722
# ---------------- vertex light
VC={k:{l:np.zeros((len(g['pos']),3),'f4') for l in LAY} for k,g in FIN.items() if k[1]=='vc'}; got={k:np.zeros(len(FIN[k]['pos']),bool) for k in VC}
for l in LAY:
    for i in(0,1):
        ref,a=pickle.load(open(f'{BK}/{l}_vc{i}.pkl','rb')); a=np.nan_to_num(a)
        for kk,vi,k in ref: VC[kk][l][vi]=a[k:k+len(vi)]; got[kk][vi]=True
# leaves must not come out on the other side of a wall: anything past the middle of the wall is pressed into it
for k,g in FIN.items():
    if k[1]!='vc' or k[0] in MV or k[0] not in RECT: continue
    q=np.isin(g['aux'][:,0],[MATS.index(m) for m in('plant','leaf','leaf2','leafp','petal','twig','bloss')]); x0,x1,y0,y1=RECT[k[0]][:4]
    if k[0]=='fbal': x0,x1,y0=-12.6,20.85,-6.6
    if k[0]=='rbal': x0,y1=-12.6,57.
    p=g['pos']; n0=((p[q,0]<x0)|(p[q,0]>x1)|(p[q,1]<y0)|(p[q,1]>y1)).sum(); p[q,0]=np.clip(p[q,0],x0,x1); p[q,1]=np.clip(p[q,1],y0,y1)
    if n0: print('leaves pressed into the wall',k[0],n0)
ALLR=ROOMS; room_of=lambda k:MV[k]['room'] if k in MV else ('stairs' if k=='stairs_cp' else k)
baked=np.array([not(PAL[m] is None or PAL[m]['es']>=1 or m=='mirror' or m in('glass2','cgl')) for m in MATS])
def lapl(g,c,it):
    e=np.concatenate([g['idx'][:,[0,1]],g['idx'][:,[1,2]],g['idx'][:,[2,0]]]); e=np.concatenate([e,e[:,::-1]]); n=len(c)
    for _ in range(it):
        s=np.stack([np.bincount(e[:,0],c[e[:,1],q],n) for q in range(3)],1); w=np.bincount(e[:,0],minlength=n)[:,None]; c=c*.45+.55*s/np.maximum(w,1) if 1 else c
    return c
def fillv(g,C,ok,it=4):
    e=np.concatenate([g['idx'][:,[0,1]],g['idx'][:,[1,2]],g['idx'][:,[2,0]]]); e=np.concatenate([e,e[:,::-1]]); n=len(ok); ok=ok.copy()
    for _ in range(it):
        m=ok[e[:,1]]&~ok[e[:,0]]
        if not m.any(): break
        a,b=e[m,0],e[m,1]; w=np.bincount(a,minlength=n); q=w>0
        for l in LAY:
            for j in range(3): C[l][q,j]=(np.bincount(a,C[l][b,j],n)/np.maximum(w,1))[q]
        ok|=q
mean={}
for k,g in FIN.items():
    if k[1]!='vc' or k[0]=='stairs_cp': continue
    for l in LAY: VC[k][l]=np.clip(VC[k][l],0,MX)
    fillv(g,VC[k],((VC[k]['lamp']+VC[k]['sky']).sum(1)>.004)|~baked[g['aux'][:,0]])
    for l in LAY: VC[k][l]=lapl(g,VC[k][l],2)
LM={}
for l in LAY:
    a=np.load(f'{BK}/{l}_lm0_dn.npy').astype('f4'); b=np.load(f'{BK}/{l}_lm1_dn.npy').astype('f4')
    for r,mv,ins,rm in CH:
        if ins: x,y,w,h,_=r; a[max(0,y-3):y+h+3,max(0,x-3):x+w+3]=b[max(0,y-3):y+h+3,max(0,x-3):x+w+3]
    LM[l]=np.maximum(a,0)
# ---------------- smooth the small patches: noise there shows up as smudges
RAW={l:(np.load(f'{BK}/{l}_lm0.npy').astype('f4')[...,:3],np.load(f'{BK}/{l}_lm1.npy').astype('f4')[...,:3]) for l in LAY}
LIT=[(RAW['lamp'][i]+RAW['sky'][i]).sum(2)>.004 for i in(0,1)]
cid=np.full((RES,RES),-1,'i4')
for i,(r,mv,ins,rm) in enumerate(CH): x,y,w,h,_=r; cid[y:y+h,x:x+w]=i
CN=[None]*len(CH); CM=[None]*len(CH); CP=[None]*len(CH)
for k,g in FIN.items():
    if k[1]!='lm': continue
    u=g['uv'][g['idx']].mean(1)*RES; c=cid[np.clip(u[:,1].astype(int),0,RES-1),np.clip(u[:,0].astype(int),0,RES-1)]; o=np.argsort(c,kind='stable'); c=c[o]; st=np.flatnonzero(np.r_[True,c[1:]!=c[:-1]]); en=np.r_[st[1:],len(c)]
    for a,b in zip(st,en):
        if c[a]<0: continue
        q=g['idx'][o[a:b]].ravel(); CN[c[a]]=g['nrm'][q].mean(0); CM[c[a]]=MATS[int(g['aux'][q[0],0])]; CP[c[a]]=g['pos'][q].mean(0)
def basis(h,w,deg):
    X,Y=np.meshgrid(np.linspace(-1,1,w),np.linspace(-1,1,h)); return np.stack([X**i*Y**j for i in range(deg+1) for j in range(deg+1-i)],-1).reshape(h*w,-1)
def polyf(a,deg,inner=0,low=False):
    h,w,_=a.shape; A=basis(h,w,deg); f=a.reshape(-1,3).astype('f8'); t=np.percentile(f.sum(1),98); f=f*np.minimum(1,t/np.maximum(f.sum(1),1e-9))[:,None]; W=np.ones(h*w)
    if inner: m=np.zeros((h,w)); i=max(1,int(h*inner)); j=max(1,int(w*inner)); m[i:h-i,j:w-j]=1; W=m.ravel()+1e-4
    for it in range(5 if low else 1):
        c=np.linalg.lstsq(A*W[:,None],f*W[:,None],rcond=None)[0]; p=A@c
        if low: e=f.sum(1)-p.sum(1); s_=np.abs(e).mean()+1e-9; W=np.where(e<-.4*s_,.12,1.)
    p=p.reshape(h,w,3); lo,hi=np.percentile(f,3,0),np.percentile(f,97,0); return np.clip(p,lo,hi).astype('f4')
def g1(a,s,ax):
    n=int(3*s); k=np.exp(-.5*(np.arange(-n,n+1)/s)**2); p=[(0,0)]*3; p[ax]=(n,n); b=np.pad(a,p,mode='edge'); o=np.zeros_like(a); L_=a.shape[ax]; N=np.zeros(1)
    for i,q in enumerate(k): o+=q*np.take(b,range(i,i+L_),ax)
    return o/k.sum()
def putc(l,r,a):
    x,y,w,h,_=r; b=np.pad(a,((3,3),(3,3),(0,0)),mode='edge'); y0,x0=max(0,y-3),max(0,x-3); LM[l][y0:y+h+3,x0:x+w+3]=b[y0-y+3:,x0-x+3:][:LM[l][y0:y+h+3,x0:x+w+3].shape[0],:LM[l][y0:y+h+3,x0:x+w+3].shape[1]]
ns=nf=nl_=0
for i,(r,mv,ins,rm) in enumerate(CH):
    x,y,w,h,_=r
    if ins and min(w,h)>3:          # insides of cupboards: little light, so only the broad gradient is kept
        for l in LAY:
            d=LM[l][y:y+h,x:x+w]; t=np.percentile(lum(d),96)+1e-6; d=d*np.minimum(1,t/np.maximum(lum(d),1e-9))[...,None]; putc(l,r,polyf(d,2))
        continue
    if w*h>7000 or min(w,h)<2: continue
    for l in LAY:
        d=LM[l][y:y+h,x:x+w]; a=np.where(LIT[1 if ins else 0][y:y+h,x:x+w][...,None],RAW[l][1 if ins else 0][y:y+h,x:x+w],d); m=lum(d).mean()
        if m<1e-4: continue
        if min(w,h)<=9 and max(w,h)>14:
            t=np.percentile(lum(d),99)*1.3; b=a*np.minimum(1,t/np.maximum(lum(a),1e-9))[...,None]; b=g1(b,5,1 if w>h else 0); b=g1(b,1.5,0 if w>h else 1) if min(w,h)>2 else b; e=lum(b)-lum(g1(d,5,1 if w>h else 0))
            putc(l,r,(b*.5+g1(d,5,1 if w>h else 0)*.5).astype('f4')); ns+=1; continue
        if min(w,h)<=16 and max(w,h)>4*min(w,h):      # upholstered channels and other long narrow patches
            lx=1 if w>h else 0; b=a*np.minimum(1,np.percentile(lum(d),99)*1.15/np.maximum(lum(a),1e-9))[...,None]; b=g1(g1(b*.6+d*.4,4,lx),1.8,1-lx); putc(l,r,b.astype('f4')); nl_+=1; continue
        if min(w,h)<5: continue
        f=polyf(a,3 if min(w,h)>8 else 2); s=g1(g1(np.minimum(a,np.percentile(a,99,(0,1))),2,0),2,1); s=lum(g1(g1(a,2.2,0),2.2,1)); rel=float(np.sqrt(((s-lum(f))**2).mean())/max(m,1e-6))
        if rel<.2: putc(l,r,f); nf+=1
print('smoothed',ns,nf,nl_,'of',len(CH)*4)
# large faces: where the light really is even, the leftover grain is averaged out. lamp halos and shadows keep their detail
def gs(a,s_):
    n=int(2.6*s_+1); k=np.exp(-.5*(np.arange(-n,n+1)/s_)**2).astype('f4'); k/=k.sum()
    for ax in(0,1):
        p=[(0,0)]*a.ndim; m=min(n,a.shape[ax]); p[ax]=(m,m); b=np.pad(a,p,mode='symmetric'); L_=a.shape[ax]; o=np.zeros_like(a); sl=[slice(None)]*a.ndim
        for i,q in enumerate(k):
            j=min(max(i+m-n,0),2*m); sl[ax]=slice(j,j+L_); o+=q*b[tuple(sl)]
        a=o
    return a
gp=0.
for i,(r,mv,ins,rm) in enumerate(CH):
    x,y,w,h,_=r
    if ins or min(w,h)<10 or CM[i] is None or (min(w,h)<=16 and max(w,h)>4*min(w,h)): continue
    for l in LAY:
        d=LM[l][y:y+h,x:x+w].copy(); m=lum(d).mean()
        if m<2e-4: continue
        a=np.where(LIT[0][y:y+h,x:x+w][...,None],np.minimum(RAW[l][0][y:y+h,x:x+w],np.maximum(gs(d,2),1e-4)*6),d); ya=lum(a); g=gs(ya,4.5); e=np.abs(gs(ya,1.6)-g)/(g+.06*m+1e-6); e2=np.abs(lum(d)-g)/(g+.06*m+1e-6); t=gs(np.maximum(e,e2*.8).astype('f4'),2.2); t=np.clip((t-.085)/.09,0,1); t=(t*t*(3-2*t))[...,None]; s3=gs(a*.5+d*.5,3.2)
        putc(l,r,(d*t+s3*(1-t)).astype('f4')); gp+=float((1-t).mean())*w*h/len(LAY)
print('even-light share',round(gp/sum(r[2]*r[3] for r,_,_,_ in CH),2))
for r,mv,ins,rm in CH:
    x,y,w,h,_=r
    for l in LAY: putc(l,r,LM[l][y:y+h,x:x+w].copy())
# wall behind the leaf tiles, and the room doors (baked shut, so their edges were dark)
for i,(r,mv,ins,rm) in enumerate(CH):
    x,y,w,h,_=r
    if CM[i]=='tw' and rm in('toilet1','toilet2') and CN[i] is not None and CN[i][1]<-.9 and CP[i][1]>(14.9 if rm=='toilet1' else 54.6) and w*h>100:
        for l in LAY: putc(l,r,polyf(LM[l][y:y+h,x:x+w],4,low=True))
DOORS={}
for i,(r,mv,ins,rm) in enumerate(CH):
    if mv and MV[mv]['kind']=='door' and MV[mv]['t']=='hinge' and MV[mv]['len']>2 and not ins and r[2]*r[3]>1500 and CM[i] in('door','walnut'): DOORS.setdefault(mv,[]).append(i)
for mv,q in DOORS.items():
    F_=[{l:polyf(LM[l][CH[i][0][1]:CH[i][0][1]+CH[i][0][3],CH[i][0][0]:CH[i][0][0]+CH[i][0][2]],2,inner=.16) for l in LAY} for i in q]; T=[float(sum(lum(f[l]).mean() for l in('lamp','sky'))) for f in F_]; b=int(np.argmax(T)); print('DOOR',mv,MV[mv]['label'],[(CH[i][0][2:4],CM[i],round(t,3)) for i,t in zip(q,T)])
    for i,f in zip(q,F_):
        for l in LAY: putc(l,CH[i][0],np.maximum(f[l],F_[b][l].mean((0,1))*.62))
    MV[mv]['dl']=[F_[b][l].mean((0,1)).tolist() for l in LAY]
# ---------------- average light of each room (area weighted from lightmap charts)
acc={r:{l:np.zeros(3) for l in LAY} for r in ROOMS}; cnt={r:0 for r in ROOMS}
for r,mv,ins,rm in CH:
    if mv or ins: continue
    x,y,w,h,_=r; rm=rm if rm in acc else 'stairs'
    if LM['lamp'][y:y+h,x:x+w].max()<.01: continue
    cnt[rm]+=w*h
    for l in LAY: acc[rm][l]+=LM[l][y:y+h,x:x+w].reshape(-1,3).sum(0)
mean={r:{l:(acc[r][l]/max(cnt[r],1)).round(4).tolist() for l in LAY} for r in ROOMS}
for r in ROOMS: print('MEAN',r,{l:[round(float(q),3) for q in mean[r][l]] for l in LAY})
# ---------------- inner sides of doors / shutters / drawers were dark (baked shut): lift them
ch_by={}
for r,mv,ins,rm in CH:
    if mv: ch_by.setdefault(mv,[]).append(r)
for mvid,rs in ch_by.items():
    if MV[mvid]['kind']=='door': continue
    ms=[[LM[l][y:y+h,x:x+w].reshape(-1,3).mean(0) for (x,y,w,h,_) in rs] for l in LAY]; tot=[float(sum(lum(ms[j][i]) for j in(0,1))) for i in range(len(rs))]; ar=[w*h for (x,y,w,h,_) in rs]
    gl=FIN.get((mvid,'lm')); up=[False]*len(rs)
    if gl is not None:
        uv=gl['uv']*RES
        for i,(x,y,w,h,_) in enumerate(rs):
            q=(uv[:,0]>=x-.6)&(uv[:,0]<=x+w+.6)&(uv[:,1]>=y-.6)&(uv[:,1]<=y+h+.6); up[i]=bool(q.any() and abs(gl['nrm'][q][:,2]).mean()>.5)
    cand=[i for i in range(len(rs)) if not up[i]] or list(range(len(rs))); mxa=max(ar[i] for i in cand)
    b=max((i for i in cand if ar[i]>=.88*mxa),key=lambda i:tot[i])     # the visible upright front, not a strip or an underside next to a lamp
    for i,(x,y,w,h,_) in enumerate(rs):
        if tot[i]<.3*tot[b]:
            for j,l in enumerate(LAY): s=LM[l][y-3:y+h+3,x-3:x+w+3]; np.maximum(s,ms[j][b]*.5,out=s)
    MV[mvid]['lit']=[(ms[j][b]).tolist() for j in range(4)]
for k,g in FIN.items():
    if k[1]!='vc': continue
    c=VC[k]; mvid=k[0] if k[0] in MV else None; mm=mean[room_of(k[0]) if room_of(k[0]) in mean else 'stairs']
    nb=~baked[g['aux'][:,0]]|~got[k]
    for j,l in enumerate(LAY): c[l][nb]=mm[l]
    if mvid and MV[mvid]['kind'] in('cab','lift'):
        T=lum(c['lamp'])+lum(c['sky']); 
        ref=MV[mvid].get('lit') or [c[l][T>=np.percentile(T,85)].mean(0) for l in LAY]
        rt=float(lum(np.array(ref[0]))+lum(np.array(ref[1]))); q=T<.25*rt
        for j,l in enumerate(LAY): c[l][q]=np.maximum(c[l][q],np.array(ref[j])*.42)
    if mvid and MV[mvid]['kind']=='door':
        dl=MV[mvid].get('dl'); q=lum(c['lamp'])+lum(c['sky'])<(.02 if not dl else 1e9)
        for j,l in enumerate(LAY): c[l][q]=np.maximum(c[l][q],np.array(mm[l])*.45 if not dl else np.array(dl[j])*.6)
# door frames are baked with the door shut: the inner faces were black
for k,g in FIN.items():
    if k[1]!='vc' or k[0] in MV or k[0] not in mean: continue
    q=(g['aux'][:,0]==MATS.index('door'))&(g['pos'][:,2]<7.3)
    for l in LAY: VC[k][l][q]=np.maximum(VC[k][l][q],np.array(mean[k[0]][l])*.38)
# hair-thin end strips of wall linings sat in their own shadow and showed as dashed lines in corners
for k,g in FIN.items():
    if k[1]!='vc' or k[0] in MV or k[0] not in mean: continue
    t=g['idx']; p=g['pos'][t].astype('f8'); a=np.linalg.norm(np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]),axis=1); L=np.maximum(np.maximum(np.linalg.norm(p[:,1]-p[:,0],axis=1),np.linalg.norm(p[:,2]-p[:,1],axis=1)),np.linalg.norm(p[:,0]-p[:,2],axis=1)); q=(a/np.maximum(L,1e-9)<.04)&(L>.8)&np.isin(g['aux'][t[:,0],0],[MATS.index(m) for m in('wall','ceil','lac','tile')])
    v=np.unique(t[q])
    for l in LAY: VC[k][l][v]=np.maximum(VC[k][l][v],np.array(mean[k[0]][l])*.7)
# ---------------- leaf tiles: one even tone per tile
for rm in('toilet1','toilet2'):
    g=FIN[(rm,'vc')]; m=g['aux'][:,0]==MATS.index('leaft'); e=g['idx'][m[g['idx'][:,0]]]; lab=np.arange(len(m))
    for _ in range(14):
        a=lab[e].min(1)
        for c_ in range(3): np.minimum.at(lab,e[:,c_],a)
    u,inv=np.unique(lab[m],return_inverse=True); n=np.bincount(inv)
    for l in LAY:
        c=VC[(rm,'vc')][l]; 
        for j in range(3): v=c[m,j]; mu=np.bincount(inv,v)/n; c[m,j]=mu[inv]*.85+np.maximum(v,mu[inv])*.15
    print('leaves',rm,len(u),n.min(),n.max())
# ---------------- drop triangles that never get any light
dr=0
for k,g in FIN.items():
    if k[1]!='vc' or k[0] in MV or k[0] in('stairs_cp','ext','stairs'): continue
    m=np.maximum(lum(VC[k]['lamp']),lum(VC[k]['sky'])); d=(m<.0025)&baked[g['aux'][:,0]]&~g['ins'].astype(bool); t=d[g['idx']].all(1); dr+=t.sum(); g['idx']=g['idx'][~t]
print('dark tris dropped',dr)
# ---------------- pictures get their own palette entry
PALX=[]; NM=list(MATS)
def entry(m):
    p=PAL[m]; e=dict(n=m)
    if p: e.update(c=[round(q,4) for q in p['color']],r=round(p['rough'],3),m=p['metal'],e=[round(q*p['es'],3) for q in p['emit']] if p['es'] else [0,0,0],sh=p['sheen'],co=p['coat'],b=p['bump'],bs=p['bscale'])
    t=TJ['meta'].get(m)
    if t: e.update(t=t['layer'],s=1/t['size'],g=t['grain'],big=t.get('big',0))
    return e
PALX=[entry(m) for m in MATS]; NT=sum(1 for q in TJ['layers'] if not q.startswith('pic'))
for pc in TJ['pic']:
    i=len(PALX); e=entry(pc['mat']); e.update(n=pc['name'],pic=pc['layer']-NT,ax=pc['ax'],o=[round(q,4) for q in pc['o']],ss=[round(1/q,5) for q in pc['s']]); PALX.append(e); c=np.array(pc['c']); s=np.zeros(3); u=[q for q in range(3) if q!=pc['ax']]; s[u]=np.array(pc['s'])/2+.02; s[pc['ax']]=.12
    for k,g in FIN.items():
        hit=(g['aux'][:,0]==MATS.index(pc['mat']))&(np.abs(g['pos']-c)<=s).all(1); g['aux'][hit,0]=i
# grout gets its own darker tone, thresholds become stone
gi=len(PALX); e=entry('lac'); e.update(n='grout',c=[q*k for q,k in zip(e['c'],(.40,.37,.33))]); PALX.append(e); ng=nt_=0
ti=len(PALX); e=entry('tile'); e.update(n='thr',r=.7,co=0,c=[q*.8 for q in e['c']]); PALX.append(e)
PL={'toilet1':(13.5,20.5,7.25,15.25),'toilet2':(13.13,20.13,45.25,55.0)}
for k,g in FIN.items():
    q=g['aux'][:,0]==MATS.index('lac'); p=g['pos']; t=g['idx']; h=np.zeros(len(p),bool)
    if k[0] in PL:
        a,b,c,d=PL[k[0]]
        for ax,v,n in((0,a+.03,1),(0,b-.03,-1),(1,c+.03,1)): h|=(np.abs(p[:,ax]-v)<.004)&(g['nrm'][:,ax]*n>.9)
        h|=(p[:,2]<.006)&(g['nrm'][:,2]>.9)
    elif k[0]=='wash': h|=(np.abs(g['nrm'][:,2])<.1)&((np.abs(p[:,1]-46.15)<.004)|(np.abs(p[:,0]+10.97)<.004)|((np.abs(g['nrm'][:,0])>.9)&(p[:,0]<-11.4)&(p[:,0]>-11.7)))
    elif k[0] in('fbal','rbal'): h|=(p[:,2]<.006)&(g['nrm'][:,2]>.9)
    h&=q; g['aux'][h,0]=gi; ng+=h.sum()
    if k[0] not in MV:
        tt=(g['aux'][t[:,0],0]==MATS.index('door'))&(p[t][:,:,2].max(1)<.04); v=np.unique(t[tt]); g['aux'][v,0]=ti; nt_+=len(v)
print('palette',len(PALX),'grout verts',ng,'threshold verts',nt_)
# ---------------- walking grid
GX0,GY0,GS,GW,GH=-12.5,-6.0,.1,340,620; occ=np.zeros((GH,GW),bool); tall=np.zeros((GH,GW),bool); furn=np.zeros((GH,GW),bool)
nowalk={MATS.index(m) for m in('sheer',)}
def raster(tri,z0,z1,img):
    n=np.maximum(np.maximum(np.linalg.norm(tri[:,1]-tri[:,0],axis=1),np.linalg.norm(tri[:,2]-tri[:,0],axis=1)),np.linalg.norm(tri[:,2]-tri[:,1],axis=1)); k=np.clip(np.ceil(n/.07),1,700).astype(int)
    for kk in np.unique(k):
        t=tri[k==kk]; a,b=np.meshgrid(np.arange(kk+1)/kk,np.arange(kk+1)/kk); m=a+b<=1.0001; a=a[m];b=b[m]
        for s in range(0,len(t),max(1,int(2e6/len(a)))):
            q=t[s:s+max(1,int(2e6/len(a)))]; P=q[:,0,None]+(q[:,1]-q[:,0])[:,None]*a[None,:,None]+(q[:,2]-q[:,0])[:,None]*b[None,:,None]; P=P.reshape(-1,3); P=P[(P[:,2]>z0)&(P[:,2]<z1)]
            x=((P[:,0]-GX0)/GS).astype(int); y=((P[:,1]-GY0)/GS).astype(int); o=(x>=0)&(x<GW)&(y>=0)&(y<GH); img[y[o],x[o]]=True
for k,g in FIN.items():
    if k[0] in MV and MV[k[0]]['kind']!='cab' or k[0] in('stairs','stairs_cp'): continue
    t=g['pos'][g['idx']]; ok=~np.isin(g['aux'][g['idx'][:,0],0],list(nowalk)); t=t[ok].astype('f8')
    if k[0] in MV:  raster(t,.6,6,occ); continue
    raster(t,.6,6,occ); raster(t,6.0,6.7,tall); raster(t,.25,4.5,furn)
# stair hall: walls, the open well between the flights, plant, wall lamp
for k in('stairs',):
    for kd in('lm','vc'):
        if (k,kd) in FIN:
            g=FIN[(k,kd)]; t=g['pos'][g['idx']].astype('f8'); lo=t.min(1); hi=t.max(1); keep=((hi[:,1]<26.3)|(lo[:,0]>20.0)|(hi[:,0]<12.2)|(lo[:,1]>36.9)); raster(t[keep],.6,6,occ); raster(t[keep],6,6.7,tall)
def rc(x0,x1,y0,y1,img,v=True): img[int((y0-GY0)/GS):int((y1-GY0)/GS)+1,int((x0-GX0)/GS):int((x1-GX0)/GS)+1]=v
rc(15.78,16.6,26.35,33.65,occ); rc(12.0,12.2,26.1,37.1,occ); rc(20.05,20.3,22,37.1,occ); rc(12,20.3,36.95,37.1,occ)
np.packbits(np.concatenate([occ.ravel(),tall.ravel(),furn.ravel()])).tofile(OUT+'/grid.bin')
# ---------------- geometry blob
blob=bytearray(); P0=np.array([-13,-7,-1.2]); PS=70/65535
def put(a):
    global blob; b=a.tobytes(); blob+=b; return len(b)
def planes(a,nb):
    a=a.astype('<u4'); return np.concatenate([((a>>(8*i))&255).astype('u1') for i in range(nb)])
zz=lambda d:np.where(d>=0,d*2,-d*2-1)
GR=[]
for k in sorted(FIN,key=lambda k:(k[0] in MV,k)):
    g=FIN[k]; idx=g['idx']
    if not len(idx): continue
    # vertices in order of first use
    fl=idx.ravel(); u,f=np.unique(fl,return_index=True); order=u[np.argsort(f)]; mp=np.zeros(len(g['pos']),int); mp[order]=np.arange(len(order)); I=mp[fl]
    p=np.round((g['pos'][order]-P0)/PS).astype('i8'); n=np.round(g['nrm'][order]/np.maximum(np.linalg.norm(g['nrm'][order],axis=1,keepdims=True),1e-9)*127).astype('i8')
    off=len(blob); put(planes(zz(np.diff(I,prepend=0)),3)); 
    for c in range(3): put(planes(zz(np.diff(p[:,c],prepend=0)),3))
    put((n+128).astype('u1').T.copy()); put(g['aux'][order][:,:3].astype('u1').T.copy())
    if k[1]=='lm': put(planes(np.round(g['uv'][order]*65535).astype('i8').T.ravel(),2))
    if k[1]=='vc': c=VC[k]; a=enc(c['lamp'][order]); b=np.stack([enc(lum(c[l][order])) for l in('sky','west','east')],1); put(a.T.copy()); put(b.T.copy())
    GR.append([k[0],k[1],len(order),len(I),off])
print('blob',len(blob),'->',len(zlib.compress(bytes(blob),9)),'verts',sum(q[2] for q in GR),'tris',sum(q[3] for q in GR)//3)
open(OUT+'/geo.bin','wb').write(zlib.compress(bytes(blob),9))
# ---------------- images
def save(a,name,q,alpha=False):
    h,w=a.shape[:2]; im=bpy.data.images.new(name,w,h,alpha=alpha); im.alpha_mode='CHANNEL_PACKED' if alpha else 'NONE'; im.colorspace_settings.name='Non-Color'; b=np.ones((h,w,4),'f4'); b[...,:a.shape[2]]=a.astype('f4')/255; im.pixels.foreach_set(b.ravel()); im.update(); im.filepath_raw=f'{OUT}/{name}.webp'; im.file_format='WEBP'; im.save(filepath=f'{OUT}/{name}.webp',quality=q); print(name,os.path.getsize(f'{OUT}/{name}.webp')//1024,'KB')
save(enc(LM['lamp']),'lmA',100)
hf=lambda a:(a[::2,::2]+a[1::2,::2]+a[::2,1::2]+a[1::2,1::2])/4
save(np.stack([enc(lum(hf(LM[l]))) for l in('sky','west','east')],2),'lmB',100)
def load(f,raw=True):
    im=bpy.data.images.load(f); im.colorspace_settings.name='Non-Color'; w,h=im.size; a=np.empty(w*h*4,'f4'); im.alpha_mode='CHANNEL_PACKED'; im.pixels.foreach_get(a); return (a.reshape(h,w,4)*255+.5).astype('u1')
# tiles as vertical strips so one file holds several layers
nt=NT; a=[load(f'{TX}/{q}.png')[...,:3] for q in TJ['layers']]
for s in range(0,nt,4): save(np.concatenate(a[s:s+4],0),f'tile{s//4}',91)
pics=[(q[::2,::2].astype('u2')+q[1::2,::2]+q[::2,1::2]+q[1::2,1::2])//4 for q in a[nt:]]; save(np.concatenate(pics,0).astype('u1'),'pics',92)
if os.path.exists(PN+'/w0.png'):
    for s in'we':
        for f in range(3): q=load(f'{PN}/{s}{f}.png'); save(q,f'pano_{s}{f}',86,True); save(load(f'{PN}/n{s}{f}.png')[...,:3],f'night_{s}{f}',75)
lt=open(LT+'/lut.bin','rb').read(); open(OUT+'/lut.bin','wb').write(zlib.compress(lt,9))
HD=dict(groups=GR,pal=PALX,rooms=ROOMS,rect=RECT,mean=mean,nt=nt,np=len(pics),mx=MX,gm=GM,P0=P0.tolist(),PS=PS,RS=RS,grid=[GX0,GY0,GS,GW,GH],mir=[dict(m,P=m['P']) for m in MIR],mv={k:{a:b for a,b in v.items() if a!='lit'} for k,v in MV.items()},wb=json.load(open(LT+'/wb.json')),views=V)
json.dump(HD,open(OUT+'/head.json','w'),default=lambda o:float(o) if hasattr(o,'item') else list(o)); print('head',os.path.getsize(OUT+'/head.json')//1024,'KB mirrors',[(m['room'],round(m['ar'],1),[round(q,2) for q in m['n']],m['mv']) for m in MIR])
