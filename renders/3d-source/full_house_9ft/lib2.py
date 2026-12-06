R=math.radians; UP=[0]
_tag=tag
def tag(ob):
    _tag(ob)
    if UP[0]: ob['up']=1
    return ob
def grp(x,y,ang,parts,z=0):
    E_=bpy.data.objects.new('g',None); col.objects.link(E_)
    for p in parts: p.parent=E_
    E_.location=(x*F,y*F,z*F); E_.rotation_euler=(0,0,R(ang)); return E_
def ring(x,y,z,Rr,r,m,n=64,k=10):
    v=[];f=[]
    for i in range(n):
        a=6.2832*i/n
        for j in range(k): b=6.2832*j/k; q=Rr+r*math.cos(b); v.append((q*math.cos(a),q*math.sin(a),r*math.sin(b)))
    for i in range(n):
        for j in range(k): a=i*k+j; b=i*k+(j+1)%k; c=((i+1)%n)*k+(j+1)%k; d=((i+1)%n)*k+j; f.append((a,d,c,b))
    ob=mesh('ring',v,f,m,True); ob.location=(x*F,y*F,z*F); return ob
def puff(cx,cy,cz,w,d,h,m,bulge=.06,ex=7,n=14,seed=0):
    """soft upholstered block"""
    v=[];f=[];idx={}
    def P(a,b,c):
        k=(round(a,4),round(b,4),round(c,4))
        if k not in idx:
            q=(abs(a)**ex+abs(b)**ex+abs(c)**ex)**(1/ex); x,y,z=a/q,b/q,c/q
            nz=noise.noise(Vector((a*1.6+seed*3.1+cx,b*1.6+cy,c*1.6)))*.018
            X=x*(w/2+nz)+ (1 if x>0 else -1)*bulge*.35*(1-b*b)*(1-c*c)*abs(x); Y=y*(d/2+nz)+(1 if y>0 else -1)*bulge*.35*(1-a*a)*(1-c*c)*abs(y); Z=z*(h/2+nz)+(1 if z>0 else -1)*bulge*(1-a*a)*(1-b*b)*abs(z)
            idx[k]=len(v); v.append((X,Y,Z))
        return idx[k]
    g=[2*i/n-1 for i in range(n+1)]
    for i in range(n):
        for j in range(n):
            a,b,c,d_=g[i],g[i+1],g[j],g[j+1]
            for s in(-1,1):
                for q in(((a,c,s),(b,c,s),(b,d_,s),(a,d_,s)),((a,s,c),(a,s,d_),(b,s,d_),(b,s,c)),((s,a,c),(s,b,c),(s,b,d_),(s,a,d_))):
                    t=[P(*p) for p in q]; f.append(t if s>0 else t[::-1])
    ob=mesh('puff',v,f,m,True); ob.location=(cx*F,cy*F,cz*F); return ob
def pillow(name,w,h,t,m,loc,rot,n=34):
    v=[];f=[]
    for s in(1,-1):
        for i in range(n+1):
            for j in range(n+1):
                u=2*i/n-1; q=2*j/n-1; e=((1-abs(u)**2.6)*(1-abs(q)**2.6))
                z=s*t/2*e**.5; x=w/2*u*(1-.07*(1-q*q)*u*u); y=h/2*q*(1-.07*(1-u*u)*q*q)
                cr=0
                for sx in(-1,1):
                    for sy in(-1,1):
                        dx,dy=u-sx,q-sy; r_=math.hypot(dx,dy); cr+=math.exp(-((r_-.55)/.3)**2)*math.sin(9*math.atan2(dy,dx)+loc[1]*3+s)
                z+=s*(.022*cr+.045*noise.noise(Vector((u*2.2+loc[0],q*2.2+loc[1],s))))*min(1,e*2.2)
                v.append((x,y,z))
    N=(n+1)**2
    for s in(0,1):
        for i in range(n):
            for j in range(n): a=s*N+i*(n+1)+j; q=(a,a+n+1,a+n+2,a+1); f.append(q if s==0 else q[::-1])
    ob=mesh(name,v,f,m,True); ob.rotation_euler=rot; ob.location=Vector(loc)*F; ob.modifiers.new('w','WELD').merge_threshold=.002; return ob
def vase(x,y,z,h,r,seed,spread=.5,n=26,kind='dry',pot='ceramic'):
    P=[lathe('vase',x,y,[(r*.55,z),(r*.85,z+h*.12),(r,z+h*.38),(r*.85,z+h*.68),(r*.42,z+h*.88),(r*.5,z+h)],pot)]
    rnd=random.Random(seed); v=[];f=[]; sv=[]
    for i in range(n):
        a=rnd.uniform(0,6.28); s=rnd.uniform(.1,1)*spread; p=Vector((x+s*math.cos(a),y+s*math.sin(a),z+h+rnd.uniform(.35,.95)*(1.25-s*.6)*spread*1.7))
        P.append(rod((x,y,z+h*.9),tuple(p),.007,'paper' if kind=='dry' else 'plant',5))
        if kind=='dry':
            rr=rnd.uniform(.055,.10)
            for k in range(60):
                d=Vector((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1)+.3)).normalized(); q=p+d*rr*rnd.uniform(.55,1); b=d.orthogonal().normalized(); b.rotate(Matrix.Rotation(rnd.uniform(0,6.28),3,d)); w=rnd.uniform(.016,.028); c=d.cross(b)*w; b=b*w; j=len(v); v+=[q-b,q-c+d*.012,q+b,q+c+d*.012]; f.append((j,j+1,j+2,j+3))
        else:
            for k in range(16):
                t=rnd.uniform(.35,1); q=Vector((x,y,z+h*.9)).lerp(p,t); d=Vector((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,.5)+.3)).normalized(); L=rnd.uniform(.09,.17); b=d.orthogonal().normalized()*L*.28; j=len(v); v+=[q,q+d*L*.5+b,q+d*L,q+d*L*.5-b]; f.append((j,j+1,j+2,j+3))
    P.append(mesh('bloom',v,f,'petal' if kind=='dry' else 'plant')); return P
def potplant(x,y,h,seed=1,m='plant',pot='ceramic',pr=.5,ph=1.1,n=26,lw=.2):
    rnd=random.Random(seed); P=[lathe('pot',x,y,[(pr*.7,0),(pr*.95,ph*.5),(pr,ph),(pr*.88,ph),(pr*.85,ph*.9)],pot)]; v=[];f=[]
    for i in range(n):
        a=rnd.uniform(0,6.28); L=h*rnd.uniform(.55,1); out=rnd.uniform(.25,.75)*h*.5; k0=len(v); d=Vector((math.cos(a),math.sin(a),0)); s=Vector((-math.sin(a),math.cos(a),0))
        for t in range(9):
            u=t/8; c=Vector((x,y,ph*.85))+d*out*u**1.6+Vector((0,0,L*(u-.38*u**3))); w=lw*math.sin(math.pi*min(1,u*.93+.04))**.8
            v+=[c-s*w+Vector((0,0,.05*w)),c-Vector((0,0,.05)),c+s*w+Vector((0,0,.05*w))]
        for t in range(8):
            for q in(0,1): b=k0+t*3+q; f.append((b,b+1,b+4,b+3))
    P.append(mesh('lv',v,f,m,True)); return P
def drape(name,axis,a0,a1,c,half,top,over,m,fold,wr,thick,r=.16,skew=0,na=110,ns=170,nf=0):
    v=[];f=[];L=half+over
    for i in range(na+1):
        a=a0+(a1-a0)*i/na
        for j in range(ns+1):
            q=-L+2*L*j/ns; sg=1 if q>=0 else -1; q0=abs(q); aa=a+skew*q/L
            flat=half-r
            if q0<=flat: y=q0; z=top; out=0; k=0
            elif q0<=flat+r*math.pi/2: t=(q0-flat)/r; y=flat+r*math.sin(t); z=top-r*(1-math.cos(t)); k=0
            else: k=q0-flat-r*math.pi/2; y=half; z=top-r-k
            h=min(1,k/.6)
            y+=h*fold*(1.1+math.sin(aa*5.2+2.2*noise.noise(Vector((aa*.8,sg*3,1))))) 
            n1=noise.noise(Vector((aa*1.1+3,q*.9,top))); n2=1-abs(noise.noise(Vector((aa*2.2,q*1.5+5,top*2))))*2
            w=wr*(n1+.55*max(0,n2)**3)
            if nf: w+=wr*.9*(.5+.5*math.sin(6.283*nf*i/na+1.5*noise.noise(Vector((q*.9,a,3)))))
            e=min(1,min(i,na-i)/4); 
            if q0<=flat: z+=w*e+.01
            else: y+=max(0,w)*.6*e+.01; 
            z+=.04*h*noise.noise(Vector((aa*1.5,sg,9)))
            p=(aa,c+sg*y,z) if axis=='x' else (c+sg*y,aa,z); v.append(p)
    for i in range(na):
        for j in range(ns): b=i*(ns+1)+j; q=(b,b+ns+1,b+ns+2,b+1); f.append(q if axis=='y' else q[::-1])
    ob=mesh(name,v,f,m,True); sd=ob.modifiers.new('s','SOLIDIFY'); sd.thickness=thick*F; sd.offset=0; bv=ob.modifiers.new('ss','SUBSURF'); bv.levels=1; bv.render_levels=1; return ob
def sofa(x,y,ang,L,D,seats,m='bouc',cus=()):
    """local: back along +y side, faces -y"""
    P=[puff(0,0,.62,L,D,.72,m,.02,10),puff(0,D/2-.22,1.45,L,.46,1.5,m,.04,8)]
    for s in(-1,1): P.append(puff(s*(L/2-.2),-.04,1.2,.42,D-.06,1.15,m,.04,8))
    iw=(L-.84)/seats
    for i in range(seats):
        cx=-L/2+.42+iw*(i+.5); P.append(puff(cx,-.2,1.17,iw-.02,D-.55,.5,m,.06,7,seed=i)); P.append(puff(cx,D/2-.62,1.86,iw-.04,.5,1.15,m,.1,5,seed=i+5)); P[-1].rotation_euler=(R(-9),0,0)
    for (px_,mm,sz,rz) in cus: P.append(pillow('c',sz,sz,.5,mm,(px_,D/2-1.05,1.45+sz*.46),(R(68),0,R(rz))))
    for sx in(-1,1):
        for sy in(-1,1): P.append(box('lg',sx*(L/2-.25)-.06,sx*(L/2-.25)+.06,sy*(D/2-.25)-.06,sy*(D/2-.25)+.06,0,.3,'black'))
    return grp(x,y,ang,P)
def chair(x,y,ang,m='bouc'):
    P=[puff(0,0,1.25,2.0,1.95,.58,m,.07,6)]; v=[];f=[];n=30;k=16
    for i in range(n+1):
        t=-1.25+2.5*i/n
        for j in range(k): a=2*math.pi*j/k; h=1.15*(math.cos(t*.72)**.6); r=1.08+.17*math.cos(a); z=1.5+h*.5+(h*.62)*math.sin(a); v.append((r*math.sin(t),-r*math.cos(t)*.95,z))
    for i in range(n):
        for j in range(k): a=i*k+j; b=i*k+(j+1)%k; f.append((a,a+k,b+k,b))
    f+=[tuple(range(k)),tuple(range(n*k,n*k+k))[::-1]]; P.append(mesh('cb',v,f,m,True)); P[-1].modifiers.new('s','SUBSURF').render_levels=1
    for sx in(-1,1):
        for sy in(-.85,.85): P.append(rod((sx*.85,sy,.95),(sx*1.0,sy*1.08,0),.06,'wood'))
        P.append(rod((sx*1.12,-.75,1.75),(sx*1.12,.95,1.72),.06,'wood')); P.append(rod((sx*1.12,.95,1.74),(sx*1.0,.9,0),.06,'wood'))
    P.append(rod((-1,0,.93),(1,0,.93),.05,'wood')); return grp(x,y,math.degrees(ang) if abs(ang)<6.3 and ang!=0 else ang,P)
def dchair(x,y,ang,m='bouc'):
    """dining chair, local back at -y, faces +y"""
    P=[puff(0,.05,1.5,1.5,1.5,.28,m,.05,5)]; v=[];f=[];n=28;nz=8
    for i in range(n+1):
        t=-1.95+3.9*i/n; top=1.62+1.18*max(0,math.cos(t*.62))**1.5
        for j in range(nz+1): u=j/nz; z=1.36+(top-1.36)*u; rr=.76+.10*u; v.append((rr*math.sin(t),.03-rr*math.cos(t)*(1.0+.08*u),z))
    for i in range(n):
        for j in range(nz): a=i*(nz+1)+j; f.append((a,a+nz+1,a+nz+2,a+1))
    sh=mesh('sh',v,f,m,True); sd=sh.modifiers.new('s','SOLIDIFY'); sd.thickness=.1*F; sd.offset=0; sh.modifiers.new('b','SUBSURF').render_levels=2; P.append(sh)
    for sx in(-1,1):
        for sy in(-1,1): P.append(rod((sx*.5,sy*.45+.03,1.38),(sx*.68,sy*.66+.03,0),.035,'brass',8))
    return grp(x,y,ang,P)
def fan(fx,fy,m='walnutx',hub='brass',zc=8.75):
    UP[0]=1
    rod((fx,fy,TC),(fx,fy,zc+.15),.04,hub); lathe('fc',fx,fy,[(.2,TC-.12),(.22,TC)],hub); CUR[0]='fan%d'%len(MV); MV[CUR[0]]=dict(t='fan',label='Fan',kind='fan',room=ROOM[0],pivot=(fx,fy,zc)); lathe('fm',fx,fy,[(.12,zc-.2),(.3,zc-.1),(.33,zc+.02),(.2,zc+.18),(.08,zc+.3)],hub); lathe('fl',fx,fy,[(.2,zc-.24),(.22,zc-.18)],'spot')
    for q in range(3):
        v=[];f=[]
        for i in range(21):
            t=i/20; r=.25+2.05*t; wd=(.14+.24*math.sin(math.pi*min(1,t*.95+.08)**.8))
            for s in(-1,1): v.append((r,s*wd*.8+.18*math.sin(t*2.4),s*wd*.22+.05*t))
        for i in range(20): a=2*i; f.append((a,a+2,a+3,a+1))
        ob=mesh('blade',v,f,m,True); ob.modifiers.new('s','SOLIDIFY').thickness=.012; ob.location=(fx*F,fy*F,zc*F); ob.rotation_euler=(0,0,R(120*q+25))
    CUR[0]=None; UP[0]=0
def downlights(pts,z=None,e=13,spot=1.5):
    UP[0]=1; z=z or DC
    for (x,y) in pts:
        lathe('dl',x,y,[(.17,z-.015),(.17,z+.01)],'spot',20); lathe('dlr',x,y,[(.21,z-.008),(.21,z+.01)],'lac',24); light('SPOT',(x,y,z-.05),e,size=.12,spot_size=spot,spot_blend=.7)
    UP[0]=0
def trayceil(x0,x1,y0,y1,B,bl=None,bb=None,notch=None):
    """border false ceiling with warm cove, true ceiling visible inside"""
    UP[0]=1; bx0,bx1,by0,by1=x0+(bl or B),x1-B,y0+(bb or B),y1-B
    first=((x0,x1,y0,by0),) if not notch else ((x0,notch[0],y0,notch[1]),(x0,x1,notch[1],by0))
    for a,b,c,d in first+((x0,x1,by1,y1),(x0,bx0,by0,by1),(bx1,x1,by0,by1)): box('tray',a,b,c,d,DC,DC+.14,'ceil')
    box('trin',bx0-.6,bx1+.6,by0-.6,by1+.6,TC,TC+.1,'ceil')
    for a,b,c,d in((bx0-.6,bx1+.6,by0-.63,by0-.6),(bx0-.6,bx1+.6,by1+.6,by1+.63),(bx0-.63,bx0-.6,by0-.6,by1+.6),(bx1+.6,bx1+.63,by0-.6,by1+.6)): box('trs',a,b,c,d,DC+.13,TC+.03,'ceil')
    for a,b,c,d in((bx0-.09,bx1+.09,by0-.09,by0+.015),(bx0-.09,bx1+.09,by1-.015,by1+.09),(bx0-.09,bx0+.015,by0,by1),(bx1-.015,bx1+.09,by0,by1)): box('lip',a,b,c,d,DC-(.012 if c<by0 or d>by1 else .009),DC+.26,'ceil')
    for a,b,c,d in((bx0,bx1,by0-.3,by0-.2),(bx0,bx1,by1+.2,by1+.3),(bx0-.3,bx0-.2,by0,by1),(bx1+.2,bx1+.3,by0,by1)): box('cove',a,b,c,d,DC+.15,DC+.19,'cove')
    UP[0]=0
def flatceil(x0,x1,y0,y1,z): UP[0]=1; box('fc',x0,x1,y0,y1,z,z+.15,'ceil'); UP[0]=0
def chandelier(x,y,z,Rr,seed=1,e=60):
    UP[0]=1; rnd=random.Random(seed); lathe('cc',x,y,[(.35,TC-.12),(.38,TC)],'brass')
    for a in(0,2.09,4.19): rod((x+.1*math.cos(a),y+.1*math.sin(a),TC-.1),(x+Rr*.9*math.cos(a),y+Rr*.9*math.sin(a),z+.35),.012,'brass',6)
    for rr,zz in((Rr,z+.3),(Rr,z-.15),(Rr*.72,z+.3)): ring(x,y,zz,rr,.03,'brass')
    for q,(rr,n) in enumerate(((Rr,56),(Rr*.72,36))):
        for i in range(n): a=6.2832*i/n; t=rnd.uniform(.35,.75); b=rnd.uniform(.35,.75); rod((x+rr*math.cos(a),y+rr*math.sin(a),z-b),(x+rr*math.cos(a),y+rr*math.sin(a),z+t),.028,'amber',6)
    for i in range(8): a=6.2832*i/8; lathe('bb',x+Rr*.85*math.cos(a),y+Rr*.85*math.sin(a),[(.04,z-.1),(.05,z+.1),(.02,z+.2)],'bulb',10)
    light('POINT',(x,y,z-.2),e,size=.6); UP[0]=0
def mouldx(x,y0,y1,z0,z1,s=1,m='wall'):
    for a,b,c,d in((y0,y1,z0,z0+.08),(y0,y1,z1-.08,z1),(y0,y0+.08,z0+.08,z1-.08),(y1-.08,y1,z0+.08,z1-.08)): box('mo',x,x+s*.05,a,b,c,d,m,.004)
def mouldy(y,x0,x1,z0,z1,s=1,m='wall'):
    for a,b,c,d in((x0,x1,z0,z0+.08),(x0,x1,z1-.08,z1),(x0,x0+.08,z0+.08,z1-.08),(x1-.08,x1,z0+.08,z1-.08)): box('mo',a,b,y,y+s*.05,c,d,m,.004)
def skirtx(x,y0,y1,s): box('sk',x,x+s*.05,y0,y1,0,.33,'lac')
def skirty(y,x0,x1,s): box('sk',x0,x1,y,y+s*.05,0,.33,'lac')
def frameart(axis,p,a0,a1,z0,z1,s,m='art'):
    if axis=='x': box('fa',p,p+s*.08,a0,a1,z0,z1,'black',.008); box('fi',p+s*.08,p+s*.086,a0+.07,a1-.07,z0+.07,z1-.07,m)
    else: box('fa',a0,a1,p,p+s*.08,z0,z1,'black',.008); box('fi',a0+.07,a1-.07,p+s*.08,p+s*.086,z0+.07,z1-.07,m)
def ac(x,y,z=None): UP[0]=1; z=z or TC; box('ac',x-1.4,x+1.4,y-1.4,y+1.4,z-.16,z,'white',.04); box('acg',x-.85,x+.85,y-.85,y+.85,z-.175,z-.15,'steel'); [box('acl',x-.8,x+.8,y+k,y+k+.02,z-.19,z-.17,'dgrey') for k in[-.8+.16*i for i in range(11)]]; UP[0]=0

def globe(x,y,z,r,m='bulb',n=14): return lathe('globe',x,y,[(max(.004,r*math.sin(math.pi*i/n)),z-r*math.cos(math.pi*i/n)) for i in range(n+1)],m,32)
def rects(a0,a1,z0,z1,holes):
    R_=[(a0,a1,z0,z1)]
    for h in holes:
        o=[]
        for r in R_:
            a,b,c,d=r; p,q,s_,t_=max(a,h[0]),min(b,h[1]),max(c,h[2]),min(d,h[3])
            if p>=q or s_>=t_: o.append(r); continue
            if a<p: o.append((a,p,c,d))
            if q<b: o.append((q,b,c,d))
            if c<s_: o.append((p,q,c,s_))
            if t_<d: o.append((p,q,t_,d))
        R_=o
    return R_
def tiles(axis,p,s,a0,a1,z0,z1,holes=(),tw=4,th=2,m='tw',g='lac',off=.03):
    for r in rects(a0,a1,z0,z1,holes): 
        if axis=='x': box('grt',min(p,p+s*off),max(p,p+s*off),*r,g)
        elif axis=='y': box('grt',r[0],r[1],min(p,p+s*off),max(p,p+s*off),r[2],r[3],g)
        else: box('grt',*r,p,p+off,g)
    v=[];f=[]; q=p+s*(off+.006); gp=.009; a=a0
    while a<a1-.01:
        z=z0
        while z<z1-.01:
            for r in rects(a,min(a+tw,a1),z,min(z+th,z1),holes):
                A,B,C,D=r[0]+gp,r[1]-gp,r[2]+gp,r[3]-gp
                if B-A<.03 or D-C<.03: continue
                k=len(v); P=((A,C),(B,C),(B,D),(A,D)); v+= [(q,u,w) if axis=='x' else (u,q,w) if axis=='y' else (u,w,q) for u,w in P]; f.append((k,k+1,k+2,k+3))
            z+=th
        a+=tw
    return mesh('tiles',v,f,m)
def leaves(axis,p,s,a0,a1,z0,z1,holes=(),m='leaft',L=.62,W=.2):
    v=[];f=[]; q=p+s*.045; i=0; z=z0+L*.45
    while z<z1-L*.3:
        a=a0+L*.35; j=0
        while a<a1-L*.2:
            for sg in(-1,1):
                th=R(90+sg*38); c_=(a+sg*.215,z); P=[]
                for k in range(12):
                    t=k/12; u=(t*2 if t<.5 else 2-2*t); w=W/2*math.sin(math.pi*u)**.8*(1 if t<.5 else -1); l_=(u-.5)*L; P.append((c_[0]+l_*math.cos(th)-w*math.sin(th),c_[1]+l_*math.sin(th)+w*math.cos(th)))
                if any(h[0]-.03<x_<h[1]+.03 and h[2]-.03<z_<h[3]+.03 for h in holes for x_,z_ in P) or any(not(a0<x_<a1 and z0<z_<z1) for x_,z_ in P): continue
                k=len(v); v+=[(q,x_,z_) if axis=='x' else (x_,q,z_) for x_,z_ in P]; f.append(tuple(range(k,k+12)))
            a+=.88
        z+=L*.62; i+=1
    return mesh('leaves',v,f,m)
def flutes(axis,p,s,a0,a1,z0,z1,m,w=.17,d=.07):
    n=max(1,round((a1-a0)/w)); w=(a1-a0)/n; k=8; v=[];f=[]
    for i in range(n):
        for j in range(k+1):
            t=math.pi*j/k; a=a0+w*(i+.5)-w/2*.97*math.cos(t); q=p+s*(.01+d*math.sin(t)); b=len(v); v+=[(q,a,z0),(q,a,z1)] if axis=='x' else [(a,q,z0),(a,q,z1)]
            if j: f.append((b-2,b,b+1,b-1))
    return mesh('flute',v,f,m,True)
def garment(x,y,zt,h,w,m,seed):
    rnd=random.Random(seed); v=[];f=[]; n=14; k=16
    for i in range(n+1):
        t=i/n; hw=w/2*(min(1,.22+2.8*t) if t<.28 else 1+.06*math.sin(t*5+seed)); z=zt-h*t-.12*(1-min(1,t*4))*0; th=.05+.035*t
        for j in range(k): a=2*math.pi*j/k; v.append((x+hw*math.cos(a),y+th*math.sin(a)*(1+.5*math.sin(6*a+seed))+.02*math.sin(t*6+seed),z))
    for i in range(n):
        for j in range(k): a=i*k+j; b=i*k+(j+1)%k; f.append((a,b,b+k,a+k))
    f+=[tuple(range(k)),tuple(range(n*k,n*k+k))]; return [fixn(mesh('gar',v,f,m,True)),rod((x,y,zt),(x,y,zt+.16),.012,'black',6)]
def bag(x,y,z,w,h,m,rz=0):
    P=[puff(0,0,h/2,w*.45,w,h,m,.03,6,8),]; r=ring(0,0,h,w*.28,.022,m,24,6); r.rotation_euler=(R(90),0,R(90)); P.append(r); grp(x,y,rz,P,z)
def shoe(x,y,z,m,d=-1):
    P=[puff(0,0,.1,.82,.28,.16,m,.02,4,8),puff(.22,0,.2,.34,.25,.24,m,.02,4,8)]; grp(x,y,0 if d<0 else 180,P,z)

import bmesh
def fixn(ob):
    bm=bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(ob.data); bm.free(); return ob

def X_(a,b): return (min(a,b),max(a,b))
def BX(ax,n,a0,a1,u0,u1,z0,z1,m,bev=0):
    """box given along axis ax: a = normal axis range, u = other horizontal range"""
    a0,a1=X_(a0,a1); u0,u1=X_(u0,u1)
    return box(n,a0,a1,u0,u1,z0,z1,m,bev) if ax=='x' else box(n,u0,u1,a0,a1,z0,z1,m,bev)
def drawer(ax,s,front,depth,u0,u1,z0,z1,m,th=.07,slide=1.0,handle=None,label='Drawer',inm='lac',fill=True,g=.008):
    """drawer whose front face sits at `front` (outer face = front+s*th); slides along s"""
    v=(s*slide,0) if ax=='x' else (0,s*slide)
    with mv('slide',label,vec=v):
        BX(ax,'kd',front,front+s*th,u0+g,u1-g,z0+g,z1-g,m)
        b=front-s*depth; h=z0+(z1-z0)*.72
        BX(ax,'dwb',b,front,u0+.07,u1-.07,z0+.04,z0+.07,inm)
        for p in(u0+.07,u1-.1): BX(ax,'dws',b,front,p,p+.03,z0+.07,h,inm)
        BX(ax,'dwk',b,b+s*.03,u0+.07,u1-.07,z0+.07,h,inm)
        if handle: BX(ax,'dh',front+s*(th+.03),front+s*(th+.07),(u0+u1)/2-handle/2,(u0+u1)/2+handle/2,(z0+z1)/2+.02,(z0+z1)/2+.06,'brass')
        if fill=='plates':
            for k in range(max(1,int((u1-u0)/.75))): c=u0+.42+k*.72; lathe('pl',*((front-s*.55,c) if ax=='x' else (c,front-s*.55)),[(.16,z0+.08),(.3,z0+.12),(.3,z0+.36),(.2,z0+.36)],'white',18)
        elif fill=='cut':
            for k in range(5): c=u0+.2+k*(u1-u0-.4)/4; BX(ax,'cut',front-s*.15,front-s*.95,c-.03,c+.03,z0+.08,z0+.11,'steel' if k%2 else 'walnut')
        elif fill:
            r_=random.Random(int((u0*7+z0*31+front)*10)); n=max(1,int((u1-u0-.3)/.75)); w=(u1-u0-.3)/n
            for i in range(n):
                p=u0+.15+i*w; BX(ax,'fold',front-s*.12,b+s*.15,p+.03,p+w-.03,z0+.08,z0+.08+min(.16,(z1-z0)*.4)*r_.uniform(.7,1.2),r_.choice(('cotton','linen','ivory','blush','grey')))
def carcass(ax,s,back,front,u0,u1,z0,z1,m,divs=(),shelves=(),t=.05,top=True):
    """open-fronted cabinet box"""
    BX(ax,'cbk',back,back+s*t,u0,u1,z0,z1,m); BX(ax,'cbb',back,front,u0,u1,z0,z0+t,m)
    if top: BX(ax,'cbt',back,front,u0,u1,z1-t,z1,m)
    for p in[u0]+list(divs)+[u1-t]: BX(ax,'cbs',back,front,p,p+t,z0+t,z1-t,m)
    for z in shelves: BX(ax,'cbh',back,front-s*.06,u0+t,u1-t,z,z+t,m)
def shutter(ax,s,front,u0,u1,z0,z1,m,hinge,ang=100,label='Cupboard',th=.06,extra=None,kind='cab'):
    """hinged door on plane `front`; hinge='lo'|'hi' along u. extra(BXfn) adds handles/mouldings"""
    hu=u0 if hinge=='lo' else u1; piv=(front+s*th,hu) if ax=='x' else (hu,front+s*th)
    sg=(1 if hinge=='lo' else -1)*s*(-1 if ax=='x' else 1)      # swing outwards
    with mv('hinge',label,kind,pivot=piv,ang=sg*ang):
        BX(ax,'ud',front,front+s*th,u0+.01,u1-.01,z0,z1,m)
        if extra: extra()
def hangers(ax,c,u0,u1,zt,hmin,hmax,n,seed,w=1.35):
    """clothes on a rail running along u, at depth-centre c"""
    r_=random.Random(seed); rod((c,u0,zt) if ax=='x' else (u0,c,zt),(c,u1,zt) if ax=='x' else (u1,c,zt),.035,'brass')
    for k in range(n):
        u=u0+.12+(u1-u0-.24)*k/(n-1); P=garment(0,0,zt-.14,r_.uniform(hmin,hmax),w,r_.choice(CLO),k+seed)
        grp(c,u,0,P) if ax=='x' else grp(u,c,90,P)
CLO=['linen','grey','navy','cotton','dgrey','clay','green','dfab','card','rust','blush','ivory']
