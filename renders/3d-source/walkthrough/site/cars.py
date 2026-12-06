from mathutils.bvhtree import BVHTree
# four parked cars, built from their published length, width, height and wheelbase (metres, x = 0 at the front bumper, y = left/right, z up)
import numpy as np
from mathutils.geometry import tessellate_polygon
def pch(xs,ys,x):
    xs=np.array(xs,float); ys=np.array(ys,float); h=np.diff(xs); d=np.diff(ys)/h; m=np.zeros(len(xs)); m[0]=d[0]; m[-1]=d[-1]
    for i in range(1,len(xs)-1):
        if d[i-1]*d[i]>0: w1=2*h[i]+h[i-1]; w2=h[i]+2*h[i-1]; m[i]=(w1+w2)/(w1/d[i-1]+w2/d[i])
    x=np.clip(np.atleast_1d(np.asarray(x,float)),xs[0],xs[-1]); k=np.clip(np.searchsorted(xs,x,side='right')-1,0,len(h)-1); t=(x-xs[k])/h[k]
    return (2*t**3-3*t**2+1)*ys[k]+(t**3-2*t**2+t)*h[k]*m[k]+(-2*t**3+3*t**2)*ys[k+1]+(t**3-t**2)*h[k]*m[k+1]
def P_(t): return [list(a) for a in zip(*t)]
sst=lambda a,b,x: (lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
# ---------------------------------------------------------------- clipping of triangles (2D polygon seen along an axis)
def clip_half(V,a,b,keep):
    """V: list of polygons (n,k) with 2D in cols 0,1 ; keep left side (keep=1) or right side (-1) of a->b"""
    out=[]; ex,ey=b[0]-a[0],b[1]-a[1]
    for p in V:
        s=keep*(ex*(p[:,1]-a[1])-ey*(p[:,0]-a[0]))
        if (s>=-1e-9).all(): out.append(p); continue
        if (s<=1e-9).all(): continue
        q=[]; n=len(p)
        for i in range(n):
            j=(i+1)%n
            if s[i]>=0: q.append(p[i])
            if (s[i]>0)!=(s[j]>0) and abs(s[i]-s[j])>1e-12: t=s[i]/(s[i]-s[j]); q.append(p[i]+(p[j]-p[i])*t)
        if len(q)>2: out.append(np.array(q))
    return out
def ccw(pg):
    a=sum(pg[i][0]*pg[(i+1)%len(pg)][1]-pg[(i+1)%len(pg)][0]*pg[i][1] for i in range(len(pg))); return pg if a>0 else pg[::-1]
def inside(V,cv):
    for i in range(len(cv)):
        V=clip_half(V,cv[i],cv[(i+1)%len(cv)],1)
        if not V: break
    return V
def outside(V,cv):
    out=[]
    for i in range(len(cv)): a,b=cv[i],cv[(i+1)%len(cv)]; out+=clip_half(V,a,b,-1); V=clip_half(V,a,b,1)
    return out
COV={'winb','ws','rw','roofb','gr','rb','tl','tls'}
def clipx(V,x,keep):     # keep>0: part with x greater
    out=[]
    for p in V:
        d=keep*(p[:,2]-x)
        if (d>=-1e-9).all(): out.append(p); continue
        if (d<=1e-9).all(): continue
        q=[]; n=len(p)
        for i in range(n):
            j=(i+1)%n
            if d[i]>=0: q.append(p[i])
            if (d[i]>0)!=(d[j]>0) and abs(d[i]-d[j])>1e-12: t=d[i]/(d[i]-d[j]); q.append(p[i]+(p[j]-p[i])*t)
        if len(q)>2: out.append(np.array(q))
    return out
def pip(P,pg):
    r=np.zeros(len(P),bool); n=len(pg)
    for i in range(n):
        (x0,y0),(x1,y1)=pg[i],pg[(i+1)%n]
        if y0==y1: continue
        r^=((y0>P[:,1])!=(y1>P[:,1]))&(P[:,0]<(x1-x0)*(P[:,1]-y0)/(y1-y0)+x0)
    return r
class Car:
    def __init__(s,**k): s.__dict__.update(k); s.parts=[]; s.cov=[]; s.build(); s.bvh=BVHTree.FromPolygons(s.T[:,:,:3].reshape(-1,3).tolist(),[(3*i,3*i+1,3*i+2) for i in range(len(s.T))])
    # ---- body surface
    def build(s):
        L=s.L; W=s.W/2; x=np.unique(np.round(np.concatenate([[0,.012,.04,.09,.16],np.linspace(.25,L-.25,s.__dict__.get('ns',40)),[L-.16,L-.09,L-.04,L-.012,L]]),4))
        zt=pch(*P_(s.top),x); zs=pch(*P_(s.belt),x); zb=pch(*P_(s.bot),x); w=pch(*P_(s.wid),x)*W; wr=pch(*P_(s.roof),x)*W
        rows=[]
        for i in range(len(x)):
            h=zs[i]-zb[i]; g=zt[i]-zs[i]; cr=min(.075,g*.75) if g<.35 else .085; ze=zt[i]-cr
            e=1-.55*(1-min(x[i],.09)/.09)**2*.10-.10*(1-min(L-x[i],.09)/.09)**2*.55; W_=w[i]*e; R_=wr[i]*e
            p=[(0,zb[i]),(W_*.5,zb[i]),(W_*.84,zb[i]),(W_*.925,zb[i]+.03),(W_*.955,zb[i]+h*.14),(W_*.972,zb[i]+h*.30),(W_*.985,zb[i]+h*.48),(W_*.998,zb[i]+h*.64),(W_,zb[i]+h*.74),(W_*.995,zb[i]+h*.83),(W_*.982,zb[i]+h*.92),(W_*.962,zs[i]-.004),(W_*.944,zs[i]+g*.03+.004)]
            y0,z0=p[-1]
            for t in(.25,.5,.75,.93): b=.028*4*t*(1-t)*min(1,g/.4); p.append((y0+(R_-y0)*t+b,z0+(ze-z0)*t))
            p+=[(R_*.985,ze+cr*.30),(R_*.93,ze+cr*.55),(R_*.80,ze+cr*.76),(R_*.55,ze+cr*.91),(R_*.28,ze+cr*.98),(0,zt[i])]
            rows.append(np.array(p))
        K=len(rows[0]); V=[]; 
        def add(xx,p): k=len(V); V.extend([(xx,a,b) for a,b in p]); return k
        st=[]
        for q in(0,.25,.5,.75,.92): st.append(add(x[0],[(a*q,b) for a,b in rows[0]]))
        for i in range(len(x)): st.append(add(x[i],rows[i]))
        for q in(.92,.75,.5,.25,0): st.append(add(x[-1],[(a*q,b) for a,b in rows[-1]]))
        V=np.array(V); Wd=np.maximum(pch(*P_(s.wid),V[:,0])*W,.1); a=np.abs(V[:,1])/Wd; xo=V[:,0].copy()
        # plan curve, rake and nose shape
        ff=1-sst(0,s.__dict__.get('fl',1.0),xo); fr=1-sst(0,s.__dict__.get('rl',.8),L-xo)
        V[:,0]+=ff*(s.sf*a**s.__dict__.get('pf',2.4)+pch(*P_(s.nose),V[:,2])); V[:,0]-=fr*(s.sr*a**s.__dict__.get('pr',2.6)+pch(*P_(s.tail),V[:,2]))
        if s.__dict__.get('sculpt'): V=s.sculpt(V,xo,a,W)
        F_=[]
        for i in range(len(st)-1):
            for k in range(K-1): F_.append((st[i]+k,st[i]+k+1,st[i+1]+k+1,st[i+1]+k))
        n=len(V); V2=V*[1,-1,1]; Fm=F_+[tuple(v+n for v in f[::-1]) for f in F_]
        me=bpy.data.meshes.new('body'); me.from_pydata(np.concatenate([V,V2]).tolist(),[],Fm); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=.0004); bmesh.ops.dissolve_degenerate(bm,dist=1e-5,edges=bm.edges[:]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); bm.to_mesh(me); bm.free()
        ob=bpy.data.objects.new('body',me); col.objects.link(ob); md=ob.modifiers.new('s','SUBSURF'); md.levels=md.render_levels=1; dg=bpy.context.evaluated_depsgraph_get(); ev=ob.evaluated_get(dg).to_mesh(); ev.calc_loop_triangles()
        co=np.array([v.co[:] for v in ev.vertices]); no=np.array([v.normal[:] for v in ev.vertices]); tr=np.array([t.vertices[:] for t in ev.loop_triangles])
        c=co[tr].mean(1); fn=np.cross(co[tr[:,1]]-co[tr[:,0]],co[tr[:,2]]-co[tr[:,0]]); 
        if (fn*(c-co.mean(0))).sum()<0: tr=tr[:,::-1]; no=-no
        bpy.data.objects.remove(ob); s.T=np.concatenate([co[tr],no[tr]],2)      # tris,3,(pos,nrm)
        s.fn=np.cross(s.T[:,1,:3]-s.T[:,0,:3],s.T[:,2,:3]-s.T[:,0,:3]); a=np.linalg.norm(s.fn,axis=1); s.T=s.T[a>1e-9]; s.fn=s.fn[a>1e-9]/a[a>1e-9][:,None]
    AX={'side':(0,2,1),'front':(1,2,0),'top':(0,1,2)}
    def sel(s,view,side,xr,zr=None,lim=.12):
        u,v,w=s.AX[view]; n=s.fn[:,w]; c=s.T[:,:,:3]; m=(c[:,:,0].max(1)>xr[0])&(c[:,:,0].min(1)<xr[1])
        m&=(n*side>lim)
        if view=='side': m&=c[:,:,1].mean(1)*side>0
        if zr: m&=(c[:,:,2].max(1)>zr[0])&(c[:,:,2].min(1)<zr[1])
        return m
    def polys(s,T,view):
        u,v,w=s.AX[view]; return [np.concatenate([t[:,[u,v]],t],1) for t in T]
    def emit(s,name,polys,m,off=0,skirt=False,flat=False):
        if not polys: return
        vs=[];ns=[];fs=[]; idx={}
        for p in polys:
            f=[]
            for r in p:
                k=(round(r[2],4),round(r[3],4),round(r[4],4))
                if k not in idx: idx[k]=len(vs); n=r[5:8]/max(np.linalg.norm(r[5:8]),1e-9); vs.append(r[2:5]+n*off); ns.append(n)
                f.append(idx[k])
            g=[f[i] for i in range(len(f)) if f[i]!=f[i-1]]
            if len(set(g))>2 and len(set(g))==len(g): fs.append(tuple(g))
        if skirt:
            e={}
            for f in fs:
                for i in range(len(f)): a,b=f[i],f[(i+1)%len(f)]; e[(a,b)]=1
            n0=len(vs); vs0=list(vs); mp={}
            for (a,b) in list(e):
                if (b,a) in e: continue
                q=[]
                for k in(a,b):
                    vs.append(vs0[k]); ns.append(None); q.append(len(vs)-1)
                for k in(b,a): vs.append(vs0[k]-ns[k]*(off+.002)); ns.append(None); q.append(len(vs)-1)
                d=np.cross(vs[q[1]]-vs[q[0]],vs[q[3]]-vs[q[0]]); d=d/max(np.linalg.norm(d),1e-9)
                for k in q: ns[k]=-d
                fs.append((q[0],q[3],q[2],q[1]))
        s.parts.append((name,np.array(vs),np.array(ns),fs,m))
    def patch(s,name,view,side,poly,m,off=.0015,xr=(-1,9),zr=None,lim=.12,both=True,skirt=False,xc=None,hole=None):
        """a piece that follows the body, seen along an axis and cut to an outline"""
        pg=[tuple(p) for p in poly]; tri=tessellate_polygon([[Vector((p[0],p[1],0)) for p in pg]]); cv=[ccw([pg[i] for i in t]) for t in tri]
        sides=(side,) if not both or view!='side' else (1,-1); 
        for sd in sides:
            sm=s.sel(view,sd,xr,zr,lim); T=s.polys(s.T[sm],view); out=[]; 
            if name in COV: s.cov.append((view,sm,pg,both and view!='side',xc))
            mr=(1,-1) if both and view in('front','top') else (1,)
            for q in mr:
                for c in cv:
                    cc=ccw([(a*q,b) if view=='front' else (a,b*q) for a,b in c]) if q<0 else c
                    x0,x1=min(p[0] for p in cc),max(p[0] for p in cc); y0,y1=min(p[1] for p in cc),max(p[1] for p in cc)
                    out+=inside([t for t in T if t[:,0].max()>x0 and t[:,0].min()<x1 and t[:,1].max()>y0 and t[:,1].min()<y1],cc)
            if hole:
                for t in tessellate_polygon([[Vector((p[0],p[1],0)) for p in hole]]): out=outside(out,ccw([hole[i] for i in t]))
            if xc:
                for v_,kp in xc: out=clipx(out,v_,kp)
            s.emit(name,out,m,off,skirt)
    def line(s,name,view,side,pts,w,m,off=.0012,closed=False,**k):
        pts=[np.array(p,float) for p in pts]; n=len(pts)
        for i in range(n if closed else n-1):
            a,b=pts[i],pts[(i+1)%n]; d=b-a; l=np.linalg.norm(d); d/=l; t=np.array([-d[1],d[0]])*w/2; e=d*w*.35; s.patch(name,view,side,[a-e-t,b+e-t,b+e+t,a-e+t],m,off,**k)
    def hit(s,o,d):
        h=s.bvh.ray_cast(Vector(o),Vector(d))[0]; return None if h is None else np.array(h)
    def snapx(s,v,d,base):     # put a flat badge on the curved nose (d=-1) or tail (d=1)
        for i in range(len(v)):
            h=s.hit((-3 if d<0 else 9,v[i,1],v[i,2]),(1 if d<0 else -1,0,0))
            if h is not None: v[i,0]=h[0]+d*abs(v[i,0]-base)
        return v
    def rail(s,y,x0,x1,m='alloy',h=.035):
        v=[];f=[]; X=np.linspace(x0,x1,13)
        for i,x in enumerate(X):
            z=s.hit((x,y,3),(0,0,-1))[2]; u=h*min(1,min(i,12-i)/1.2)
            for a,b in((-.016,u-.012),(-.012,u+.014),(.012,u+.014),(.016,u-.012)): v.append((x,y+a,z+b))
        for i in range(12):
            for k in range(4): f.append((4*i+k,4*i+(k+1)%4,4*i+4+(k+1)%4,4*i+4+k))
        s.parts.append(('rail',np.array(v),None,f,m))
    def finish(s,paint): s.paint=paint
    def finish2(s):
        """painted shell with the wheel arches cut out"""
        T=s.T; keep=np.ones(len(T),bool); P=[]; paint=s.paint; V=T[:,:,:3]
        for view,sm,pg,mir,xc in s.cov:
            u,v_,_=s.AX[view]; q=V[:,:,[u,v_]].reshape(-1,2); a=pip(q,pg)
            if mir: q2=q*([-1,1] if view=='front' else [1,-1]); a|=pip(q2,pg)
            a=a.reshape(-1,3).all(1)&sm
            if xc:
                for x_,k_ in xc: a&=(k_*(V[:,:,0]-x_)>=0).all(1)
            keep&=~a
        for wx in(s.fo,s.fo+s.wb):
            r=s.ar; cv=[(wx+r*math.cos(a),s.wr+r*math.sin(a)) for a in np.linspace(0,2*math.pi,25)[:-1]]; c=T[:,:,:3]
            near=keep&(np.abs(c[:,:,1]).min(1)>.50)&(c[:,:,0].max(1)>wx-r-.01)&(c[:,:,0].min(1)<wx+r+.01)&(c[:,:,2].min(1)<s.wr+r+.01)&keep; keep&=~near; P+=outside(s.polys(T[near],'side'),cv)
            for sd in(1,-1):         # dark inside of the arch
                v=[];f=[];A=np.linspace(-.35,math.pi+.35,17)
                for a in A:
                    for y in(.52,s.W/2-.035): v.append((wx+(r+.004)*math.cos(a),sd*y,max(s.wr+(r+.004)*math.sin(a),.2)))
                k=len(v); 
                for i in range(len(A)-1): q=(2*i,2*i+1,2*i+3,2*i+2); f.append(q if sd>0 else q[::-1])
                v+=[(wx,sd*.52,s.wr)]; 
                for i in range(len(A)-1): q=(k,2*i,2*i+2); f.append(q if sd>0 else q[::-1])
                s.parts.append(('well',np.array(v),None,f,'clad'))
        low=(s.fn[:,2]<-.75)&(T[:,:,2].max(1)<.42); P=s.polys(T[keep&~low],'side')+P; s.emit('body',P,paint); s.emit('under',s.polys(T[keep&low],'side'),'clad')
    def rbox(s,name,c,d,m,r=.02,seg=2,rot=0):
        me=bpy.data.meshes.new(name); bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=d,verts=bm.verts[:]); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(r,min(d)*.45),segments=seg,affect='EDGES',profile=.5)
        if rot: bmesh.ops.rotate(bm,matrix=Matrix.Rotation(rot,3,'Z'),verts=bm.verts[:])
        s.parts.append((name,np.array([v.co[:] for v in bm.verts])+np.array(c),None,[tuple(v.index for v in f.verts) for f in (bm.verts.index_update() or bm.faces)],m)); bm.free()
    def wheels(s,R_,rim,w,spokes,style,al='alloy',al2='carblk'):
        for wx in(s.fo,s.fo+s.wb):
            for sd in(1,-1):
                yo=s.W/2-.028; c=(wx,sd*yo,s.wr); n=30
                def lat(nm,prof,m,n=n,cap=False):
                    v=[];f=[]
                    for r,y in prof:
                        for i in range(n): a=2*math.pi*i/n; v.append((c[0]+r*math.cos(a),sd*(yo-y),c[2]+r*math.sin(a)))
                    for j in range(len(prof)-1):
                        for i in range(n): q=(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i); f.append(q if sd>0 else q[::-1])
                    s.parts.append((nm,np.array(v),'smooth',f,m))
                lat('tyre',[(R_-.012,w),(R_,w-.03),(R_,.03),(R_-.012,.008),(R_-.05,-.002),(rim+.012,.004),(rim-.004,.014)],'tyre')
                lat('rim',[(rim+.004,.010),(rim-.012,.014),(rim-.022,.05),(rim-.03,.15)],al)
                lat('drum',[(rim-.03,.10),(.02,.10)],'clad',18)
                lat('disc',[(rim*.72,.092),(rim*.70,.088),(.07,.088)],'steel',20)
                lat('hub',[(.075,.05),(.072,.026),(.05,.02),(.004,.018)],al,14)
                v=[];f=[]
                def sp(a0,a1,r0,r1,w0,w1,m,d=.0):       # one spoke: tapered bar
                    v=[];f=[]
                    for r,a,hw,y in((r0,a0,w0,.030+d),(r1,a1,w1,.018+d)):
                        ca,sa=math.cos(a),math.sin(a)
                        for q,yy in((-hw,y+.035),(-hw*.8,y),(hw*.8,y),(hw,y+.035)): v.append((c[0]+r*ca-q*sa,sd*(yo-yy),c[2]+r*sa+q*ca))
                    for k in range(3): q=(k,k+1,k+5,k+4); f.append(q if sd<0 else q[::-1])
                    s.parts.append(('spoke',np.array(v),None,f,m))
                for i in range(spokes):
                    a=2*math.pi*i/spokes+.3
                    if style=='twin': sp(a-.10,a-.20,.055,rim-.008,.016,.017,al); sp(a+.10,a+.20,.055,rim-.008,.016,.017,al)
                    elif style=='aero': sp(a,a+sd*.34,.05,rim-.006,.030,.060,al2); sp(a,a+sd*.30,.05,rim-.010,.013,.022,al,-.004)
                    elif style=='y': sp(a,a,.05,rim*.6,.024,.020,al); sp(a,a-.17,rim*.55,rim-.008,.014,.018,al); sp(a,a+.17,rim*.55,rim-.008,.014,.018,al)
                    else: sp(a,a,.055,rim-.008,.030,.026,al)
    def mirror_(s,x,z,m,y=None):
        for sd in(1,-1):
            y_=(y or s.W/2)+.085; s.rbox('mir',(x,sd*y_,z),(.12,.21,.135),m,.045,3); s.rbox('mirg',(x+.062,sd*y_,z+.002),(.004,.17,.10),'mirrorc',.001,1); s.rbox('mira',(x+.02,sd*(y_-.12),z-.05),(.07,.10,.035),'carblk',.012,1)
    def text(s,t,size,c,view,m,depth=.004,sp=1.0,snap=False):
        cu=bpy.data.curves.new('t','FONT'); cu.body=t; cu.size=size; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=depth/2; cu.resolution_u=2; cu.space_character=sp
        ob=bpy.data.objects.new('t',cu); col.objects.link(ob); me=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); v=np.array([q.co[:] for q in me.vertices]); f=[tuple(p.vertices) for p in me.polygons]; bpy.data.objects.remove(ob)
        # view 'front': read from the front (looking along +x)  'rear': read from behind
        q=np.stack([-v[:,2],-v[:,0],v[:,1]],1) if view=='front' else np.stack([v[:,2],v[:,0],v[:,1]],1); q=q+np.array(c)
        if snap: q=s.snapx(q,-1 if view=='front' else 1,c[0]-(depth/2+.001)*(-1 if view=='front' else 1))
        s.parts.append(('txt',q,None,f,m))
    def place(s,px,py,ang,pz=0):
        """metres -> feet, front of the car at (px,py) looking along ang (degrees)"""
        s.finish2(); a=math.radians(ang); ca,sa=math.cos(a),math.sin(a); k=1/.3048
        for nm,v,n,f,m in s.parts:
            x,y,z=v[:,0],v[:,1],v[:,2]; q=np.stack([px+(-x*ca+y*sa)*k,py+(-x*sa-y*ca)*k,pz+z*k],1)     # front points along +ang
            ob=mesh('car_'+nm,q.tolist(),f,m,n is not None)
            if isinstance(n,np.ndarray): r=np.stack([-n[:,0]*ca+n[:,1]*sa,-n[:,0]*sa-n[:,1]*ca,n[:,2]],1); ob.data.normals_split_custom_set_from_vertices(r.tolist())
def cmat():
    M.update(p_white=mat('p_white',(.80,.79,.77),.22,coat=1),p_maroon=mat('p_maroon',(.062,.0040,.0095),.20,.35,coat=1),
     cglass=mat('cglass',(.010,.012,.014),.04,coat=1),carblk=mat('carblk',(.010,.010,.011),.10,coat=.8),clad=mat('clad',(.016,.016,.017),.62),tyre=mat('tyre',(.014,.014,.015),.82),alloy=mat('alloy',(.55,.55,.56),.22,1),lampc=mat('lampc',(.20,.21,.23),.10,.6,coat=1),
     drl=mat('drl',emit=(1,.97,.92),es=9),tail=mat('tail',(.16,.003,.004),.12,coat=1,emit=(1,.01,.008),es=.12),tailb=mat('tailb',emit=(1,.022,.012),es=3),mirrorc=mat('mirrorc',(.5,.52,.55),.05,1),nplate=mat('nplate',(.82,.82,.80),.5),npink=mat('npink',(.02,.02,.02),.6),grn=mat('grn',(.02,.22,.07),.5),fogl=mat('fogl',(.6,.6,.6),.1,.8))
def plate(c,x,z,view,txt,ev=False,h=.115,w=.5):
    d=-1 if view=='front' else 1; c.rbox('np',(x,0,z),(.008,w,h),'grn' if ev else 'nplate',.003,1); c.text(txt,.085,(x+d*.006,0,z-.002),view,'nplate' if ev else 'npink',.003,1.1)
# ---------------------------------------------------------------- the four cars
def xev9e():
    c=Car(L=4.789,W=1.907,fo=.905,wb=2.775,wr=.372,ar=.415,sf=.40,sr=.30,pf=2.6,ns=25,
     top=[(0,.985),(.10,1.012),(.35,1.055),(.75,1.10),(1.15,1.145),(1.35,1.235),(1.7,1.435),(2.0,1.585),(2.3,1.665),(2.65,1.692),(3.1,1.668),(3.5,1.595),(3.9,1.48),(4.25,1.345),(4.5,1.262),(4.63,1.245),(4.70,1.215),(4.789,1.14)],
     belt=[(0,.90),(.35,.965),(.75,1.0),(1.2,1.035),(2.0,1.055),(3.0,1.09),(3.8,1.135),(4.4,1.14),(4.789,1.06)], bot=[(0,.27),(.5,.215),(1.5,.21),(3.4,.21),(4.3,.26),(4.789,.36)],
     wid=[(0,.965),(.5,.985),(.95,1.0),(1.8,.972),(2.7,.972),(3.4,.99),(3.75,1.0),(4.3,.985),(4.789,.955)], roof=[(0,.90),(.5,.90),(1.15,.86),(1.6,.74),(2.1,.665),(2.8,.655),(3.4,.64),(3.9,.66),(4.4,.76),(4.789,.80)],
     nose=[(.2,.10),(.36,.04),(.6,.012),(.85,.0),(.98,.0),(1.1,.02)], tail=[(.2,.12),(.5,.05),(.75,.0),(1.0,.03),(1.2,.0)])
    c.finish('p_white')
    c.patch('roofb','top',1,[(1.30,0),(1.30,.75),(2.02,.63),(2.75,.64),(3.6,.60),(4.02,.60),(4.02,0)],'carblk',.001,lim=.15)
    win=[(1.40,1.105),(1.78,1.345),(2.08,1.50),(2.40,1.572),(2.75,1.590),(3.15,1.562),(3.5,1.492),(3.85,1.385),(4.06,1.295),(3.98,1.215),(3.80,1.195),(3.0,1.135),(2.2,1.102)]
    c.patch('winb','side',1,[(1.34,1.088),(1.74,1.350),(2.06,1.522),(2.40,1.596),(2.75,1.614),(3.16,1.586),(3.52,1.514),(3.88,1.405),(4.12,1.295),(4.02,1.196),(3.81,1.175),(3.0,1.117),(2.2,1.084)],'carblk',.0012,lim=.2,hole=win); c.patch('win','side',1,win,'cglass',.0024,lim=.2)
    for a,b in(((2.60,1.115),(2.72,1.60)),((3.52,1.17),(3.58,1.49))): c.line('pil','side',1,[a,b],.055,'carblk',.0034,lim=.2)
    c.patch('ws','front',-1,[(0,1.150),(.70,1.130),(.575,1.560),(0,1.615)],'cglass',.0024,xr=(1.05,2.25),lim=.1); c.patch('rw','top',1,[(3.62,0),(3.62,.52),(4.28,.60),(4.36,0)],'cglass',.0024,lim=.1)
    # closed face: light line across the bonnet edge that turns down on both sides, triangular lamps
    c.line('lb','front',-1,[(0,.955),(.40,.950),(.70,.925),(.83,.885)],.016,'drl',.004,xr=(-1,1)); c.line('lb2','front',-1,[(0,.928),(.40,.923),(.70,.898),(.80,.872)],.034,'carblk',.002,xr=(-1,1))
    c.patch('hl','front',-1,[(.60,.80),(.845,.865),(.90,.70),(.84,.48),(.775,.47),(.755,.62)],'carblk',.003,xr=(-1,1.1)); c.line('hd','front',-1,[(.83,.865),(.765,.665),(.775,.49)],.022,'drl',.005,xr=(-1,1.1)); c.patch('hl2','front',-1,[(.79,.78),(.85,.80),(.875,.70),(.83,.62),(.785,.66)],'lampc',.0045,xr=(-1,1.1))
    c.patch('lg','front',-1,[(0,.30),(.70,.30),(.80,.46),(.62,.415),(0,.415)],'clad',.004,xr=(-1,1)); c.line('lgl','front',-1,[(0,.425),(.60,.425),(.75,.47)],.010,'alloy',.005,xr=(-1,1))
    for q in(1,-1): c.line('logo','front',-1,[(q*.012,.835),(q*.055,.878),(q*.078,.855),(q*.052,.832),(q*.030,.854)],.009,'alloy',.004,xr=(-1,1.0),both=False)
    c.line('bon','top',1,[(.16,.40),(.5,.62),(1.12,.74)],.006,'npink',.0015,lim=.3); c.line('bon2','front',-1,[(0,.985),(.5,.972),(.80,.93)],.005,'npink',.0015,xr=(-1,1))
    # sides: gloss black cladding round the wheels and along the sill
    for wx in(c.fo,c.fo+c.wb):
        A=np.linspace(math.pi*1.06,-.06*math.pi,15); r0,r1=c.ar-.002,c.ar+.062; c.patch('arch','side',1,[(wx+r0*math.cos(a),c.wr+r0*math.sin(a)) for a in A]+[(wx+r1*math.cos(a),c.wr+r1*math.sin(a)) for a in A[::-1]],'carblk',.012,skirt=True,lim=.05)
    c.patch('sill','side',1,[(c.fo+.44,.20),(c.fo+c.wb-.44,.20),(c.fo+c.wb-.46,.40),(c.fo+c.wb-.75,.36),(c.fo+.75,.345),(c.fo+.46,.38)],'carblk',.010,skirt=True,lim=.02); c.line('slv','side',1,[(c.fo+.80,.375),(c.fo+c.wb-.80,.39)],.012,'alloy',.006,lim=.02)
    for p in([(1.42,1.08),(1.40,.80),(1.52,.40)],[(2.64,1.10),(2.66,.70),(2.64,.39)],[(3.56,1.15),(3.50,.95),(3.32,.72),(3.22,.42)]): c.line('gap','side',1,p,.006,'npink',.0013,lim=.1)
    for x,z in((2.42,.965),(3.36,.995)): c.line('hdl','side',1,[(x-.09,z),(x+.09,z+.004)],.026,'alloy',.0022,lim=.1)
    c.line('crs','side',1,[(1.25,.93),(2.4,.91),(3.4,.94),(4.1,1.02)],.004,'carblk',.0006,lim=.1) if 0 else None
    # tail: one long red light that turns down at the ends
    c.line('tb','front',1,[(0,1.045),(.60,1.045),(.80,1.015)],.026,'tailb',.004,xr=(3.8,9)); c.patch('tl','front',1,[(0,1.075),(.62,1.075),(.99,1.035),(.99,.79),(.83,.72),(.79,.80),(.79,.985),(0,1.015)],'tail',.0025,xr=(3.8,9),lim=.02,xc=[(4.36,1)]); c.line('tb2','front',1,[(.80,1.015),(.838,.93),(.838,.77)],.022,'tailb',.0045,xr=(3.8,9))
    c.patch('rb','front',1,[(0,.34),(.80,.34),(.99,.36),(.99,.60),(.66,.60),(.58,.52),(0,.52)],'carblk',.004,xr=(3.8,9),lim=.02,xc=[(4.30,1)]); c.line('rgap','front',1,[(0,.975),(.74,.975),(.72,.64),(.6,.56),(0,.56)],.006,'npink',.0013,xr=(3.8,9)); c.line('spl','top',1,[(4.40,0),(4.40,.55),(4.30,.72)],.03,'carblk',.004,lim=.2)
    c.mirror_(1.62,1.145,'carblk',.80); c.wheels(.372,.262,.235,5,'aero'); plate(c,-.014,.53,'front','XEV 9e',True); plate(c,c.L-.008,.80,'rear','XEV 9e',True); return c
def suvbase(c,win,winb,pil,gaps,hd,archm='clad',archw=.05,sill=.34):
    c.patch('winb','side',1,winb,'carblk',.0012,lim=.2,hole=win); c.patch('win','side',1,win,'cglass',.0024,lim=.2)
    for a,b,w_ in pil: c.line('pil','side',1,[a,b],w_,'carblk',.0034,lim=.2)
    for p in gaps: c.line('gap','side',1,p,.006,'npink',.0013,lim=.1)
    for x,z in hd: c.line('hdl','side',1,[(x-.085,z),(x+.085,z+.004)],.032,'chrome' if archm=='clad' else 'alloy',.012,lim=.1,skirt=True)
    if archw:
        for wx in(c.fo,c.fo+c.wb):
            A=np.linspace(math.pi*1.06,-.06*math.pi,15); r0,r1=c.ar-.002,c.ar+archw; c.patch('arch','side',1,[(wx+r0*math.cos(a),c.wr+r0*math.sin(a)) for a in A]+[(wx+r1*math.cos(a),c.wr+r1*math.sin(a)) for a in A[::-1]],archm,.011,skirt=True,lim=.05)
        c.patch('sill','side',1,[(c.fo+c.ar,.18),(c.fo+c.wb-c.ar,.18),(c.fo+c.wb-c.ar-.03,sill),(c.fo+c.ar+.03,sill)],archm,.010,skirt=True,lim=.02)
def xuv700():
    c=Car(L=4.695,W=1.89,fo=.90,wb=2.75,wr=.372,ar=.418,sf=.36,sr=.24,ns=25,
     top=[(0,1.00),(.08,1.06),(.3,1.10),(.7,1.135),(1.12,1.17),(1.30,1.25),(1.62,1.46),(1.9,1.62),(2.15,1.70),(2.6,1.745),(3.2,1.755),(3.8,1.735),(4.22,1.69),(4.38,1.60),(4.50,1.38),(4.60,1.18),(4.695,1.06)],
     belt=[(0,.93),(.3,1.0),(.7,1.035),(1.2,1.065),(2.0,1.085),(3.0,1.115),(3.5,1.15),(4.0,1.175),(4.5,1.15),(4.695,1.0)], bot=[(0,.28),(.5,.22),(1.5,.21),(3.4,.21),(4.2,.25),(4.695,.34)],
     wid=[(0,.965),(.5,.985),(.9,1.0),(1.8,.972),(2.7,.975),(3.3,.99),(3.65,1.0),(4.2,.985),(4.695,.95)], roof=[(0,.90),(.5,.90),(1.12,.87),(1.6,.77),(2.1,.71),(2.8,.705),(3.8,.69),(4.3,.70),(4.55,.80),(4.695,.84)],
     nose=[(.2,.10),(.4,.03),(.6,.0),(.9,.0),(1.1,.03)], tail=[(.2,.10),(.45,.02),(.7,.0),(1.0,.02),(1.2,.06),(1.7,.02)])
    c.finish('p_white')
    suvbase(c,[(1.36,1.13),(1.72,1.375),(2.0,1.535),(2.3,1.602),(2.8,1.628),(3.5,1.622),(4.0,1.585),(4.22,1.50),(4.16,1.30),(3.86,1.235),(3.4,1.20),(3.2,1.165),(2.2,1.135)],
     [(1.30,1.113),(1.68,1.378),(1.98,1.556),(2.3,1.626),(2.8,1.652),(3.5,1.646),(4.02,1.608),(4.26,1.505),(4.19,1.283),(3.87,1.215),(3.4,1.18),(3.2,1.147),(2.2,1.117)],
     [((2.50,1.14),(2.60,1.64),.06),((3.40,1.19),(3.47,1.63),.07)],[[(1.40,1.10),(1.38,.80),(1.50,.36)],[(2.54,1.12),(2.56,.7),(2.54,.36)],[(3.44,1.18),(3.40,1.0),(3.24,.74),(3.14,.40)]],[(2.32,.985),(3.26,1.02)])
    c.line('chrw','side',1,[(1.30,1.108),(2.2,1.112),(3.2,1.142),(3.42,1.176),(3.88,1.21)],.012,'chrome',.004,lim=.15)
    c.patch('ws','front',-1,[(0,1.185),(.72,1.160),(.60,1.585),(0,1.645)],'cglass',.0024,xr=(1.0,2.15),lim=.1); c.patch('rw','front',1,[(0,1.25),(.66,1.26),(.585,1.60),(0,1.625)],'cglass',.0024,xr=(3.9,9),lim=.1); c.line('rsp','top',1,[(4.27,0),(4.27,.50),(4.18,.62)],.07,'carblk',.010,lim=.3,skirt=True)
    # six upright double slats, C-shaped lamps that run down into the bumper
    c.patch('gr','front',-1,[(0,.66),(.50,.66),(.60,.78),(.585,.955),(0,.965)],'carblk',.003,xr=(-1,1)); 
    for k in range(6):
        for q in(-.013,.013): x=(k-2.5)*.165+q; c.line('sl','front',-1,[(x,.70),(x,.945)],.012,'alloy',.008,xr=(-1,1),both=False,skirt=True)
    c.patch('hl','front',-1,[(.60,.80),(.60,.955),(.80,.985),(.925,.965),(.925,.90),(.85,.80)],'lampc',.003,xr=(-1,1.25),lim=.05); c.line('cd','front',-1,[(.66,.958),(.83,.955),(.80,.84),(.735,.70),(.74,.52),(.70,.47)],.026,'drl',.005,xr=(-1,1.25),lim=.05); c.patch('ck','front',-1,[(.66,.78),(.78,.80),(.78,.45),(.64,.43),(.70,.55),(.70,.70)],'carblk',.0025,xr=(-1,1.1))
    c.patch('lg','front',-1,[(0,.32),(.72,.32),(.82,.44),(.62,.50),(0,.50)],'clad',.004,xr=(-1,1)); c.line('skf','front',-1,[(0,.335),(.62,.335),(.74,.40)],.045,'alloy',.008,xr=(-1,1),skirt=True)
    for q in(1,-1): c.line('logo','front',-1,[(q*.010,.80),(q*.062,.862),(q*.088,.83),(q*.055,.79)],.012,'alloy',.012,xr=(-1,1),both=False)
    c.line('bon','top',1,[(.14,.40),(.5,.64),(1.10,.76)],.006,'npink',.0015,lim=.3)
    # arrow-head tail lamps
    c.patch('tl','front',1,[(.40,1.015),(.80,1.095),(1.0,1.10),(1.0,.925),(.80,.91)],'tail',.003,xr=(3.9,9),lim=.02,xc=[(4.42,1)]); c.patch('tls','side',1,[(4.10,1.095),(4.60,1.10),(4.60,.925),(4.36,.93)],'tail',.003,lim=.05,xc=[(4.42,-1)]); c.line('tb','front',1,[(.45,1.012),(.88,1.095)],.020,'tailb',.005,xr=(3.9,9),lim=.05); c.line('tb','front',1,[(.88,.955),(.60,1.00)],.018,'tailb',.005,xr=(3.9,9),lim=.05)
    c.patch('rb','front',1,[(0,.32),(1.0,.32),(1.0,.50),(.70,.56),(0,.56)],'clad',.005,xr=(3.9,9),lim=.02,xc=[(4.25,1)]); c.line('skr','front',1,[(0,.40),(.58,.40),(.70,.46)],.05,'alloy',.009,xr=(3.9,9),skirt=True); c.line('rgap','front',1,[(0,1.22),(.70,1.215),(.80,1.12),(.74,.70),(.6,.60),(0,.60)],.006,'npink',.0013,xr=(3.9,9))
    for sd in(1,-1): c.rail(sd*.585,2.15,3.95)
    c.text('XUV700',.085,(c.L-.052,.50,.84),'rear','chrome',.006,1.1,snap=True); c.mirror_(1.60,1.165,'p_white',.82); c.wheels(.372,.245,.235,5,'twin'); plate(c,-.018,.575,'front','XUV 700'); plate(c,c.L-.006,.885,'rear','XUV 700'); return c
def hycross():
    c=Car(L=4.755,W=1.85,fo=.945,wb=2.85,wr=.352,ar=.398,sf=.38,sr=.24,ns=25,
     top=[(0,1.03),(.08,1.085),(.3,1.125),(.65,1.155),(1.0,1.185),(1.18,1.26),(1.50,1.46),(1.82,1.64),(2.10,1.725),(2.5,1.765),(3.1,1.785),(3.7,1.765),(4.2,1.715),(4.42,1.63),(4.55,1.40),(4.66,1.16),(4.755,1.02)],
     belt=[(0,.95),(.3,1.02),(.65,1.05),(1.1,1.075),(2.0,1.085),(3.0,1.11),(3.7,1.15),(4.2,1.17),(4.55,1.13),(4.755,.97)], bot=[(0,.26),(.5,.20),(1.5,.195),(3.5,.195),(4.3,.24),(4.755,.34)],
     wid=[(0,.965),(.5,.985),(.95,1.0),(1.8,.97),(2.8,.975),(3.4,.99),(3.8,1.0),(4.3,.985),(4.755,.95)], roof=[(0,.90),(.5,.90),(1.0,.88),(1.5,.79),(2.0,.73),(2.8,.725),(3.8,.71),(4.3,.71),(4.6,.80),(4.755,.84)],
     nose=[(.2,.09),(.4,.03),(.6,.0),(.95,.0),(1.12,.03)], tail=[(.2,.10),(.45,.02),(.75,.0),(1.0,.02),(1.2,.05),(1.7,.02)])
    c.finish('p_white')
    suvbase(c,[(1.24,1.14),(1.58,1.375),(1.90,1.555),(2.2,1.622),(2.8,1.650),(3.5,1.640),(4.02,1.588),(4.36,1.47),(4.24,1.335),(3.95,1.255),(3.55,1.185),(3.0,1.155),(2.1,1.135)],
     [(1.18,1.122),(1.54,1.378),(1.88,1.576),(2.2,1.646),(2.8,1.674),(3.5,1.664),(4.04,1.610),(4.42,1.475),(4.28,1.318),(3.97,1.236),(3.56,1.166),(3.0,1.137),(2.1,1.117)],
     [((2.46,1.14),(2.56,1.66),.06),((3.46,1.175),(3.53,1.65),.07)],[[(1.36,1.10),(1.34,.80),(1.46,.34)],[(2.50,1.12),(2.52,.7),(2.50,.34)],[(3.50,1.17),(3.48,1.0),(3.36,.74),(3.28,.38)]],[(2.28,.985),(3.32,1.015)])
    c.line('chrw','side',1,[(1.18,1.114),(2.1,1.109),(3.0,1.129),(3.56,1.158),(3.97,1.228)],.010,'chrome',.004,lim=.15)
    c.patch('ws','front',-1,[(0,1.205),(.73,1.180),(.615,1.605),(0,1.665)],'cglass',.0024,xr=(.95,2.1),lim=.1); c.patch('rw','front',1,[(0,1.27),(.655,1.275),(.59,1.60),(0,1.625)],'cglass',.0024,xr=(3.9,9),lim=.1); c.line('rsp','top',1,[(4.30,0),(4.30,.50),(4.20,.64)],.08,'p_white',.012,lim=.3,skirt=True)
    # big six-sided grille with a chrome edge, slim lamps with two blades
    g=[(0,.985),(.50,.975),(.66,.905),(.60,.70),(.40,.60),(0,.595)]; c.patch('grf','front',-1,[(0,1.0),(.515,.99),(.69,.91),(.62,.685),(.41,.58),(0,.575)],'chrome',.003,xr=(-1,1)); c.patch('gr','front',-1,g,'carblk',.006,xr=(-1,1))
    for r in range(5):
        z=.635+.07*r; hw=np.interp(z,[.6,.70,.905,.985],[.40,.60,.66,.50])-.04
        for k in range(-7,8):
            x=k*.085+(.0425 if r%2 else 0)
            if abs(x)+.035<hw: c.line('ms','front',-1,[(x-.030,z),(x,z+.018),(x+.030,z)],.008,'alloy',.0085,xr=(-1,1),both=False)
    c.patch('hl','front',-1,[(.62,.895),(.69,.985),(.925,1.045),(.925,.985),(.80,.90)],'lampc',.004,xr=(-1,1.3),lim=.05); c.line('cd','front',-1,[(.70,.975),(.90,1.025)],.015,'drl',.006,xr=(-1,1.3),lim=.05); c.line('cd','front',-1,[(.68,.915),(.82,.935)],.012,'drl',.006,xr=(-1,1.3),lim=.05)
    c.patch('lg','front',-1,[(0,.30),(.70,.30),(.82,.40),(.60,.46),(0,.46)],'clad',.004,xr=(-1,1)); c.patch('fg','front',-1,[(.68,.68),(.85,.74),(.875,.56),(.70,.50)],'carblk',.003,xr=(-1,1.1)); c.line('fgc','front',-1,[(.685,.69),(.70,.50),(.87,.555)],.014,'chrome',.005,xr=(-1,1.1)); c.line('skf','front',-1,[(0,.325),(.62,.325),(.75,.385)],.035,'alloy',.007,xr=(-1,1),skirt=True)
    c.line('bon','top',1,[(.14,.42),(.45,.64),(.98,.76)],.006,'npink',.0015,lim=.3); emblem(c,-.030,.80)
    c.patch('tl','front',1,[(.34,1.045),(.80,1.09),(1.0,1.095),(1.0,.955),(.80,.955)],'tail',.003,xr=(3.9,9),lim=.02,xc=[(4.48,1)]); c.patch('tls','side',1,[(4.10,1.07),(4.62,1.095),(4.62,.955),(4.40,.965)],'tail',.003,lim=.05,xc=[(4.48,-1)]); c.line('tb','front',1,[(.40,1.045),(.88,1.085)],.016,'tailb',.005,xr=(3.9,9),lim=.05); c.line('chr','front',1,[(0,1.02),(.40,1.02)],.030,'chrome',.004,xr=(3.9,9))
    c.patch('rb','front',1,[(0,.32),(1.0,.32),(1.0,.47),(.66,.52),(0,.52)],'clad',.005,xr=(3.9,9),lim=.02,xc=[(4.30,1)]); c.line('skr','front',1,[(0,.385),(.60,.385)],.05,'alloy',.009,xr=(3.9,9),skirt=True); c.line('rgap','front',1,[(0,1.235),(.70,1.235),(.78,1.08),(.74,.68),(.6,.57),(0,.57)],.006,'npink',.0013,xr=(3.9,9)); emblem(c,c.L-.028,.955,1)
    for sd in(1,-1): c.rail(sd*.60,2.10,3.90)
    c.text('HYCROSS',.062,(c.L-.042,.52,.79),'rear','chrome',.006,1.15,snap=True); c.text('INNOVA',.062,(c.L-.042,-.52,.79),'rear','chrome',.006,1.15,snap=True); c.mirror_(1.50,1.165,'p_white',.80); c.wheels(.352,.238,.225,5,'y'); plate(c,-.020,.525,'front','HYCROSS'); plate(c,c.L-.004,.80,'rear','HYCROSS'); return c
def emblem(c,x,z,d=-1,k=1.):
    for a,b,oy,oz in((.085,.056,0,0),(.030,.052,0,.002),(.058,.020,0,.022)):
        n=20; v=[];f=[]; t=.0075
        for i in range(n):
            q=2*math.pi*i/n
            for e in(-t,t): v.append((x+d*.008,(a+e)*math.cos(q)*k,z+(oz+(b+e)*math.sin(q))*k))
        for i in range(n): j=(i+1)%n; q=(2*i,2*i+1,2*j+1,2*j); f.append(q if d<0 else q[::-1])
        c.parts.append(('emb',c.snapx(np.array(v),d,x-d*.004),None,f,'chrome'))
def crysta():
    c=Car(L=4.735,W=1.83,fo=.92,wb=2.75,wr=.345,ar=.385,sf=.42,sr=.20,ns=25,
     top=[(0,1.00),(.08,1.055),(.3,1.12),(.6,1.175),(.95,1.225),(1.12,1.30),(1.45,1.51),(1.75,1.665),(2.05,1.74),(2.5,1.78),(3.1,1.795),(3.8,1.785),(4.3,1.755),(4.50,1.69),(4.60,1.45),(4.68,1.20),(4.735,1.04)],
     belt=[(0,.92),(.3,1.01),(.6,1.06),(1.0,1.09),(2.0,1.085),(3.0,1.10),(3.8,1.125),(4.3,1.14),(4.6,1.12),(4.735,.98)], bot=[(0,.25),(.5,.19),(1.5,.185),(3.5,.185),(4.3,.23),(4.735,.31)],
     wid=[(0,.965),(.5,.985),(.95,1.0),(1.8,.985),(2.8,.985),(3.4,.99),(3.8,.995),(4.3,.985),(4.735,.955)], roof=[(0,.89),(.5,.89),(.95,.88),(1.45,.81),(2.0,.76),(2.8,.755),(3.8,.745),(4.4,.75),(4.65,.83),(4.735,.86)],
     nose=[(.2,.08),(.4,.02),(.6,.0),(.85,.02),(1.0,.05),(1.12,.10)], tail=[(.2,.08),(.45,.01),(.75,.0),(1.0,.015),(1.2,.03),(1.75,.01)])
    c.finish('p_maroon')
    suvbase(c,[(1.16,1.155),(1.50,1.40),(1.80,1.575),(2.1,1.642),(2.8,1.668),(3.6,1.662),(4.20,1.632),(4.44,1.56),(4.46,1.35),(4.38,1.215),(3.80,1.180),(3.0,1.155),(2.1,1.140)],
     [(1.10,1.137),(1.46,1.403),(1.78,1.596),(2.1,1.666),(2.8,1.692),(3.6,1.686),(4.22,1.655),(4.48,1.57),(4.50,1.35),(4.41,1.196),(3.80,1.162),(3.0,1.137),(2.1,1.122)],
     [((2.40,1.145),(2.48,1.68),.06),((3.40,1.165),(3.44,1.675),.08),((4.02,1.19),(3.90,1.66),.10)],[[(1.30,1.11),(1.28,.80),(1.36,.30)],[(2.44,1.13),(2.45,.7),(2.44,.30)],[(3.42,1.15),(3.42,1.0),(3.30,.74),(3.22,.36)]],[(2.22,.985),(3.22,1.0)],archw=0)
    c.line('chrw','side',1,[(1.10,1.129),(2.1,1.114),(3.0,1.129),(3.8,1.154),(4.41,1.188)],.012,'chrome',.004,lim=.15); c.line('chs','side',1,[(1.36,.40),(3.20,.40)],.022,'chrome',.006,lim=.05)
    c.patch('ws','front',-1,[(0,1.245),(.735,1.215),(.635,1.620),(0,1.680)],'cglass',.0024,xr=(.88,2.0),lim=.1); c.patch('rw','front',1,[(0,1.25),(.70,1.255),(.64,1.63),(0,1.655)],'cglass',.0024,xr=(3.9,9),lim=.1); c.line('rsp','top',1,[(4.36,0),(4.36,.56),(4.28,.68)],.07,'p_maroon',.012,lim=.3,skirt=True)
    # wide grille with chrome bars that run into the lamps
    c.patch('grf','front',-1,[(0,.955),(.56,.945),(.60,.86),(.52,.60),(.40,.52),(0,.515)],'chrome',.003,xr=(-1,1.1)); c.patch('gr','front',-1,[(0,.935),(.535,.925),(.565,.86),(.49,.615),(.385,.545),(0,.54)],'carblk',.006,xr=(-1,1.1))
    for z,hw,t in((.885,.56,.026),(.80,.54,.026),(.715,.515,.014),(.645,.49,.014)): c.line('bar','front',-1,[(0,z),(hw-.03,z-.004)],t,'chrome',.012,xr=(-1,1.1),skirt=True)
    c.patch('hl','front',-1,[(.575,.80),(.565,.945),(.75,1.02),(.91,1.06),(.91,.97),(.78,.83)],'lampc',.004,xr=(-1,1.35),lim=.05); c.line('cd','front',-1,[(.60,.835),(.76,.855),(.87,.975)],.016,'drl',.006,xr=(-1,1.35),lim=.05); c.line('hc','front',-1,[(.57,.955),(.75,1.028),(.905,1.068)],.012,'chrome',.005,xr=(-1,1.35),lim=.05)
    c.patch('fg','front',-1,[(.60,.60),(.83,.70),(.87,.50),(.80,.34),(.56,.34)],'carblk',.003,xr=(-1,1.2)); c.patch('fgl','front',-1,[(.70,.50),(.745,.53),(.79,.50),(.79,.45),(.745,.42),(.70,.45)],'fogl',.006,xr=(-1,1.2)); c.line('fgc','front',-1,[(.60,.60),(.83,.70)],.014,'chrome',.005,xr=(-1,1.2)); c.patch('lg','front',-1,[(0,.30),(.52,.30),(.55,.42),(0,.42)],'clad',.004,xr=(-1,1))
    c.line('bon','top',1,[(.16,.42),(.45,.62),(.92,.76)],.006,'npink',.0015,lim=.3); emblem(c,-.034,.765)
    # tall tail lamps with a step towards the number plate
    c.patch('tl','front',1,[(.50,1.035),(.71,1.07),(.765,1.27),(1.0,1.27),(1.0,.90),(.78,.90),(.70,.965),(.50,.975)],'tail',.003,xr=(3.9,9),lim=.02,xc=[(4.52,1)]); c.patch('tls','side',1,[(4.44,1.17),(4.52,1.27),(4.66,1.27),(4.66,.90),(4.50,.90)],'tail',.003,lim=.05,xc=[(4.52,-1)]); c.line('tb','front',1,[(.54,1.005),(.79,1.02),(.815,1.22)],.018,'tailb',.005,xr=(3.9,9),lim=.03); c.line('chr','front',1,[(0,1.005),(.50,1.005)],.045,'chrome',.005,xr=(3.9,9))
    c.patch('rb','front',1,[(0,.30),(.70,.30),(.74,.42),(0,.42)],'clad',.004,xr=(3.9,9)); c.line('rgap','front',1,[(0,1.21),(.72,1.21),(.74,1.12),(.74,.62),(0,.60)],.006,'npink',.0013,xr=(3.9,9)); emblem(c,c.L-.018,1.10,1,.8)
    c.text('INNOVA',.062,(c.L-.028,-.52,.78),'rear','chrome',.006,1.15,snap=True); c.text('CRYSTA',.062,(c.L-.028,.52,.78),'rear','chrome',.006,1.15,snap=True); c.mirror_(1.42,1.175,'p_maroon',.80); c.wheels(.345,.228,.215,5,'twin'); plate(c,-.018,.46,'front','CRYSTA'); plate(c,c.L-.002,.88,'rear','CRYSTA'); return c
