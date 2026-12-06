# builds the model, turns it into flat arrays for the browser + light-bake target meshes
import sys,os,math,json,time
D=os.path.dirname(os.path.abspath(__file__)); A=sys.argv[sys.argv.index('--')+1:]
OUT=A[0]; W,SMP,WANT=800,40,[]; os.makedirs(OUT,exist_ok=True)
for f in('lib.py','lib2.py','shell.py','living.py','kitchen.py','bed1.py','bed2.py','wet.py','service.py','views.py'): exec(compile(open(D+'/'+f).read(),f,'exec'))
WORLD=w; FEET=F; import numpy as np, bmesh
from mathutils.bvhtree import BVHTree
t0=time.time()
RECT=dict(living=(-11.62,11.75,19.2,35.56),kitchen=(-11.62,-.19,-.19,19.2),bed1=(-.19,13.3,-.19,19.2),dress1=(13.3,20.6,-.19,7.06),toilet1=(13.3,20.6,7.06,15.6),lift=(13.5,20.5,15.6,22.0),stairs=(11.75,20.5,22.0,37.19),
 bed2=(-3.44,12.94,35.56,51.95),dress2=(12.94,20.5,37.19,45.06),toilet2=(12.94,20.5,45.06,55.2),store=(-11.8,-3.44,35.56,45.93),wash=(-11.62,-3.44,45.93,52.13),fbal=(-12,20.87,-5.6,-.19),rbal=(-12,12.94,51.95,55.6))
ROOMS=list(RECT)+['ext']; RID={r:i for i,r in enumerate(ROOMS)}
TOP={r:(RS if r=='stairs' else 8.0 if r=='lift' else RH if r in('fbal','rbal') else DC) for r in RECT}
def room_at(p,n):
    q=(p[0]+n[0]*.3,p[1]+n[1]*.3); best=('ext',.35)
    for r,(a,b,c,d) in RECT.items():
        dx=max(a-q[0],0,q[0]-b); dy=max(c-q[1],0,q[1]-d); k=math.hypot(dx,dy)
        if k<=best[1] and (k<best[1] or best[0]=='ext'): best=(r,k)
        if k==0: break
    return best[0]
TRANS={'glass','smoke','smokel','frost','sheer','glass2','cgl'}
MATS=sorted({m.name for m in M.values()}); MID={m:i for i,m in enumerate(MATS)}
def pinfo(m):
    b=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
    if not b: return None
    g=lambda k: b.inputs[k].default_value
    bp=next((n for n in m.node_tree.nodes if n.type=='BUMP'),None); ns=next((n for n in m.node_tree.nodes if n.type=='TEX_NOISE'),None)
    return dict(color=list(g('Base Color'))[:3],rough=g('Roughness'),metal=g('Metallic'),emit=list(g('Emission Color'))[:3],es=g('Emission Strength') if any(list(g('Emission Color'))[:3]) else 0,sheen=g('Sheen Weight'),coat=g('Coat Weight'),trans=g('Transmission Weight'),bump=bp.inputs['Strength'].default_value if bp else 0,bscale=ns.inputs['Scale'].default_value if bp else 0,tex=b.inputs['Base Color'].is_linked)
PAL={m.name:pinfo(m) for m in M.values()}
# ------------ neighbours of the stair above and below (for light only)
bpy.context.view_layer.update()
COP=[]
for o in list(TAGS['stairs'])+list(TAGS['stairs_cp']):
    for k in(-1,1):
        if o in TAGS['stairs_cp'] and k==0: continue
        c=o.copy(); col.objects.link(c); c.matrix_world=Matrix.Translation((0,0,k*RS*F))@o.matrix_world; COP.append(c)
TAGS['stairs_copies']=COP
for o in TAGS['stairs_cp']: o.hide_render=True
bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
XS=sorted({-11.62,-.19,11.75,13.3,12.94,-3.44}); YS=sorted({-.19,7.06,15.6,19.2,22.0,35.56,37.19,45.06,45.93,51.95})
# ------------ gather
OB=[]
SKIP={'out','stairs_copies','stairs_cap','sun','day'}
for tg,obs in TAGS.items():
    if tg in SKIP: continue
    for o in obs:
        if o.type!='MESH': continue
        ev=o.evaluated_get(dg); me=ev.to_mesh(); mw=np.array(o.matrix_world); cut=tg in('shell','ceil')
        if cut:
            bm=bmesh.new(); bm.from_mesh(me); bm.transform(o.matrix_world); bm.transform(Matrix.Scale(1/F,4))
            for ax,vals in((0,XS),(1,YS),(2,[DC+.02])):
                for v_ in vals:
                    co=[v.co[ax] for v in bm.verts]
                    if co and min(co)<v_-.2 and max(co)>v_+.2: n=[0,0,0]; n[ax]=1; p=[0,0,0]; p[ax]=v_; bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=p,plane_no=n)
            me=bpy.data.meshes.new('t'); bm.to_mesh(me); bm.free(); mw=np.eye(4); sc_=1
        n=len(me.vertices); co=np.empty(n*3,'f4'); me.vertices.foreach_get('co',co); co=co.reshape(-1,3).astype('f8')
        if not n or not len(me.polygons): continue
        wco=(co@mw[:3,:3].T+mw[:3,3])/(1 if cut else F)
        L=len(me.loops); lv=np.empty(L,'i4'); me.loops.foreach_get('vertex_index',lv); le=np.empty(L,'i4'); me.loops.foreach_get('edge_index',le)
        cn=np.empty(L*3,'f4'); me.corner_normals.foreach_get('vector',cn); cn=cn.reshape(-1,3)@np.linalg.inv(mw[:3,:3]); cn/=np.linalg.norm(cn,axis=1,keepdims=True)+1e-12
        P=len(me.polygons); ls=np.empty(P,'i4'); lt=np.empty(P,'i4'); me.polygons.foreach_get('loop_start',ls); me.polygons.foreach_get('loop_total',lt); sm=np.empty(P,bool); me.polygons.foreach_get('use_smooth',sm)
        pn=np.empty(P*3,'f4'); me.polygons.foreach_get('normal',pn); pn=pn.reshape(-1,3); wn=pn@np.linalg.inv(mw[:3,:3]); wn/=np.linalg.norm(wn,axis=1,keepdims=True)+1e-12
        me.calc_loop_triangles(); T=len(me.loop_triangles); tl=np.empty(T*3,'i4'); me.loop_triangles.foreach_get('loops',tl); tl=tl.reshape(-1,3); tp=np.empty(T,'i4'); me.loop_triangles.foreach_get('polygon_index',tp)
        closed=not (np.bincount(le)==1).any()
        p=wco[lv]; tri=p[tl]; cen=wco.mean(0); vol=np.einsum('ij,ij->i',tri[:,0]-cen,np.cross(tri[:,1]-cen,tri[:,2]-cen)).sum()
        if closed and vol<-1e-9: cn=-cn; wn=-wn; pn=-pn; tl=tl[:,::-1]
        mi=np.zeros(P,'i4')
        if len(o.data.materials)>1: me.polygons.foreach_get('material_index',mi)
        nm_=o.name.split('.')[0]
        for mk in np.unique(mi):
            s_=mi==mk; rm_=np.cumsum(s_)-1; tk=s_[tp]
            OB.append(dict(name=nm_,tag=tg,mv=o.get('mv'),ins=bool(o.get('ins')),mat=o.data.materials[int(mk)].name,p=p,cn=cn,ls=ls[s_],lt=lt[s_],sm=sm[s_],wn=wn[s_],pn=pn[s_],tl=tl[tk],tp=rm_[tp[tk]],closed=closed,lp=(co[lv]*(1 if cut else 1/F)),box=closed and P==6,rot=mw[:3,:3],ds=nm_ in('sof','str'),nf=P))
print('objects',len(OB),'t',round(time.time()-t0))
# ------------ BVH of static opaque parts
vs=[];fs=[];src=[];bx=[];k=0
for i,o in enumerate(OB):
    if o['mv'] or o['mat'] in TRANS or o['tag'] in('stairs_cp',) or o['name'] in('tiles','leaves'): continue
    vs.append(o['p']); 
    for a,b in zip(o['ls'],o['lt']): fs.append(tuple(range(k+a,k+a+b))); src.append(i); bx.append(o['box'])
    k+=len(o['p'])
bvh=BVHTree.FromPolygons(np.concatenate(vs).tolist(),fs)
def blocked(p,n,own,dist=.05):
    """surface point covered by something static right in front of it, or buried in a solid box"""
    o=Vector(p)-Vector(n)*.002; d=Vector(n); tr=0; first=None
    for _ in range(5):
        h=bvh.ray_cast(o,d,3.0)
        if h[0] is None: return False
        tr+=h[3]
        if src[h[2]]!=own:
            if tr<dist+.002: return True
            return bx[h[2]] and h[1].dot(d)>.2 and OB[src[h[2]]]['box']
        o=h[0]+d*.0008; tr+=.0008
    return False
# orientation of open sheets
fl=ds=0
for i,o in enumerate(OB):
    if o['closed'] or o['ds']: continue
    idx=np.linspace(0,len(o['ls'])-1,min(9,len(o['ls']))).astype(int); a=b=0
    for q in idx:
        c=o['p'][o['ls'][q]:o['ls'][q]+o['lt'][q]].mean(0); n=o['wn'][q]; a+=blocked(c,n,i,.2); b+=blocked(c,-n,i,.2)
    if a>b and a>=len(idx)*.5: o['cn']=-o['cn']; o['wn']=-o['wn']; o['pn']=-o['pn']; o['tl']=o['tl'][:,::-1]; fl+=1
    elif max(a,b)<len(idx)*.5: o['ds']=True; ds+=1
print('flipped',fl,'two-sided',ds)
# ------------ faces -> LM charts or VC vertices
LMF=[]; VCF=[]; MIR=[]; rng=np.random.default_rng(5); drop=0; CH={}
AX=lambda n:(int(np.argmax(np.abs(n))),n[int(np.argmax(np.abs(n)))]>0)
for i,o in enumerate(OB):
    m=o['mat']; pal=PAL[m]; em=pal and pal['es']>=1.0; tr=m in TRANS; tg=o['tag']; off0=rng.integers(0,256,2)
    grp_=o['mv'] or None
    order=np.argsort(o['tp'],kind='stable'); bytri={}
    for t in order: bytri.setdefault(int(o['tp'][t]),[]).append(o['tl'][t])
    can=not(em or tr or m=='mirror') and tg!='stairs_cp'
    charts={}
    for q in range(len(o['ls'])):
        s,n=o['ls'][q],o['lt'][q]; P=o['p'][s:s+n]; wn=o['wn'][q]; c=P.mean(0); ext=P.max(0)-P.min(0)
        tris=bytri.get(q,[]); ar=sum(np.linalg.norm(np.cross(o['p'][t[1]]-o['p'][t[0]],o['p'][t[2]]-o['p'][t[0]]))/2 for t in tris)
        if ar<1e-6: continue
        if tg in('shell','ceil'):
            rm=room_at(c,wn)
            if tg=='ceil' and (rm not in('fbal','rbal') or wn[2]>.5 or c[2]>RH+.1): drop+=1; continue
            if o['name']=='slabf' and abs(wn[2])>.5: drop+=1; continue
            if rm=='ext' and c[2]<-.2: drop+=1; continue
        else: rm=tg
        if can and not o['mv'] and o['closed'] and tg!='ceil' and rm!='ext' and len(o['ls'])<200:
            sp=[c]+[c+(P[j]-c)*.82 for j in range(n)]
            if ar>1.5: sp+=[c+(P[j]-c)*.4 for j in range(n)]+[(P[j]+P[(j+1)%n])/2*.8+c*.2 for j in range(n)]
            def rim():
                for j in range(n):
                    a_,b_=P[j],P[(j+1)%n]; e_=b_-a_; L_=np.linalg.norm(e_)
                    if L_<.02: continue
                    iw=np.cross(wn,e_)/L_; iw=iw if np.dot(iw,c-(a_+b_)/2)>0 else -iw; k_=max(2,math.ceil(L_/.4))
                    for q_ in range(k_+1): t_=min(max(q_/k_,.006/L_),1-.006/L_); yield a_+e_*t_+iw*.006
            if all(blocked(x,wn,i) for x in sp) and all(blocked(x,wn,i) for x in rim()): drop+=1; continue
        off=off0 if not(m in('tw','wgrey','pave') and o['name']=='tiles') else rng.integers(0,256,2)
        fc=dict(o=i,q=q,room=rm,mv=grp_,ins=o['ins'],mat=m,off=off,tris=[[t-s for t in tt] for tt in tris],P=P,N=o['cn'][s:s+n],wn=wn,sm=bool(o['sm'][q]),can=can,ar=ar,tr=tr,em=em,tag=tg)
        if m=='mirror': MIR.append(dict(room=rm,P=P.round(3).tolist(),n=wn.round(4).tolist(),ar=float(ar),mv=grp_)) if (abs(wn[2])<.5 and ar>1) else VCF.append(fc); continue
        if can:
            ax,sg=AX(o['pn'][q]); lp=o['lp'][s:s+n]; fc['uv']=np.delete(lp,ax,1); charts.setdefault((ax,sg,round(float(lp[:,ax].mean())/.12) if not o['closed'] or len(o['ls'])>60 else 0),[]).append(fc)
        else: VCF.append(fc)
    for key,fcs in charts.items():
        uv=np.concatenate([f['uv'] for f in fcs]); mn=uv.min(0); sz=uv.max(0)-mn; ar=sum(f['ar'] for f in fcs)
        good=min(sz)>=.3 and ar>=.5 and ar>.45*sz[0]*sz[1] and (len(o['ls'])<=60 or (not o['closed'] and o['name'] in('tiles',))) and not(o['ds'])
        if good:
            LMF.append(dict(f=fcs,mn=mn,sz=sz,ar=ar,rm=fcs[0]['room'],mv=grp_,ins=o['ins'],sm=any(f['sm'] for f in fcs)))
        else: VCF+=fcs
print('charts',len(LMF),'vc faces',len(VCF),'mirrors',len(MIR),'dropped',drop,'t',round(time.time()-t0))
# ------------ pack charts
if os.path.exists(D+'/dead.json'):
    dead=set(json.load(open(D+'/dead.json'))); print('dead charts',len(dead)); LMF=[c for i,c in enumerate(LMF) if i not in dead]
RES=4096; PAD=3
def dens(c):
    r=c['rm']; k=1.0
    if r=='ext': k=.16
    elif c['mv']: k=.6
    elif c['ins']: k=.42
    elif r in('fbal','rbal'): k=.7
    elif r=='lift': k=.8
    n=c['f'][0]['wn']
    if n[2]<-.9: k*=.6
    if max(c['sz'])<2.0 and not c['mv']: k*=.85
    return k
def pack(d):
    it=[]
    for c in LMF:
        k=d*dens(c); w=max(2,math.ceil(c['sz'][0]*k))+1; h=max(2,math.ceil(c['sz'][1]*k))+1; it.append((w,h,c))
    rot=[(h,w,c,1) if h>w else (w,h,c,0) for w,h,c in it]; rot.sort(key=lambda a:(-a[1],-a[0])); x=y=sh=0; R_=[]
    for w,h,c,r in rot:
        W_=w+2*PAD; H_=h+2*PAD
        if x+W_>RES: x=0; y+=sh; sh=0
        if sh==0: sh=H_
        if y+H_>RES or W_>RES: return None
        R_.append((c,x+PAD,y+PAD,w,h,r)); x+=W_
    return R_
lo,hi=4,60
for _ in range(16):
    d=(lo+hi)/2; r=pack(d); lo,hi=(d,hi) if r else (lo,d)
R_=pack(lo); print('texels per foot',round(lo,1)); 
for c,x,y,w,h,r in R_: c['r']=(x,y,w,h,r)
# ------------ arrays
def newg(): return dict(pos=[],nrm=[],uv=[],aux=[],tp=[],tn=[],idx=[],n=0,rect=[])
G={}
def key(f,kind): return (f['mv'] or f['room'],kind)
for ci,c in enumerate(LMF):
    x,y,w,h,r=c['r']
    for f in c['f']:
        g=G.setdefault(key(f,'lm'),newg()); uv=(f['uv']-c['mn'])/np.maximum(c['sz'],1e-6); n=len(uv)
        if r: px=np.stack([x+.5+uv[:,1]*(w-1),y+.5+uv[:,0]*(h-1)],1)
        else: px=np.stack([x+.5+uv[:,0]*(w-1),y+.5+uv[:,1]*(h-1)],1)
        g['pos'].append(f['P']); g['nrm'].append(f['N']); g['uv'].append(px/RES); g['aux'].append(np.tile([MID[f['mat']],*f['off'],RID[f['room']] if f['room'] in RID else RID['stairs']],(n,1)))
        g['tp'].append(f['P']+f['wn']*(.013 if OB[f['o']]['name']=='grt' else .004)); g['tn'].append(f['N']); g['idx']+= [[g['n']+t for t in tt] for tt in f['tris']]; g['n']+=n; g['rect'].append((x,y,w,h,f['ins'],len(uv)))
def grid(f):
    """split big quads so that light stored per corner has enough points"""
    P,N=f['P'],f['N']
    if len(P)!=4 or not f['can']: return P,N,f['tris']
    a=max(np.linalg.norm(P[1]-P[0]),np.linalg.norm(P[2]-P[3])); b=max(np.linalg.norm(P[3]-P[0]),np.linalg.norm(P[2]-P[1]))
    st=1.1 if min(a,b)>.04 else 3.0
    if f['ins']: st*=1.6
    nu,nv=max(1,round(a/st)),max(1,round(b/st))
    if not f['ins']: nu,nv=(2 if nu==1 and a>.55 and a>b*2 else nu),(2 if nv==1 and b>.55 and b>=a*2 else nv)
    if nu*nv==1: return P,N,f['tris']
    u=np.linspace(0,1,nu+1)[None,:,None]; v=np.linspace(0,1,nv+1)[:,None,None]
    bl=lambda Q:((1-u)*(1-v)*Q[0]+u*(1-v)*Q[1]+u*v*Q[2]+(1-u)*v*Q[3]).reshape(-1,3)
    t=[]
    for j in range(nv):
        for i in range(nu): k=j*(nu+1)+i; t+=[[k,k+1,k+nu+2],[k,k+nu+2,k+nu+1]]
    q=bl(N); q/=np.linalg.norm(q,axis=1,keepdims=True); pn=np.cross(P[1]-P[0],P[2]-P[0])
    if np.dot(pn,f['wn'])<0: t=[x[::-1] for x in t]
    return bl(P),q,t
for f in VCF:
    P,N,T_=grid(f); tw=[1,-1] if OB[f['o']]['ds'] and not f['em'] else [1]
    for s_ in tw:
        g=G.setdefault(key(f,'tr' if f['tr'] else 'vc'),newg()); n=len(P); c=P.mean(0)
        if f['sm']: ip=P+N*s_*.006
        else: d_=c-P; l=np.linalg.norm(d_,axis=1,keepdims=True)+1e-9; ip=P+d_*np.minimum(.05/l,.22)+f['wn']*s_*(.013 if OB[f['o']]['name']=='grt' else .006)
        g['pos'].append(P); g['nrm'].append(N*s_); g['aux'].append(np.tile([MID[f['mat']],*f['off'],RID.get(f['room'],RID['stairs'])],(n,1))); g['tp'].append(ip); g['tn'].append(N*s_); g['rect'].append((f['sm'],n,f['ins']))
        g['idx']+=[[g['n']+t for t in (tt if s_>0 else tt[::-1])] for tt in T_]; g['n']+=n
# weld smooth vertices
tot=0; FIN={}
for k,g in G.items():
    pos=np.concatenate(g['pos']).astype('f4'); nrm=np.concatenate(g['nrm']).astype('f4'); aux=np.concatenate(g['aux']).astype('u1'); tp=np.concatenate(g['tp']).astype('f4'); idx=np.array(g['idx'],'i4'); uv=np.concatenate(g['uv']).astype('f4') if g['uv'] else np.zeros((len(pos),2),'f4')
    q=np.concatenate([np.round(pos*800),np.round(nrm*60),aux,np.round(uv*RES*8),np.round(tp*500)],1).astype('i8'); _,first,inv=np.unique(q,axis=0,return_index=True,return_inverse=True); inv=inv.reshape(-1)
    insv=np.concatenate([np.full(r[-2] if k[1]!='lm' else r[5],r[2] if k[1]!='lm' else r[4]) for r in g['rect']])
    idx=inv[idx]; idx=idx[(idx[:,0]!=idx[:,1])&(idx[:,1]!=idx[:,2])&(idx[:,0]!=idx[:,2])]
    FIN[k]=dict(pos=pos[first],nrm=nrm[first],aux=aux[first],uv=uv[first],tp=tp[first],ins=insv[first],idx=idx); tot+=len(idx)
print('tris',tot,'verts',sum(len(v['pos']) for v in FIN.values()),'groups',len(FIN)); 
by={}
for (a,b),v in FIN.items(): by[b]=by.get(b,0)+len(v['idx'])
print(by,{k[0]:len(v['idx']) for k,v in FIN.items() if k[1]=='vc' and len(v['idx'])>3000})
