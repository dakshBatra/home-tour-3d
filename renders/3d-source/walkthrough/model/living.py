# ================= LIVING + DINING 23'0" x 16'0" =================
ROOM[0]='living'
LX0,LX1,LY0,LY1=-11.62,11.38,19.38,35.38
trayceil(LX0,LX1,LY0,LY1,1.7)
downlights([(x,20.2) for x in(-9.5,-5,1.2,4,7,10)]+[(x,34.6) for x in(-6,-.8,2.2,5,7.8,10.5)]+[(-10.8,24),(-10.8,28.5),(10.6,24.3),(10.6,28),(10.6,31.5)])
fan(5.56,28.6); fan(-1.3,24.6); ac(2.2,29.6)
chandelier(-7.1,27.07,7.2,1.35,e=70)
# --- panelled wall behind the sofa (plan top wall)
y=LY1
P=[.35,2.2,4.05,5.9,7.75,9.6,11.3]
for i in range(6): box('pnl',P[i]+.03,P[i+1]-.03,y-.12,y-.01,.33,DC,'lpanel',.012)
for i in(1,2,4,5): box('ledv',P[i]-.03,P[i]+.03,y-.07,y-.03,.33,DC,'led')
for x in(P[2]+.5,P[2]+.95,P[3]+.5,P[3]+.95): box('inl',x-.012,x+.012,y-.128,y-.12,.33,DC,'brass')
for x in(P[3]+.725,P[2]+.725):
    for z in(2.6,5.1,7.6): 
        v=[(x,y-.13,z+.45),(x+.07,y-.13,z+.07),(x+.28,y-.13,z),(x+.07,y-.13,z-.07),(x,y-.13,z-.45),(x-.07,y-.13,z-.07),(x-.28,y-.13,z),(x-.07,y-.13,z+.07)]; mesh('star',v,[tuple(range(8))],'brass')
mouldy(y,-8.0,-3.9,.9,8.4,-1); skirty(y,-11,-3.3,-1)
# --- TV wall on the Bedroom-1 side wall (plan bottom wall, x -0.38..11.38)
y=LY0
box('tvw',1.0,5.5,y,y+.14,0,DC,'walnut'); box('tvw',5.5,8.4,y,y+.12,0,DC,'whitem'); box('tvw',8.4,10.0,y,y+.10,0,DC,'blackm')
for k in range(1,3): box('gr',1.0+k*1.5-.008,1.0+k*1.5+.008,y+.135,y+.142,0,DC,'black')
for z in(4.6,6.0,7.4): box('shf',8.5,9.9,y+.1,y+.75,z,z+.09,'walnut',.008); box('shl',8.55,9.85,y+.12,y+.16,z-.03,z,'led')
vase(9.2,y+.45,6.09,.6,.16,21,.2,10); box('bk',8.7,9.5,y+.25,y+.65,4.69,4.85,'paper',.01); ring(9.2,y+.4,7.95,.24,.07,'white').rotation_euler=(R(90),0,0)
box('tv',3.05,7.95,y+.2,y+.32,3.3,6.1,'tv',.015); box('tvb',4,7,y+.12,y+.2,4,5.5,'black')
box('cons',1.0,10.0,y+.1,y+1.35,.55,1.45,'whitem',.015); box('consl',1.1,9.9,y+.2,y+.35,.5,.54,'led'); box('consu',1.0,10.0,y+.12,y+.16,1.9,1.94,'led')
box('sb',3.9,7.1,y+.6,y+.95,1.45,1.65,'black',.03); vase(1.9,y+.75,1.45,.8,.22,22,.45,24); vase(8.9,y+.8,1.45,.5,.18,23,.3,18,'green')
box('spk',10.15,10.75,y+.15,y+.8,0,1.9,'black',.02); lathe('spc',10.45,y+.82,[(.2,.5),(.2,.51)],'dgrey')
skirty(y,-.38,1,1); mouldy(y,-.2,.85,.9,8.4,1)
# --- right wall gallery
x=LX1; mouldx(x,26.6,34.9,.9,8.4,-1); skirtx(x,26.3,35.3,-1)
for i,(a,b,c,d) in enumerate(((28.0,29.3,5.6,7.3),(29.6,30.5,6.0,7.3),(29.6,31.2,4.2,5.7),(28.3,29.3,4.2,5.3),(30.8,31.7,6.0,7.3))): frameart('x',x,a,b,c,d,-1,'artbw' if i%2==0 else 'art')
# --- left wall (dining)
x=LX0
for a,b in((19.7,23.0),(23.3,28.1),(28.4,31.6),(31.9,35.0)): mouldx(x,a,b,.9,8.4,1)
skirtx(x,19.4,35.3,1)
for yc in(21.35,30.0): frameart('x',x,yc-.95,yc+.95,3.9,7.0,1,'artbw')
v=[];f=[];n=40      # arched bronze mirror, centred on the plan's wall light point y=25.7
pts=[(-1.1,2.2),(1.1,2.2)]+[(1.1*math.cos(math.pi*i/n),6.4+1.1*math.sin(math.pi*i/n)) for i in range(n+1)]
mesh('mir',[(x+.06,25.7+a,b) for a,b in pts],[tuple(range(len(pts)))],'mirror')
for i in range(len(pts)): a,b=pts[i],pts[(i+1)%len(pts)]; rod((x+.07,25.7+a[0],a[1]),(x+.07,25.7+b[0],b[1]),.035,'brass',8)
for yy in(24.0,27.4): rod((x,yy,6.1),(x+.35,yy,6.1),.025,'brass'); globe(x+.4,yy,6.1,.22); light('POINT',(x+.75,yy,6.1),5,size=.25)
# --- seating: three sofas, two corner tables, coffee table, rug as drawn
box('rug',2.2,8.95,27.0,33.2,0,.06,'rug',.02)
sofa(5.56,33.95,0,5.9,2.5,3,cus=((-1.95,'green',1.4,6),(-.45,'grey',1.25,-5),(1.95,'green',1.4,-7)))
sofa(1.45,30.1,90,5.0,2.5,2,cus=((-1.5,'rust',1.4,8),(1.5,'grey',1.5,-8)))
sofa(9.75,30.1,-90,5.0,2.5,2,cus=((-1.5,'grey',1.5,8),(1.5,'green',1.4,-8)))
for x in(1.45,9.7):
    box('ct',x-.75,x+.75,33.2,34.7,1.6,1.7,'marble',.02); lathe('ctb',x,33.95,[(.5,0),(.45,.08),(.12,.12),(.12,1.6)],'brass'); lathe('lb',x,33.95,[(.28,1.7),(.3,1.75),(.08,1.85),(.06,2.6)],'brass'); lathe('lsh',x,33.95,[(.5,2.5),(.38,3.4)],'shade',40); light('POINT',(x,33.95,2.95),7,size=.3)
box('cft',4.0,7.1,29.2,31.6,1.2,1.35,'marble',.04,5); lathe('cfb',4.8,30.4,[(.55,.06),(.55,1.2)],'walnut',48); lathe('cfb',6.25,30.4,[(.6,.06),(.6,1.2)],'marble',48)
vase(5.0,30.6,1.35,.45,.24,25,.42,26,'green'); box('bk',5.8,6.7,29.9,30.5,1.35,1.43,'paper',.01); box('bk',5.85,6.6,29.95,30.45,1.43,1.5,'rust',.01); lathe('bw',6.3,31.0,[(.06,1.35),(.22,1.45),(.26,1.6)],'ceramic')
potplant(10.7,27.0,4.2,3); potplant(-10.6,34.2,4.6,4,pr=.62,ph=1.3)
# --- dining: 10 seats on the drawn table centre (-7.1, 27.07)
dx,dy=-7.11,27.07
box('drug',dx-4.0,dx+4.0,dy-5.6,dy+4.4,0,.05,'rug',.02)
box('dt',dx-1.65,dx+1.65,dy-4.1,dy+4.1,2.35,2.52,'walnuty',.05,5)
for s in(-1,1): box('dtb',dx-.55,dx+.55,dy+s*2.3-.5,dy+s*2.3+.5,0,2.35,'walnutd',.12,6)
for i in range(4):
    yy=dy-3.0+2.0*i; dchair(dx-2.25,yy,-90,'dfab'); dchair(dx+2.25,yy,90,'dfab')
dchair(dx,dy-4.75,0,'dfab'); dchair(dx,dy+4.75,180,'dfab')
def setting(x,y,a):
    P=[lathe('pl',0,0,[(.26,2.52),(.43,2.56),(.425,2.57),(.28,2.54),(.27,2.538)],'white',40),lathe('pl2',0,0,[(.18,2.54),(.30,2.60),(.295,2.61),(.20,2.565),(.19,2.563)],'ceramic',40),lathe('gs',.42,.35,[(.11,2.52),(.015,2.535),(.015,2.8),(.1,2.9),(.12,3.1)],'glass2',24),box('nap',-.62,-.45,-.28,.28,2.52,2.54,'linen',.005),rod((.47,-.3,2.53),(.47,.12,2.53),.01,'brass',6)]; grp(x,y,a,P)
for i in range(4): yy=dy-3.0+2.0*i; setting(dx-1.15,yy,-90); setting(dx+1.15,yy,90)
setting(dx,dy-3.55,0); setting(dx,dy+3.55,180)
vase(dx,dy,2.52,.55,.25,27,.5,34,'green'); 
for s in(-1.3,1.3): lathe('cd',dx,dy+s,[(.12,2.52),(.1,2.6),(.03,2.65),(.03,3.2)],'brass',20); lathe('cdl',dx,dy+s,[(.04,3.2),(.04,3.75)],'white',12)
