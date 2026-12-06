# Street level and everything around the house. Feet, same axes as the floor model (x south, y east), z = 0 is the stilt floor.
RH,DC,DH,T,TC,SLAB=11.0,9.0,7.0,.375,9.75,.6; RS=RH+SLAB; R=math.radians; rnd=random.Random(11)
M.update(gtile=mat('gtile',(.36,.34,.31),.42),stonec=mat('stonec',(.30,.25,.20),.8),asph=mat('asph',(.060,.061,.064),.9),grasst=mat('grasst',(.055,.10,.028),1),
 gwall=mat('gwall',(.60,.55,.48),.9),gceil=mat('gceil',(.74,.71,.66),.9),bronze=mat('bronze',(.30,.17,.08),.34,1),conc=mat('conc',(.33,.32,.30),.85),kerb=mat('kerb',(.40,.39,.36),.85),
 wlit=mat('wlit',emit=(1,.58,.26),es=1.5),wlit2=mat('wlit2',emit=(1,.70,.40),es=1.1),wlit3=mat('wlit3',emit=(.72,.84,1),es=1.0),lamph=mat('lamph',emit=(1,.80,.55),es=26),evl=mat('evl',emit=(.15,1,.45),es=5),
 yel=mat('yel',(.62,.42,.03),.6),wline=mat('wline',(.62,.61,.57),.7),trunk=mat('trunk',(.10,.072,.05),.95),far1=mat('far1',(.36,.33,.29),.95),far2=mat('far2',(.30,.24,.20),.95),far3=mat('far3',(.44,.43,.42),.95),farg=mat('farg',(.12,.12,.10),1),
 lf1=mat('lf1',(.050,.105,.028),.75),lf2=mat('lf2',(.085,.13,.03),.75),lf3=mat('lf3',(.035,.080,.028),.75),pane=mat('pane',(.025,.03,.035),.08),solar=mat('solar',(.012,.016,.04),.12),sintex=mat('sintex',(.018,.018,.02),.5),sign=mat('sign',emit=(1,.78,.50),es=3.5),slat=mat('slat',(.20,.105,.05),.5))
ROOM[0]='cars'; exec(open(D+'/cars.py').read()); cmat()
def quadm(name,Q,m,nrm=None):     # many loose quads in one object
    v=[];f=[]
    for q in Q: k=len(v); v+=q; f.append(tuple(range(k,k+len(q))))
    return mesh(name,v,f,m)
def bx5(Q,x0,x1,y0,y1,z0,z1,top=True):
    Q+= [[(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)],[(x1,y1,z0),(x0,y1,z0),(x0,y1,z1),(x1,y1,z1)],[(x0,y1,z0),(x0,y0,z0),(x0,y0,z1),(x0,y1,z1)],[(x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)]]
    if top: Q.append([(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)])
def words(t,size,x,y,z,m,depth=.06,face='w',sp=1.05,al='CENTER'):
    """raised letters: face 'w' is read from the street, 'up' is painted on the floor, 'n' is read looking south"""
    cu=bpy.data.curves.new('t','FONT'); cu.body=t; cu.size=size; cu.align_x=al; cu.align_y='CENTER'; cu.extrude=depth/2; cu.resolution_u=2; cu.space_character=sp
    ob=bpy.data.objects.new('t',cu); col.objects.link(ob); me=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); v=[q.co[:] for q in me.vertices]; f=[tuple(p.vertices) for p in me.polygons]; bpy.data.objects.remove(ob)
    V=[(x+a,y-c,z+b) for a,b,c in v] if face=='w' else [(x+a,y+b,z+c) for a,b,c in v] if face=='up' else [(x+c,y+a,z+b) for a,b,c in v] if face=='s' else [(x-c,y-a,z+b) for a,b,c in v]
    return mesh('wrd',V,f,m)
# ---------------------------------------------------------------- leaves, trees, shrubs
def foliage(x,y,z,blobs,n,m,s0,s1,seed,name='tree'):
    r=random.Random(seed); v=[];f=[];N=[]; W=[b[3]**2 for b in blobs]
    for i in range(n):
        bx_,by,bz,R_=r.choices(blobs,W)[0]; d=Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(.15,1))).normalized(); p=Vector((x+bx_,y+by,z+bz))+Vector((d.x*R_,d.y*R_,d.z*R_*.78))*r.uniform(.72,1.04)
        a=(d*.5+Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1)))*.6).normalized(); t=a.orthogonal().normalized(); t.rotate(Matrix.Rotation(r.uniform(0,6.28),3,a)); b=a.cross(t); s=r.uniform(s0,s1); k=len(v); v+=[p-t*s,p-b*s*.55+a*s*.12,p+t*s,p+b*s*.55+a*s*.12]; f.append((k,k+1,k+2,k+3)); nn=(d+Vector((0,0,.45))+Vector((r.gauss(0,.2),r.gauss(0,.2),r.gauss(0,.2)))).normalized(); N+=[nn[:]]*4
    ob=mesh(name,v,f,m); ob.data.shade_smooth(); ob.data.normals_split_custom_set_from_vertices(N); return ob
def tree2(x,y,h,R_,n,m,seed,z0=-1.1,s=(.26,.44)):
    r=random.Random(seed); zc=z0+h-R_*.75; rod((x,y,z0-.2),(x+r.uniform(-.4,.4),y+r.uniform(-.4,.4),zc-R_*.35),.30+h*.008,'trunk',10); B=[]
    for i in range(9):
        a=i*2.4+r.uniform(-.3,.3); q=R_*r.uniform(.25,.68)*(0 if i==0 else 1); B.append((q*math.cos(a),q*math.sin(a),r.uniform(-.28,.42)*R_,R_*r.uniform(.36,.56)))
        if i%2==0: rod((x,y,zc-R_*.6),(x+B[-1][0]*.8,y+B[-1][1]*.8,zc+B[-1][2]*.7),.12+h*.002,'trunk',8)
    foliage(x,y,zc,B,n,m,*s,seed)
def shrub(x0,x1,y0,y1,z,h,n,m,seed): 
    r=random.Random(seed); k=max(1,int((x1-x0)*(y1-y0)/1.1)); foliage(0,0,0,[(r.uniform(x0+.35,x1-.35) if x1-x0>.8 else (x0+x1)/2,r.uniform(y0+.35,y1-.35) if y1-y0>.8 else (y0+y1)/2,z+h*r.uniform(.45,.62),min(h*.5,max(.34,min(x1-x0,y1-y0)*.5))*r.uniform(.8,1.1)) for _ in range(k)],n,m,.10,.19,seed,'shr')
# ---------------------------------------------------------------- stairs and lift from the floor model, only for light (they repeat exactly on this level)
src_=open(MD+'/service.py').read(); exec(src_[src_.index('# ================= STAIRS'):src_.index('# ================= FRONT BALCONY')])
KEEP_OUT={'stairs','stairs_cp','stairs_cap','lift'}
# ================================================================= STILT FLOOR
# Ground floor to the new drawing (GFL): the plot runs from the front boundary at y -10.37 to the rear boundary at 58.61.
# The front setback (y -9.62 to -0.37) is part of the parking and falls 7" to the gate. Outside the gate a paved apron falls to the footpath.
DS=-.60
def GZ(y):
    if y>-.37: return 0
    if y>-9.62: return (y+.37)*.6/9.25
    if y>-10.37: return -.6
    if y>-16.0: return -.6+(y+10.37)*.72/5.63
    return -1.32
ROOM[0]='gpark'
box('gf',-11.23,20.13,-.37,35.37,-.5,0,'gtile')
W_=[(-12.0,-11.23,-.37,35.37),(20.13,20.88,-.37,37.74),            # party walls along the parking (the rest is in rooms.py)
    (11.38,13.13,15.25,22.37),(13.13,20.13,15.25,16.0),(13.13,13.89,16.0,21.62),(11.38,16.88,21.62,22.37),(19.38,20.13,21.62,22.37),(11.38,12.14,26.12,37.0),(11.13,12.14,35.37,37.0),(11.13,20.13,37.0,37.74)]
for a,b,c,d in W_: box('gw',a,b,c,d,0,10.6,'gwall')
box('gw',11.38,12.12,22.37,26.12,7.15,10.6,'gwall'); box('gc',-11.23,11.38,-.37,35.37,10.6,10.75,'gceil'); box('gc',11.38,20.13,-.37,15.25,10.6,10.75,'gceil'); ROOM[0]='occ'; box('gc',-11.23,20.13,35.37,52.11,10.6,10.75,'gceil'); ROOM[0]='gpark'
GC=[(-11.23,-10.98,-.37,1.63),(-11.23,-10.98,17.37,19.37),(11.38,13.39,-.37,.63),(11.38,13.89,18.38,19.38),(20.13,20.13,-.37,.88)]
for a,b,c,d in GC:
    if b>a: box('col',a,b,c,d,-.4 if c<0 else 0,10.6,'gwall')
for a,b,c,d in((-11.23,20.13,-.3,.5),(-10.98,11.38,17.95,18.8)): box('beam',a,b,c,d,9.75,10.6,'gceil')
for a,b,c,d in((11.6,12.4,.63,18.38),): box('beam',a,b,c,d,9.75,10.6,'gceil')
# skirting, corner guards
for a,b,c,d in((-11.23,-11.17,1.63,17.37),(-11.23,-11.17,19.37,35.37),(11.32,11.38,26.4,35.2),(11.32,11.38,19.38,22.1),(11.32,11.38,.63,15.2)): box('sk',a,b,c,d,0,.4,'blackm')
for a,b,c,d in((11.38,13.89,18.38,19.38),(11.38,13.39,-.37,.63)):
    for x in(a,):
        for y in(c,d):
            if y<0: continue
            for k in range(5): sx=-1; sy=-1 if y==c else 1; box('grd',min(x+sx*.03,x-sx*.16),max(x+sx*.03,x-sx*.16),min(y+sy*.03,y-sy*.16),max(y+sy*.03,y-sy*.16),.3+k*.7,.3+k*.7+.7,'yel' if k%2 else 'black')
# lobby entrance: walnut surround, steel letters
y0,y1=22.37,26.12
for p,q,r_,s_ in((y0-.02,y0+.226,0,7.15),(y1-.226,y1+.02,0,7.15),(y0+.226,y1-.226,6.976,7.15)): box('dfr',11.335,12.10,p,q,r_,s_,'door')
for p,q,r_,s_ in((y0-1.3,y0-.02,0,8.6),(y1+.02,y1+1.3,0,8.6),(y0-.02,y1+.02,7.15,8.6)): box('sur',11.26,11.38,p,q,r_,s_,'walnuty')
for p,q,r_,s_ in((y0-1.36,y0-1.30,0,8.66),(y1+1.30,y1+1.36,0,8.66),(y0-1.3,y1+1.3,8.6,8.66)): box('sur2',11.22,11.38,p,q,r_,s_,'bronze')
words('LIFT  &  STAIRS',.48,11.235,24.25,7.85,'sign',.04,'n'); box('gth',11.36,12.14,y0+.2,y1-.2,-.02,.012,'blackm'); box('mat',8.6,10.9,22.6,25.9,0,.05,'dgrey',.02)
for y in(21.0,27.6): box('wl',11.14,11.26,y-.16,y+.16,6.0,7.2,'shade'); light('POINT',(10.6,y,6.6),16,size=.3)
for y in(20.3,): potplant(10.6,y,4.4,int(y*3),'plant','dgrey',.55,1.3)
# owners' board on the wall beside the lobby door, read from the driveway
box('nbd',11.28,11.38,28.0,32.2,3.9,7.1,'black'); box('nbf',11.26,11.29,27.94,32.26,3.84,3.9,'bronze'); box('nbf',11.26,11.29,27.94,32.26,7.1,7.16,'bronze')
for k,t in enumerate(('4  DEEPIKA CHACHI','3  YUVI BATRA','2  JAI BATRA','1  DAKSH BATRA')): words(t,.30,11.265,31.85,6.55-k*.72,'sign',.03,'n',1.06,'LEFT')
# parking lines and numbers
def ln(x0,x1,y0,y1): box('pl',x0,x1,y0,y1,0,.012,'wline')
ln(-3.91,-3.79,1.2,33.6); ln(3.89,4.01,15.0,33.6); ln(-10.9,-3.79,17.53,17.65); ln(-3.79,4.01,14.94,15.06); ln(-10.9,-3.79,33.54,33.66); ln(-3.79,4.01,33.54,33.66)
for t,x,y in(('1',-7.2,34.4),('2',.1,34.4),('3',-7.2,.4)): words(t,1.3,x,y,.008,'wline',.012,'up')
for x,y in((-7.2,30.9),(.1,28.9),(-7.2,14.3)):
    for s_ in(-1,1): box('stop',x+s_*2.0-.85,x+s_*2.0+.85,y,y+.42,0,.33,'black',.04); [box('stopy',x+s_*2.0+q-.14,x+s_*2.0+q+.14,y-.006,y+.426,.10,.335,'yel') for q in(-.5,0,.5)]
# ceiling light lines
for x,ya,yb in((-7.2,1.8,16.8),(-7.2,19.6,34.8),(.4,1.8,16.8),(.4,19.6,34.8),(7.6,1.8,16.8),(7.6,19.6,34.8)):
    box('lpf',x-.16,x+.16,ya,yb,10.46,10.60,'black'); box('lpe',x-.10,x+.10,ya+.1,yb-.1,10.44,10.47,'sign'); l=light('AREA',(x,(ya+yb)/2,10.40),95*(yb-ya)/16,(1,.83,.62)); l.data.shape='RECTANGLE'; l.data.size=.22*F; l.data.size_y=(yb-ya)*F
for x,y in((14.4,4.6),(18.4,4.6),(14.4,11.2),(18.4,11.2)): lathe('dl',x,y,[(.24,10.6),(.26,10.57),(.20,10.555)],'black',18); lathe('dle',x,y,[(.17,10.585),(.17,10.55)],'lamph',14); light('SPOT',(x,y,10.5),120,(1,.86,.68),.2,spot_size=2.0,spot_blend=.6)
# EV charger for the XEV 9e, on the left side wall about halfway along (owner, 2026-12-04)
yc=21.0; xw=-11.23
box('evp',xw,xw+.12,yc-.8,yc+.8,2.6,6.4,'black'); box('evb',xw+.12,xw+.42,yc-.55,yc+.55,3.6,5.5,'white',.06); box('evf',xw+.42,xw+.45,yc-.48,yc+.48,3.68,5.42,'screen'); box('evr',xw+.45,xw+.47,yc-.2,yc+.2,4.95,5.15,'evl')
P=[]
for i in range(27): t=i/26; P.append((xw+.29+.10*math.sin(t*20),yc+.62*math.cos(t*math.pi*4.2)*(.7+.3*t),3.45-.55+.62*math.sin(t*math.pi*4.2)))
for a,b in zip(P,P[1:]): rod(a,b,.035,'black',6)
words('EV',.42,xw+.43,yc,6.08,'evl',.03,'s'); rod((xw+.07,yc,6.4),(xw+.07,yc,10.6),.06,'dgrey',8)
# inverter, batteries and the meter board in the small bay in front of the lift, where the bicycles were (owner, 2026-12-04; no generator)
# meter cabinet on the lift's front wall: one meter per home and one for the lift and common lights
x0,x1,yw=13.55,17.05,15.25
box('mcb',x0,x1,yw-.1,yw,2.5,7.3,'dgrey'); box('mcp',x0+.1,x1-.1,yw-.12,yw-.1,4.45,7.0,'steel')
for a,b in((x0,x0+.08),(x1-.08,x1)): box('mcs',a,b,yw-.62,yw-.1,2.5,7.3,'dgrey')
for c,d in((7.22,7.3),(2.5,2.58)): box('mct',x0,x1,yw-.62,yw-.1,c,d,'dgrey')
for a,b,c,d in((x0+.06,x1-.06,7.02,7.14),(x0+.06,x1-.06,4.30,4.42),(x0+.06,x0+.18,2.56,7.14),(x1-.18,x1-.06,2.56,7.14)): box('mcf',a,b,yw-.67,yw-.62,c,d,'steel')
box('mcd',x0+.18,x1-.18,yw-.66,yw-.62,2.56,4.30,'dgrey'); box('mck',x1-.5,x1-.38,yw-.70,yw-.66,3.25,3.6,'steel')
for k in range(5):
    mx=x0+.55+k*.6; box('mtr',mx-.22,mx+.22,yw-.32,yw-.12,5.0,6.25,'white',.03); box('mtl',mx-.14,mx+.14,yw-.34,yw-.32,5.75,6.0,'screen'); box('mtd',mx-.04,mx+.04,yw-.34,yw-.32,5.45,5.53,'evl')
    box('mcb2',mx-.16,mx+.16,yw-.28,yw-.12,4.55,4.9,'black',.02)
words('ELECTRIC METERS',.17,(x0+x1)/2,yw-.665,3.95,'white',.02,'w')
for k in range(3): rod((x0+.7+k*1.05,yw-.3,7.3),(x0+.7+k*1.05,yw-.3,10.6),.07,'dgrey',8)
# black steel battery stand against the side wall: 4 tall tubular batteries below, the inverter on top
xr0,xr1,ya,yb=18.25,20.06,11.0,14.9
for x in(xr0,xr1-.08):
    for y in(ya,yb-.08): box('rkp',x,x+.08,y,y+.08,0,2.0,'black')
box('rks',xr0,xr1,ya,yb,.22,.30,'black'); box('rks',xr0,xr1,ya,yb,1.92,2.0,'black')
for k in range(4):
    y=ya+.2+k*.9; box('bat',xr0+.1,xr0+1.72,y,y+.64,.30,1.62,'white',.04); box('btp',xr0+.12,xr0+1.70,y+.02,y+.62,1.62,1.67,'black',.02)
    for t,mm in((.35,'red'),(1.45,'black')): lathe('btt',xr0+t,y+.32,[(.06,1.67),(.06,1.77),(.02,1.79)],mm,10)
    box('btl',xr0+.08,xr0+.1,y+.12,y+.52,.95,1.25,'red')
box('inv',xr0+.15,xr0+1.45,ya+.7,ya+2.3,2.0,3.2,'white',.07); box('ivd',xr0+.12,xr0+.15,ya+1.15,ya+1.85,2.7,2.98,'screen'); box('ivl',xr0+.12,xr0+.15,ya+1.95,ya+2.05,2.8,2.88,'evl')
for k in range(3): box('ivb',xr0+.12,xr0+.15,ya+1.2+k*.25,ya+1.35+k*.25,2.35,2.45,'black')
box('dbx',19.73,20.13,ya+.5,ya+2.1,4.3,5.7,'white',.03); box('dbl',19.70,19.73,ya+.6,ya+2.0,4.4,5.6,'dgrey')
rod((19.93,ya+1.3,5.7),(19.93,ya+1.3,10.6),.07,'dgrey',8); rod((19.93,ya+1.0,4.3),(19.93,ya+1.0,3.2),.05,'black',6); rod((19.93,ya+1.0,3.2),(xr0+1.45,ya+1.0,3.0),.05,'black',6)
# nook under the upper stair flight (the flight that goes down on the other floors)
ROOM[0]='gl'
box('nf',15.75,20.13,26.5,33.5,-.25,0,'onyx'); box('nf',12.12,15.75,26.5,37.0,-.25,0,'onyx'); box('nb',16.0,20.12,33.2,33.45,0,5.32,'wall'); mesh('nt',[(15.98,26.56,0),(15.98,33.2,0),(15.98,33.2,5.2),(15.98,26.56,.06)],[(0,3,2,1)],'lac')
box('ncon',16.6,18.7,32.0,33.1,2.55,2.7,'walnut',.01); [box('ncl',x,x+.1,32.1,33.0,0,2.56,'black') for x in(16.7,18.5)]; vase(17.2,32.55,2.7,1.0,.32,95,.5,24,'green'); box('nmr',16.9,18.5,33.16,33.2,3.4,5.0,'artbw'); potplant(19.45,32.2,4.6,77,'plant','ceramic',.6,1.4); box('nrug',16.8,19.8,27.2,31.4,0,.04,'rug',.01); light('POINT',(18,30,5.2),30,size=.5)
# ================================================================= FRONT YARD
exec(compile(open(D+'/front.py').read(),'front.py','exec'))
for x in(-8,.3,7.8,16.5): lathe('dl',x,-2.8,[(.24,10.99),(.26,10.96),(.20,10.945)],'black',18); lathe('dle',x,-2.8,[(.17,10.98),(.17,10.94)],'lamph',14); light('SPOT',(x,-2.8,10.88),120,(1,.80,.56),.2,spot_size=2.1,spot_blend=.6)
box('bsf',-12,20.87,-5.36,-.3,10.95,11.0,'gceil')
ROOM[0]='gpark'; box('gc',11.38,13.13,15.25,19.0,10.6,10.75,'gceil'); box('fil',-12,20.87,-.37,-.22,10.6,11.0,'gceil'); [box('fil',a,b,-5.37,52.11,10.6,10.86,'gwall') for a,b in((-12.15,-11.98),(20.85,21.02))]; ROOM[0]='gyard'
exec(compile(open(D+'/rooms.py').read(),'rooms.py','exec'))
# ================================================================= FACADE PIECES THAT REPEAT ON EVERY FLOOR (modelled on the 2nd floor)
ROOM[0]='fac'; z0=2*RS
box('fb',-12.15,21.02,-5.74,-5.37,z0-.78,z0+.46,'gwall'); box('fbs',-12.17,21.04,-5.79,-5.73,z0-.30,z0-.14,'bronze'); box('fbl',-11.9,20.8,-5.62,-5.48,z0-.80,z0-.775,'led')
box('fb',-12.15,13.05,55.36,55.72,z0-.78,z0+.46,'gwall'); box('fbs',-12.17,13.07,55.71,55.77,z0-.30,z0-.14,'bronze')
for a,b in((-12.15,-11.98),(20.85,21.02)): box('fs',a,b,-5.37,55.4,z0-.78,z0+.02,'gwall')
box('fs',13.05,21.02,55.30,55.50,z0-.78,z0+.02,'gwall')
l=light('AREA',(4.4,-5.55,z0-.9),70,(1,.70,.40)); l.data.shape='RECTANGLE'; l.data.size=32*F; l.data.size_y=.2*F
# ================================================================= TERRACE
ROOM[0]='terr'; z0=5*RS
box('tf',-11.6,20.5,-5.0,55.0,z0-.1,z0+.04,'tile'); box('tb',-12.15,21.02,-5.74,-5.37,z0-.78,z0+1.3,'gwall'); box('tbs',-12.17,21.04,-5.79,-5.73,z0-.30,z0-.14,'bronze'); box('tbl',-11.9,20.8,-5.62,-5.48,z0-.80,z0-.775,'led'); box('tb',-12.15,21.02,55.36,55.72,z0-.78,z0+3.4,'gwall')
for a,b in((-12.15,-11.6),(20.5,21.02)): box('tp',a,b,-5.37,55.4,z0-.78,z0+3.4,'gwall'); box('tpc',a-.06,b+.06,-5.37,55.4,z0+3.4,z0+3.52,'blackm')
for k in range(12): x=-12.0+k*2.99; box('trp',x,x+.08,-5.6,-5.5,z0+1.3,z0+3.6,'black')
box('trt',-12.1,21.0,-5.62,-5.48,z0+3.6,z0+3.7,'black'); box('trg',-11.9,20.8,-5.56,-5.54,z0+1.4,z0+3.5,'pane' if 0 else 'smokel')
box('mum',11.38,20.87,21.6,37.75,z0,z0+9.0,'gwall'); box('mur',10.4,21.3,20.6,38.6,z0+9.0,z0+9.6,'gwall'); box('mus',10.38,21.32,20.55,20.6,z0+9.2,z0+9.36,'bronze'); box('mud',11.3,11.4,23.4,26.2,z0,z0+7,'door'); box('muw',13.4,18.6,21.52,21.6,z0+3.2,z0+7.0,'wlit2'); [box('mwf',x,x+.1,21.46,21.6,z0+3.2,z0+7.0,'black') for x in(13.35,14.9,16.5,18.55)]; light('POINT',(10.2,24.8,z0+7.6),24,size=.3); box('mwl',11.2,11.38,24.5,25.1,z0+7.3,z0+7.9,'shade')
for x,y in((14.0,26.0),(18.0,26.0)): lathe('tk',x,y,[(.1,z0+9.6),(1.75,z0+9.62),(1.8,z0+10.0),(1.74,z0+10.3),(1.8,z0+10.6),(1.74,z0+11.0),(1.8,z0+11.4),(1.74,z0+11.8),(1.8,z0+12.2),(1.3,z0+12.9),(.65,z0+13.2),(.65,z0+13.5),(.1,z0+13.55)],'sintex',28)
for i in range(4):
    for j in range(2): x=11.2+i*2.5; y=30.4+j*3.6; q=mesh('sp',[(x,y,z0+10.0),(x+2.35,y,z0+10.0),(x+2.35,y+3.3,z0+11.2),(x,y+3.3,z0+11.2)],[(0,1,2,3)],'solar')
def perg(x0,x1,y0,y1,h):      # pergola that crowns the front
    for x in(x0,x1-.35):
        for y in(y0,y1-.35): box('pgc',x,x+.35,y,y+.35,z0,z0+h,'black')
    for y in(y0,y1-.35): box('pgb',x0,x1,y,y+.35,z0+h,z0+h+.6,'black')
    n=int((x1-x0)/1.0)
    for k in range(n+1): x=x0+(x1-x0-.18)*k/n; box('pgs',x,x+.18,y0-1.2,y1+.6,z0+h+.6,z0+h+1.05,'slat')
    box('pgl',x0+.4,x1-.4,y0+.36,y0+.42,z0+h+.1,z0+h+.2,'led'); l=light('AREA',((x0+x1)/2,(y0+y1)/2,z0+h+.2),130,(1,.74,.45)); l.data.shape='RECTANGLE'; l.data.size=(x1-x0)*.8*F; l.data.size_y=(y1-y0)*.6*F
perg(-10.8,8.6,-3.6,8.4,9.0); sofa(-3.5,6.2,0,7.0,2.8,3,'ivory').location.z=z0*F; lathe('tt',-3.5,2.4,[(1.2,z0+1.1),(1.24,z0+1.2),(1.2,z0+1.25)],'marble',40); lathe('ttb',-3.5,2.4,[(.7,z0),(.1,z0+.2),(.1,z0+1.1)],'black',16)
for i,(x,y,h) in enumerate(((10.2,-3.6,4.6),(12.6,-3.9,3.6),(19.2,-3.6,5.0),(16.4,-3.8,3.8),(-10.9,12,4.6),(19.2,6,4.4))): k0=len(TAGS['terr']); potplant(x,y,h,60+i,'plant',('dgrey','clay')[i%2],.65,1.5); [setattr(o,'location',o.location+Vector((0,0,z0*F))) for o in TAGS['terr'][k0:]]
# ================================================================= STREET
ROOM[0]='street'
def lbox(n,x0,x1,y0,y1,z0,z1,m,a=-62,b=72):
    t=ROOM[0]; box(n,a,b,y0,y1,z0,z1,m); ROOM[0]='row'; box(n,x0,a,y0,y1,z0,z1,m); box(n,b,x1,y0,y1,z0,z1,m); ROOM[0]=t
FW=(-21.4,-16.0); lbox('fp',-150,160,FW[0],FW[1],-1.6,-.72,'pave'); RD=(-47.6,-22.0); lbox('rd',-260,270,RD[0],RD[1],-2,-1.1,'asph'); lbox('kb',-260,270,-22.0,-21.4,-2,-.70,'kerb'); lbox('kb',-260,270,-48.2,-47.6,-2,-.70,'kerb'); lbox('fp2',-260,270,-53.2,-48.2,-1.6,-.74,'pave')
box('fp',-260,-150,FW[0],FW[1],-1.6,-.72,'conc'); box('fp',160,270,FW[0],FW[1],-1.6,-.72,'conc')
x=-250
while x<260: box('rl',x,x+7,-34.95,-34.65,-1.1,-1.085,'wline'); x+=17
# cut kerb in front of the gate
mesh('rmp',[(3.6,-21.42,-.705),(15.8,-21.42,-.705),(15.8,-23.4,-1.09),(3.6,-23.4,-1.09)],[(0,3,2,1)],'conc')
def slamp(x,y,s):
    rod((x,y,-.8),(x,y,20.5),.20,'dgrey',10); rod((x,y,20.4),(x,y+s*5.0,21.6),.10,'dgrey',8); box('slh',x-.35,x+.35,y+s*4.2,y+s*6.0,21.45,21.7,'dgrey',.04); box('sle',x-.26,x+.26,y+s*4.4,y+s*5.8,21.40,21.46,'lamph'); light('SPOT',(x,y+s*5.1,21.2),900,(1,.80,.54),.5,spot_size=2.35,spot_blend=.7)
for x in(-150,-100,-52,33,82,132): slamp(x,-20.6,-1)
# park across the road
ROOM[0]='park'
lbox('pk',-260,270,-112,-53.2,-2,-.9,'grasst'); ROOM[0]='row'; box('pk',-260,270,-175,-112,-2,-.9,'grasst'); ROOM[0]='park'
for x in range(-120,131,10): box('pkp',x-.3,x+.3,-54.4,-53.8,-1,2.6,'kerb')
for z in(.7,1.9): box('pkr',-120,130,-54.15,-54.05,z,z+.1,'black')
for k in range(250): 
    if k%1==0: box('pkb',-120+k,-119.94+k,-54.13,-54.07,-.7,2.2,'black')
Q=[]
for i in range(40):      # curved path
    a,b=i/40,(i+1)/40; px=lambda t:(-110+230*t,-92+16*math.sin(t*7)); (xa,ya),(xb,yb)=px(a),px(b); Q.append([(xa,ya-2.6,-.885),(xb,yb-2.6,-.885),(xb,yb+2.6,-.885),(xa,ya+2.6,-.885)])
quadm('pth',Q,'pave')
for x,y in((-60,-74),(-26,-99),(22,-101),(58,-76),(96,-100)): rod((x,y,-1),(x,y,10.5),.12,'dgrey',8); lathe('pl',x,y,[(.05,10.4),(.45,10.5),(.5,11.2),(.05,11.5)],'lamph',14); light('POINT',(x,y,10.0),420,(1,.82,.58),.5)
PT=[(-38,-64,27,9),(-62,-66,30,10.5),(-88,-63,26,9),(-118,-68,30,11),(46,-63,27,9),(70,-67,30,10),(98,-64,27,9.5),(128,-68,30,11),(-46,-104,30,11),(-84,-112,32,12),(52,-108,30,11),(88,-116,32,12),(-16,-128,25,9.5),(20,-134,25,9.5),(-120,-130,32,12),(124,-132,32,12),(-58,-146,30,11),(62,-150,30,11)]
for i,(x,y,h,r_) in enumerate(PT): tree2(x,y,h,r_,3000 if y>-90 else 1900,('lf1','lf2','lf3')[i%3],100+i,-.9,(.42,.72))
for i,x in enumerate((-28,-12,8,24)): shrub(x-4,x+4,-58.5,-55.8,-.9,2.6,600,('lf3','lf1')[i%2],300+i)
ROOM[0]='street'
for i,(x,h,r_) in enumerate(((-27,21,7),(-70,24,8.5),(-120,24,8.5),(37,20,6.5),(60,24,8),(108,24,8.5))): tree2(x,-18.6 if abs(x-5)>25 else -18.6,h,r_,2800,('lf2','lf1','lf3')[i%3],200+i,-.72,(.34,.58)); box('tg',x-1.5,x+1.5,-20.2,-17.2,-.74,-.66,'soil')
# ---------------------------------------------------------------- neighbours in the same row
def winq(x0,x1,y,z0_,z1,m,n=2,s=-1,fr='black'):
    f=.13; box('nw',x0+f,x1-f,min(y,y+s*.05),max(y,y+s*.05),z0_+f,z1-f,m)
    for a,b,c,d in((x0,x0+f,z0_,z1),(x1-f,x1,z0_,z1),(x0,x1,z0_,z0_+f),(x0,x1,z1-f,z1)): box('nwf',a,b,min(y,y+s*.12),max(y,y+s*.12),c,d,fr)
    for i in range(1,n): c=x0+(x1-x0)*i/n; box('nwm',c-.06,c+.06,min(y,y+s*.1),max(y,y+s*.1),z0_,z1,fr)
def nhouse(x0,x1,nf,seed,wall,trim,y0=0,y1=55,stilt=True):
    r=random.Random(seed); fh=10.6; w=x1-x0; b=5.2; z=0
    box('nh',x0,x1,y0+(22 if stilt else 0),y1,-1,fh,wall); 
    if stilt:
        for x in(x0+.6,x0+w*.5,x1-1.6): box('nc',x,x+1,y0,y0+1,-1,fh,wall)
        box('nsf',x0,x1,y0,y0+22,fh-.4,fh,'gceil'); box('nfl',x0,x1,y0-5,y0+22,-1.2,-.05,'conc'); light('POINT',(x0+w/2,y0+9,fh-2),120,(1,.82,.6),.6); box('ntl',x0+w/2-2,x0+w/2+2,y0+8.9,y0+9.1,fh-.5,fh-.42,'sign')
    for f in range(1,nf+1):
        z=f*fh; box('nh',x0,x1,y0,y1,z,z+fh,wall); box('ns',x0-.1,x1+.1,y0-b,y0,z-.7,z+.1,trim); dr=x0+w*(.12 if r.random()<.5 else .42); 
        winq(dr,dr+w*.42,y0,z+.1,z+8,r.choice(('wlit','wlit2','pane','pane','wlit3')),3); wx=dr+w*.5 if dr<x0+w*.3 else x0+w*.08; winq(wx,wx+w*.26,y0,z+3,z+7.6,r.choice(('wlit','pane','pane','wlit2')),2)
        if seed%3==0: box('nrl',x0,x1,y0-b,y0-b+.25,z+.1,z+3.2,wall); box('nrc',x0-.05,x1+.05,y0-b-.05,y0-b+.3,z+3.2,z+3.35,trim)
        elif seed%3==1: box('nrg',x0+.1,x1-.1,y0-b+.1,y0-b+.14,z+.2,z+3.2,'pane'); box('nrc',x0,x1,y0-b+.05,y0-b+.2,z+3.2,z+3.32,'steel')
        else:
            box('nrc',x0,x1,y0-b+.05,y0-b+.17,z+3.2,z+3.32,'black'); n=int(w/.55); [box('nrb',x0+k*w/n,x0+k*w/n+.07,y0-b+.08,y0-b+.14,z+.1,z+3.2,'black') for k in range(n)]
        if seed%2: box('nfn',x0+w*.36,x0+w*.36+.9,y0-b-.6,y0,z-.7,z+fh-.7,'slat' if seed%4==1 else 'stonec')
        for k in range(2): winq(x0+w*(.15+.45*k),x0+w*(.42+.45*k),y1,z+3,z+7.6,r.choice(('wlit','pane','pane','wlit2')),2,1)
    z=(nf+1)*fh; box('ns',x0-.1,x1+.1,y0-b,y1+.3,z-.7,z+.1,trim); [box('npp',a,b_,c,d,z+.1,z+3.3,wall) for a,b_,c,d in((x0,x1,y0-b,y0-b+.4),(x0,x1,y1-.1,y1+.3),(x0,x0+.4,y0-b+.4,y1-.1),(x1-.4,x1,y0-b+.4,y1-.1))]
    box('nmm',x0+w*.55,x1-.5,y0+22,y0+36,z,z+9,wall); lathe('ntk',x0+w*.7,y0+27,[(.1,z+9),(1.7,z+9.02),(1.75,z+12),(.6,z+12.8),(.1,z+12.85)],'sintex',18)
    box('ncw',x0,x0+.4,y0-16,y0,-1,4.5,wall); box('ncw',x1-.4,x1,y0-16,y0,-1,4.5,wall); box('nfp',x0+.4,x1-.4,y0-16,y0-5,-1.2,-.35,'pave' if abs(x0)<60 else 'conc')
    g=x0+w*.45; box('ncw',x0,g-.1 if 0 else x0+w*.18,y0-16.3,y0-15.8,-1,5,wall); box('ncw',x0+w*.82,x1,y0-16.3,y0-15.8,-1,5,wall); box('ngt',x0+w*.18,x0+w*.82,y0-16.15,y0-16.0,-.5,5.2,'dgrey'); [box('ngs',x0+w*.18,x0+w*.82,y0-16.2,y0-16.15,z_,z_+.12,trim) for z_ in(.4,1.5,2.6,3.7,4.8)]
ROOM[0]='near'
nhouse(-45.3,-12.6,3,7,'bwhite','conc'); nhouse(21.4,54.6,2,9,'bterra','kerb'); 
ROOM[0]='row'
nhouse(-79,-46.0,2,12,'bcream','kerb'); nhouse(-113,-79.8,3,13,'far3','conc',stilt=False); nhouse(-147,-113.8,2,20,'bwhite','kerb'); nhouse(55.3,88.5,3,11,'bcream','conc'); nhouse(89.2,122.5,2,14,'bwhite','kerb',stilt=False); nhouse(123.2,156.5,3,16,'far3','conc')
# ---------------------------------------------------------------- the town around, simple blocks with lit windows
ROOM[0]='far'
FQ={k:[] for k in('far1','far2','far3','pane','wlit','wlit2','wlit3','kerb')}
def blk(x0,x1,y0,y1,h,seed,faces='wens'):
    r=random.Random(seed); wl=r.choice(('far1','far2','far3')); bx5(FQ[wl],x0,x1,y0,y1,-1.2,h); bx5(FQ['kerb'],x0-.4,x1+.4,y0-.4,y1+.4,h,h+.6)
    if r.random()<.8: bx5(FQ[wl],x0+(x1-x0)*.5,x0+(x1-x0)*.8,y0+8,y0+20,h+.6,h+8.5)
    n=int(h//10.6)
    for f in range(n):
        z=f*10.6
        for fc in faces:
            L=(x1-x0) if fc in'we' else (y1-y0); k=max(2,int(L/11)); s=L/k
            for i in range(k):
                if r.random()<.18: continue
                m=r.choices(('pane','wlit','wlit2','wlit3'),(.62,.2,.12,.06))[0]; a=i*s+s*.22; b=a+s*.5; e=.06; zz,zt=z+2.6,z+7.6
                FQ[m].append({'w':[(x0+a,y0-e,zz),(x0+b,y0-e,zz),(x0+b,y0-e,zt),(x0+a,y0-e,zt)],'e':[(x0+b,y1+e,zz),(x0+a,y1+e,zz),(x0+a,y1+e,zt),(x0+b,y1+e,zt)],'n':[(x0-e,y0+b,zz),(x0-e,y0+a,zz),(x0-e,y0+a,zt),(x0-e,y0+b,zt)],'s':[(x1+e,y0+a,zz),(x1+e,y0+b,zz),(x1+e,y0+b,zt),(x1+e,y0+a,zt)]}[fc])
r=random.Random(3); sd=0
def rowb(xa,xb,y0,y1,faces='wens',hs=(22,32,32,43)):
    global sd; x=xa
    while x<xb-20: w=r.uniform(30,44); sd+=1; blk(x,x+w-r.choice((0,0,5)),y0+r.uniform(-2,2),y1,r.choice(hs)+r.uniform(-1,1),sd,faces); x+=w
rowb(-230,-147.5,-3,55); rowb(157,250,-3,55)                       # same row, further along
rowb(-230,250,78,132); rowb(-230,250,134,188,'we'); rowb(-260,280,214,268,'wns',(32,43,53)); rowb(-320,340,330,390,'w',(32,43,64)); rowb(-420,440,470,540,'w',(43,64,85)); rowb(-520,540,640,720,'w',(53,85,110))
rowb(-230,250,-232,-180,'we'); rowb(-230,250,-288,-235,'w'); rowb(-260,280,-372,-316,'e')
for s in(-1,1):
    for j,y0 in enumerate(range(-290,260,58)): 
        for i in range(3): sd+=1; x=s*(285+i*70)+5; blk(x-25,x+25,y0,y0+46,r.choice((32,43,43,64)),sd,'we'+('s' if s<0 else 'n'))
for k,q in FQ.items(): quadm('fq',q,k)
quadm('fgr',[[(-1500,-1500,-1.35),(1500,-1500,-1.35),(1500,1500,-1.35),(-1500,1500,-1.35)]],'farg')
ROOM[0]='row'; box('lane',-260,270,59.2,77,-2,-1.2,'asph'); box('lane2',-260,270,-179,-175.5,-2,-1.1,'asph')
ROOM[0]='far'
for i in range(26):
    x=r.uniform(-240,250); y=r.choice((66,198,-176,-303)); tree2(x,y+r.uniform(-2,2),r.uniform(22,32),r.uniform(7,11),520,('lf1','lf2','lf3')[i%3],400+i,-1.2,(.9,1.5))
ROOM[0]='row'; box('lane0',-60,70,55.42,59.2,-2,-1.15,'conc')
# street, park and neighbours sit lower than the stilt floor
par=set()
for t in('street','park','near','row','far'):
    for o in TAGS[t]:
        if o.parent: par.add(o.parent)
        else: o.location.z+=DS*F
for o in par: o.location.z+=DS*F
# ================================================================= the real house above, as plain solids: only for light and shadow
ROOM[0]='occ'
box('oc',-11.9,20.8,-.2,51.9,11.2,5*RS-.15,'ext'); box('oc',-11.9,12.8,51.9,55.3,11.2,11.6,'ext'); box('oc',12.8,20.8,51.9,55.3,11.2,5*RS-.15,'ext')
for f in range(1,6): box('oc',-11.95,20.82,-5.34,-.2,f*RS-.6,f*RS-.12,'ext'); box('oc',-11.95,12.8,51.9,55.3,f*RS-.6,f*RS-.12,'ext')
for f in range(1,5):
    for a,b,e_ in((-9.6,-2.4,26),(.4,10,60),(15,18,14)): l=light('AREA',((a+b)/2,-.6,f*RS+4.6),e_,(1,.68,.38),rot=(R(-90),0,0)); l.data.shape='RECTANGLE'; l.data.size=(b-a)*F; l.data.size_y=6*F
# ================================================================= CARS
ROOM[0]='cars'
xev9e().place(-7.2,33.4,90,0); hycross().place(.6,31.4,90,0); xuv700().place(-7.2,16.8,90,0)      # XEV 9e beside the charger on the left wall
crysta().place(3.0,-25.3,0,-1.7)      # parked on the road outside the gate, along the kerb
