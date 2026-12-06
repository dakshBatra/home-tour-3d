# Whole floor, coordinates in feet read from the CAD vectors. x=0,y=0 = Bedroom-1 inner corner; +y = plan up (east), +x = plan right (south)
RH,DC,DH,T,TC,SLAB=11.0,9.0,7.0,.375,9.75,.6; RS=RH+SLAB
ROOM[0]='shell'
def wall(x0,x1,y0,y1,z0=0,z1=RH,m='wall'): return box('wall',x0,x1,y0,y1,z0,z1,m)
WALLS=[ # full height
 (-12,-11.62,0,35.75),(-12,-11.62,35.75,46.12),(-12,-11.25,46.12,52.13),            # left outer wall
 (-12,-9.63,-.37,0),(-2.38,0,-.37,0),(10.43,15.0,-.37,0),(18.08,20.5,-.37,0),      # front (west) wall
 (-.38,0,0,15.5),(-.38,13.13,19.0,19.38),                                           # kitchen|bed1, bed1|living
 (13.135,13.865,18.38,21.63),(13.13,13.5,3.38,15.25),(13.13,13.87,16.25,18.38),                                 # bed1|toilet1, bed1|lift
 (16.25,20.5,6.88,7.25),(13.5,20.5,15.25,16.0),                                     # dress1|toilet1, toilet1|lift
 (20.5,20.87,-.37,15.25),(20.13,20.87,16.0,55.0),                                 # right outer wall
 (11.38,13.13,19.38,21.63),(11.38,16.88,21.63,22.37),(19.37,20.13,21.63,22.37),     # shaft, stair|lift
 (11.38,12.12,26.12,35.38),                                                         # living|stairs
 (-11.62,-3.25,35.38,35.75),(.25,11.38,35.38,35.75),(11.13,13.13,37.0,37.75),(13.13,20.13,37.0,37.38), # living|store, living|bed2, stairs|dress2
 (-3.63,-3.25,35.75,37.75),(-3.63,-3.25,41.0,51.75),(-11.62,-3.63,45.75,46.12),     # store|bed2, store|washing
 (-3.63,-1.25,51.75,52.13),(10.0,11.13,51.75,52.13),                                # rear (east) wall bed2
 (12.75,13.13,40.5,55.38),(15.87,20.13,44.88,45.25),(13.13,14.62,55.0,55.38),(16.75,20.87,55.0,55.38)]
COLS=[(-12,-11,-.37,1.63),(-12,-11,17.38,19.38),(-12,-11,35.38,37.38),(-12,-11,50.13,52.13),(11.87,13.87,-.37,.63),(11.38,13.87,18.38,19.38),(13.13,13.87,15.25,16.25),(20.13,20.87,15.25,16.25),(13.13,13.87,21.38,22.37),(11.13,12.12,35.38,37.38),(11.13,13.13,51.12,52.13),(20.13,20.87,21.38,22.37),(20.13,20.87,37.0,38.25),(20.13,20.87,50.87,52.13),(20.13,20.87,-.37,.88)]
e=.004
for w in WALLS: wall(*w)
for i,c in enumerate(COLS): wall(c[0]-e,c[1]+e,c[2]-e,c[3]+e)
# lintels above doors / openings, sills below windows   (x0,x1,y0,y1,top-of-opening)
for a,b,c,d,h in [(-.38,0,15.5,19.0,DH+.15),(13.5,16.25,6.88,7.25,DH+.15),(11.38,12.12,22.37,26.12,DH+.15),(-3.25,.25,35.38,35.75,DH+.15),(-3.63,-3.25,37.75,41.0,DH+.15),(13.13,15.87,44.88,45.25,DH+.15),(16.88,19.37,21.63,22.37,DH),
  (13.13,13.5,0,3.38,8.2),(12.75,13.13,37.75,40.5,8.2),(0,10.43,-.37,0,8.2),(-1.25,10.0,51.75,52.13,8.2),(-9.63,-2.38,-.37,0,7.6),(15.0,18.08,-.37,0,7.5),(14.62,16.75,55.0,55.38,7.6)]: wall(a,b,c,d,h,RH)
for a,b,c,d,h in [(-9.63,-2.38,-.37,0,3.35),(15.0,18.08,-.37,0,3.0),(14.62,16.75,55.0,55.38,5.0)]: wall(a,b,c,d,0,h)
# floors per room
for a,b,c,d,m in [(0,13.5,0,19.0,'floor'),(13.5,20.5,0,6.88,'floor'),(13.13,13.5,0,3.38,'floor'),(-.38,0,15.5,19.0,'floor'),(13.5,20.5,6.88,15.25,'tbeige'),
  (-11.62,-.38,0,19.38,'onyx'),(-11.62,12.12,19.38,35.38,'onyx'),(12.12,20.13,22.37,26.5,'onyx'),(-3.25,11.2,35.38,37.75,'floor'),(-3.25,12.75,37.75,51.75,'floor'),(12.75,20.13,37.38,44.88,'floor'),(13.13,20.13,44.88,55.0,'tbeige'),
  (-11.62,-3.25,35.75,45.75,'tile'),(-11.62,-3.63,46.12,52.13,'tile'),(-11.62,12.75,52.13,55.0,'tile'),(-11.62,20.5,-5.0,-.37,'tile'),(0,10.43,-.37,0,'tile'),(-1.25,10,51.75,52.13,'tile')]: box('floor_',a,b,c,d,-.2,0,m)
box('slabf',-12,20.87,-5.37,21.6,-.75,-.21,'ext'); box('slabf',-12,12.1,21.6,55.38,-.75,-.21,'ext'); box('slabf',12.1,20.87,21.6,26.45,-.75,-.21,'ext'); box('slabf',12.1,20.87,37.0,55.38,-.75,-.21,'ext')
ROOM[0]='ceil'
box('slabc',-12,20.87,-5.37,21.6,RH,RH+.6,'ceil'); box('slabc',-12,12.1,21.6,55.38,RH,RH+.6,'ceil'); box('slabc',12.1,20.87,21.6,26.5,RH,RH+.6,'ceil'); box('slabc',12.1,20.87,37.0,55.38,RH,RH+.6,'ceil')
ROOM[0]='shell'
# ---- doors
def frame(axis,a0,a1,w0,w1,h=DH,m='door'):
    f=.22
    for p,q,r,s_ in((a0,a0+f,0,h+.15),(a1-f,a1,0,h+.15),(a0+f-.002,a1-f+.002,h-.02,h+.15)):
        if axis=='y': box('dfr',w0-.04,w1+.04,p,q,r,s_,m,.01)
        else: box('dfr',p,q,w0-.04,w1+.04,r,s_,m,.01)
def leaf_(hx,hy,L,a0,a1,label,h=DH,m='door'):
    """hinged room door, built closed at angle a0, opens to a1"""
    with mv('hinge',label,'door',pivot=(hx,hy),ang=a1-a0,len=L,a0=a0):
        P=[box('leafd',.02,L,-.07,.07,.03,h-.03,m)]
        for sy in(-1,1): P+= [rod((L-.25,sy*.07,3.4),(L-.25,sy*.2,3.4),.03,'brass'),rod((L-.22,sy*.2,3.4),(L-.65,sy*.2,3.4),.028,'brass')]
        grp(hx,hy,a0,P)
DOORS=[('y',15.5,19.0,-.38,0),('y',22.37,26.12,11.38,12.12),('x',-3.25,.25,35.38,35.75),('y',37.75,41.0,-3.63,-3.25),('x',13.5,16.25,6.88,7.25),('x',13.13,15.87,44.88,45.25)]
for d in DOORS: frame(*d)
for (ax_,a0,a1,_w0,_w1),(q0,q1),m_ in zip(DOORS,((-.25,-.16),(11.55,11.65),(35.50,35.59),(-3.47,-3.38),(7.0,7.09),(45.0,45.09)),('door',)*6):
    for p,q,r,s_ in((a0+.2,a0+.31,.034,DH-.11),(a1-.31,a1-.2,.034,DH-.11),(a0+.2,a1-.2,DH-.11,DH),(a0+.2,a1-.2,0,.034)):
        m_='tile' if s_<.1 else 'door'
        if ax_=='y': box('stop',q0,q1,p,q,r,s_,m_)
        else: box('stop',p,q,q0,q1,r,s_,m_)
ROOM[0]='bed1'; leaf_(-.08,18.74,3.0,-90,0,'Master bedroom door')
ROOM[0]='living'; leaf_(11.47,22.62,3.26,90,180,'Main door',m='walnut')
ROOM[0]='bed2'; leaf_(-3.0,35.67,3.0,0,90,'Bedroom-2 door')
ROOM[0]='store'; leaf_(-3.55,40.74,2.75,-90,-180,'Store door')
ROOM[0]='toilet1'; leaf_(13.75,7.17,2.25,0,90,'Toilet door')
ROOM[0]='toilet2'; leaf_(13.38,45.17,2.25,0,90,'Toilet door'); ROOM[0]='shell'
# ---- sliders & windows (black aluminium)
def sl(x0,x1,y,out,SH=8.2):
    f=.17; mid=(x0+x1)/2
    def pan(a,b,yy):
        for p,q,r,s_ in((a,a+f,.05,SH-.12),(b-f,b,.05,SH-.12),(a+f,b-f,.05,.28),(a+f,b-f,SH-.32,SH-.12)): box('slf',p,q,yy-.06,yy+.06,r,s_,'black',.008)
        box('slg',a+f,b-f,yy-.01,yy+.01,.28,SH-.32,'glass')
    pan(x0+.1,mid+.1,y+out*.14)
    with mv('slide','Balcony door','door',vec=(-(mid-x0-.25),0),seg=(mid-.1,y,x1-.1,y)): pan(mid-.1,x1-.1,y)
    for p,q,r,s_ in((x0,x0+.1,0,SH),(x1-.1,x1,0,SH),(x0,x1,SH-.12,SH),(x0,x1,0,.05)): box('slo',p,q,min(y-out*.1,y+out*.26),max(y-out*.1,y+out*.26),r,s_,'black')
def win(x0,x1,y,z0,z1,n=2,frost=False):
    f=.14
    for p,q,r,s_ in((x0,x0+f,z0,z1),(x1-f,x1,z0,z1),(x0,x1,z0,z0+f),(x0,x1,z1-f,z1)): box('wf',p,q,y-.08,y+.08,r,s_,'black',.008)
    for i in range(1,n): c=x0+(x1-x0)*i/n; box('wm',c-f/2,c+f/2,y-.07,y+.07,z0,z1,'black')
    box('wg',x0+f,x1-f,y-.01,y+.01,z0+f,z1-f,'frost' if frost else 'glass')
ROOM[0]='bed1'; sl(0,10.43,-.11,-1); ROOM[0]='bed2'; sl(-1.25,10.0,51.86,1); ROOM[0]='shell'
win(-9.63,-2.38,-.18,3.35,7.6,3); win(15.0,18.08,-.18,3.0,7.5); win(14.62,16.75,55.18,5.0,7.6,1,True)
# ---- balconies
def rail(x0,x1,y):
    for z in(.5,3.55): box('rail',x0,x1,y-.05,y+.05,z,z+.1,'black')
    x=x0
    while x<x1: box('bl',x,x+.045,y-.025,y+.025,.5,3.6,'black'); x+=.36
box('bal',-12,20.87,-5.37,-5.0,-.6,.45,'ext'); rail(-12,20.87,-5.18); box('bal',-12,12.9,55.0,55.38,-.6,.45,'ext'); rail(-12,12.75,55.19)
for a,b,c,d in((-12,-11.62,-5.37,-.37),(20.5,20.87,-5.37,-.37),(-12,-11.62,52.13,55.38)): box('bals',a,b,c,d,-.6,3.6,'ext')
ROOM[0]='ceil'; box('balc',-12,20.87,-5.6,-.37,RH-.05,RH+.6,'ext'); ROOM[0]='shell'
# ---- surroundings
ROOM[0]='out'
def tree(x,y,zc,R_,n,m):
    v=[];f=[]; blobs=[(random.gauss(0,R_*.45),random.gauss(0,R_*.4),random.gauss(0,R_*.4),R_*random.uniform(.35,.6)) for _ in range(14)]
    for i in range(n):
        bx,by,bz,r=random.choice(blobs); d=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized()*r*random.uniform(.6,1)
        p=Vector((x+bx,y+by,zc+bz))+d; a=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized(); b=a.orthogonal().normalized(); s=random.uniform(.13,.26)
        k=len(v); v+= [p-a*s,p+b*s*.5,p+a*s,p-b*s*.5]; f.append((k,k+1,k+2,k+3))
    mesh('tree',v,f,m); rod((x,y,-14),(x,y,zc),.5,'wood')
for sgn,y00 in((-1,0),(1,55)):
    for x,y,z,R_,m in((-19,24,1,6.5,'leaf'),(-8,28,.5,6.5,'leaf2'),(3,30,0,6.5,'leaf2'),(13,25,-.5,6,'leaf'),(24,32,1.5,8,'leaf'),(-30,36,2,8,'leaf2'),(36,38,1,8,'leaf2'),(-2,44,0,8,'leaf'),(14,48,1,9,'leaf')): tree(x,y00+sgn*y,z,R_,15000,m)
box('ground',-400,400,-400,400,-14.6,-14,'lawn')
for sgn,y00 in((-1,-5),(1,55)):
    box('road',-400,400,y00+sgn*52-13,y00+sgn*52+13,-14,-13.9,'road')
    q=lambda a,b:(min(y00+sgn*a,y00+sgn*b),max(y00+sgn*a,y00+sgn*b))
    box('pave',-30,40,*q(0,13),-14,-13.93,'pave'); box('cw',-32,42,*q(13,13.7),-14,-9,'bcream'); box('cwc',-32.2,42.2,*q(12.8,13.9),-9,-8.7,'ext')
    for d in(37.5,66.5): box('foot',-400,400,*q(d-1.5,d+1.5),-14,-13.6,'ext')
    for d,st in((19,16),(70,21)):
        x=-170
        while x<170: tree(x+random.uniform(-3,3),y00+sgn*(d+random.uniform(-1.5,1.5)),-1.5+random.uniform(-1.5,1.5),random.uniform(5,6.8),4200,random.choice(('leaf','leaf2','leaf'))); x+=st
    v=[];f=[]
    for i in range(26000):
        p=Vector((random.uniform(-31,41),y00+sgn*random.uniform(10.2,12.6),random.uniform(-13.9,-10.6))); d_=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized()*.3; b_=d_.orthogonal().normalized()*.12; k=len(v); v+=[p-d_,p-b_,p+d_,p+b_]; f.append((k,k+1,k+2,k+3))
    mesh('hedge',v,f,'hedge')
def bld(x0,x1,y0,y1,h,m,seed):
    r_=random.Random(seed); z0=-14; box('bld',x0,x1,y0,y1,z0,z0+h,m); box('par',x0-.6,x1+.6,y0-.6,y1+.6,z0+h,z0+h+.8,'ext'); nf=int(h//11)
    box('tank',x0+3,x0+9,(y0+y1)/2-3,(y0+y1)/2+3,z0+h+.8,z0+h+7,'ext')
    for fl in range(nf):
        zb=z0+fl*11
        for face in(y0,y1):
            s=-1 if face==y0 else 1; n=max(2,int((x1-x0)//9)); w=(x1-x0)/n
            for i in range(n):
                a=x0+i*w+w*.22; b=x0+i*w+w*.78; box('bw',a,b,min(face,face+s*.1),max(face,face+s*.1),zb+3,zb+8.2,'bglass'); box('bwf',a-.3,b+.3,min(face,face+s*1.4),max(face,face+s*1.4),zb+8.4,zb+8.8,'ext')
            if r_.random()<.8: a=x0+r_.randint(0,n-2)*w; box('bb',a,a+2*w,min(face,face+s*4),max(face,face+s*4),zb-.3,zb+.3,'ext'); [box('bbr',a,a+2*w,face+s*3.9-.06,face+s*3.9+.06,zb+q,zb+q+.15,'black') for q in(1,2,3.2)]
        for face,s in((x0,-1),(x1,1)):
            for i in range(3): a=y0+(y1-y0)*(i+.3)/3; box('bw',min(face,face+s*.1),max(face,face+s*.1),a,a+5,zb+3,zb+8,'bglass')
for sgn,y00 in((-1,-5),(1,55)):
    x=-190; i=0
    while x<190:
        w=random.uniform(34,48); ya,yb=y00+sgn*78,y00+sgn*118; bld(x,x+w-5,min(ya,yb),max(ya,yb),random.choice((24,34,34,44)),random.choice(('ext','bcream','bterra','bwhite')),i+60); x+=w; i+=1
bld(-62,-26,2,50,34,'bcream',7); bld(34,74,0,52,34,'bwhite',8)
ROOM[0]='shell'
