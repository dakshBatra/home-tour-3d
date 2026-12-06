ROOM[0]='bed1'; RX,RY,SL,SH=13.13,19.0,10.43,8.2
UP[0]=0
# false ceiling tray
B=1.55
for a,b,c,d in((0,RX,0,B),(0,RX,17.04-B+.3,RY),(0,B,B,17.04-B+.3),(RX-B,RX,B,17.04-B+.3)): box('tray',a,b,c,d,DC,DC+.14,'ceil')
y1=17.04-B+.3
for a,b,c,d in((B-.09,RX-B+.09,B-.09,B+.015),(B-.09,RX-B+.09,y1-.015,y1+.09),(B-.09,B+.015,B,y1),(RX-B-.015,RX-B+.09,B,y1)): box('lip',a,b,c,d,DC-.012,DC+.26,'ceil')
for a,b,c,d in((B,RX-B,B-.3,B-.2),(B,RX-B,y1+.2,y1+.3),(B-.3,B-.2,B,y1),(RX-B+.2,RX-B+.3,B,y1)): box('cove',a,b,c,d,DC+.15,DC+.19,'cove')
box('trin',B-.6,RX-B+.6,B-.6,y1+.6,TC,TC+.1,'ceil')
for a,b,c,d in((B-.6,RX-B+.6,B-.63,B-.6),(B-.6,RX-B+.6,y1+.6,y1+.63),(B-.63,B-.6,B-.6,y1+.6),(RX-B+.6,RX-B+.63,B-.6,y1+.6)): box('trs',a,b,c,d,DC+.13,TC+.03,'ceil')
for (x,y) in [(.8,3),(.8,7.2),(.8,11.8),(.8,15.2),(12.2,4.6),(12.2,8.6),(12.2,11.8),(12.2,15.9),(4,.95),(9,.95),(4.2,16.3),(8.5,16.3)]:
    lathe('dl',x,y,[(.17,DC-.015),(.17,DC+.01)],'spot',20); lathe('dlr',x,y,[(.21,DC-.008),(.21,DC+.01)],'lac',24)
    light('SPOT',(x,y,DC-.05),13,size=.12,spot_size=1.5,spot_blend=.7)
# curtains
curtain('sheerL',.95,2.6,.32,.03,DC,'sheer',.07,.26); curtain('curtL',.08,1.2,.62,.03,DC,'curt',.13,.34)
curtain('sheerR',8.3,10.2,.32,.03,DC,'sheer',.07,.26); curtain('curtR',9.7,11.8,.62,.03,DC,'curt',.13,.34)
# ---------- BED WALL ----------
px=RX
for a,b in((3.42,6.45),(14.0,17.0)): box('artp',px-.06,px,a,b,.33,DC,'art')
for a,b in((6.52,8.35),(8.45,10.18),(10.22,11.95),(12.05,13.93)): box('pnl',px-.16,px-.02,a,b,.33,DC,'panel',.012)
for y in(6.485,8.4,12.0,13.965): box('ledv',px-.10,px-.05,y-.03,y+.03,.33,DC,'led')
# bed per plan: x 7.14-13.15, y 7.2-13.2
by0,by1=7.2,13.2; hx=px-.16
box('hb_back',hx-.18,hx,by0-.12,by1+.12,.2,4.35,'fab',.05)
n=15
for i in range(n):
    w=(by1-by0+.24)/n; box('hb',hx-.42,hx-.12,by0-.12+i*w+.005,by0-.12+(i+1)*w-.005,1.0,4.4,'fab',.13,5)
box('bed_base',7.14,hx-.2,by0,by1,.22,1.15,'fab',.1,5)
for x in(7.4,12.4):
    for y in(by0+.25,by1-.25): box('leg',x,x+.2,y-.1,y+.1,0,.25,'black')
matt=box('mattress',7.28,hx-.4,by0+.12,by1-.12,1.12,1.98,'linen',.18,6)
# analytic drapes: arc-length mapped over the mattress
mc=10.2
drape('duvet','x',7.36,11.0,mc,3.0,2.07,.62,'linen',.05,.075,.09)
drape('duvet_fold','x',9.9,11.02,mc,3.03,2.2,.6,'linen',.05,.05,.09)
drape('blanket','x',7.22,9.35,mc,3.1,2.17,1.0,'grey',.06,.055,.04,skew=.12,nf=3)
drape('throw','x',7.75,8.75,mc,3.17,2.25,1.15,'rust',.05,.05,.03,skew=.32,nf=5)
# fringe on throw
for sg in(-1,1):
    for i in range(46):
        a=7.78+i*.021+sg*.32; y=mc+sg*(3.27+.03*math.sin(i)); rod((a,y,1.12),(a+random.uniform(-.02,.02),y+sg*.02,.86),.006,'rust',5)
# pillows
R=math.radians
for y in(8.75,11.65):
    pillow('pb',2.5,1.75,.62,'linen',(12.05,y,2.75),(R(0),R(-62),R(0)) if 0 else (R(62),0,R(-90)))
    pillow('pb2',2.35,1.65,.6,'grey',(11.6,y+(.08 if y<10 else -.08),2.66),(R(54),0,R(-90)))
    pass
pillow('pr',1.9,1.15,.5,'rust',(11.0,10.2,2.5),(R(48),0,R(-90)))
# side tables per plan 1.33 x 1.76
for y0,y1 in((5.45,7.0),(13.4,14.96)):
    x0=RX-.1-1.33; box('stt',x0-.04,RX-.06,y0-.03,y1+.03,1.85,1.93,'marble',.015)
    with ins(): carcass('x',-1,RX-.08,x0+.05,y0,y1,.55,1.85,'lac')
    for z0_,z1_ in((.57,1.19),(1.21,1.84)): drawer('x',-1,x0+.05,1.0,y0,y1,z0_,z1_,'lac',th=.06,slide=.85,handle=.44)
    for a in(x0+.08,RX-.2):
        for b in(y0+.08,y1-.12): box('stl',a,a+.05,b,b+.05,0,.55,'brass')
    c=(y0+y1)/2; vase(x0+.75,c+(.3 if y0>10 else -.3),1.93,.55,.2,int(y0),.36,22)
    lathe('cup',x0+.4,c,[(.1,1.93),(.12,2.1)],'ceramic',20); box('bk',x0+.15,x0+.75,c-.05,c+.4,1.93,1.99,'paper',.01)
    # crystal pendant on the plan's bedside light point
    X=RX-.75; rod((X,c,DC),(X,c,5.75),.012,'black'); lathe('pc',X,c,[(.06,5.7),(.24,5.75),(.24,5.68)][:2],'brass',24)
    for r_,k,zb in((.23,16,4.55),(.14,10,4.4)):
        for i in range(k): a=6.283*i/k; rod((X+r_*math.cos(a),c+r_*math.sin(a),zb),(X+r_*math.cos(a),c+r_*math.sin(a),5.7),.026,'crystal',6)
    lathe('pb',X,c,[(.05,4.9),(.05,5.5)],'spot',12); light('POINT',(X,c,4.3),9,size=.2)
# bench, rug
box('rug',3.9,12.2,5.9,14.6,0,.06,'rug',.02)
bn=box('bench',5.35,6.85,8.2,12.2,.75,1.5,'fab',.22,7)
for x in(5.6,6.5):
    for y in(8.5,11.8): box('bl',x,x+.1,y,y+.1,.05,.8,'black')
box('tray',5.75,6.5,9.0,10.2,1.5,1.56,'black',.01); box('trb',5.85,6.35,9.2,9.9,1.56,1.66,'paper',.01); lathe('trc',6.2,10.02,[(.09,1.56),(.11,1.72)],'ceramic',20)
drape('benchthrow','y',11.0,11.75,6.1,.78,1.52,.62,'linen',.03,.035,.03,r=.2,nf=4,na=60,ns=90)
# ---------- TV WALL (LCD point on plan y=9.48) ----------
ty=9.48
box('tvm',0,.1,ty-3.3,ty+3.3,.33,DC,'rmarble'); 
for y in(ty-3.35,ty+3.35): box('tvl',.0,.07,y-.03,y+.03,.33,DC,'led')
box('tv',.14,.26,ty-2.38,ty+2.38,3.0,5.7,'tv',.015)
[drawer('x',1,1.14,.85,ty-3.2+k*6.4/3,ty-3.2+(k+1)*6.4/3,1.15,1.85,'lac',th=.06,slide=.8) for k in range(3)]
with ins(): carcass('x',1,.1,1.14,ty-3.2,ty+3.2,1.15,1.85,'lac',(ty-1.09,ty+1.04))
box('cont',.1,1.24,ty-3.24,ty+3.24,1.85,1.92,'marble',.01); box('conl',.15,.25,ty-3.1,ty+3.1,1.1,1.14,'led')
box('sb',.45,.75,ty-1.5,ty+1.5,1.92,2.1,'black',.03); vase(.7,ty+2.7,1.92,.7,.2,9,.35,20); box('cb',.4,1.0,ty-2.9,ty-2.2,1.92,2.0,'paper',.01); lathe('cbo',.7,ty-2.55,[(.05,2.0),(.17,2.08),(.2,2.2)],'ceramic')
# wall mouldings either side of TV panel
def mould(y0,y1,z0,z1,x=0):
    for a,b,c,d in((y0,y1,z0,z0+.08),(y0,y1,z1-.08,z1),(y0,y0+.08,z0+.08,z1-.08),(y1-.08,y1,z0+.08,z1-.08)): box('mo',x,x+.05,a,b,c,d,'wall',.004)
mould(1.6,5.6,.9,DC-.6); mould(13.3,15.2,.9,DC-.6)
for a,b in((2.75,4.45),): box('artf',.02,.1,a,b,4.2,6.7,'black',.01); box('arti',.1,.105,a+.07,b-.07,4.27,6.63,'art')
# ---------- WARDROBE per plan x 4.14-13.15, 2 ft deep ----------
nd=6; w=(RX-4.14)/nd
with ins():
    carcass('y',-1,18.97,17.1,4.14,RX,0,DC,'ward',[4.14+i*w-.025 for i in range(1,nd)],(7.3,))
    for i in range(nd):
        a=4.14+i*w+.06; b=4.14+(i+1)*w-.06
        if i in(0,1,3): hangers('y',18.0,a,b,7.0,3.2,4.2,8,i*11+2); BX('y','fold',17.5,18.6,a+.15,b-.15,.06,.5,('card','wick','ivory')[i%3])
        else:
            for z in(1.3,2.5,3.7,4.9,6.1):
                BX('y','cbh',18.3,17.2,a,b,z,z+.05,'ward'); [BX('y','fold',17.45,18.25,a+.08+q*.65,a+.65+q*.65,z+.05+k*.13,z+.05+k*.13+.12,CLO[(i*3+k+q+int(z))%12]) for k in range(3) for q in range(2)]
        BX('y','fold',17.5,18.3,a+.15,b-.15,7.36,8.1,('card','navy','ivory')[i%3])
for i in range(nd):
    a=4.14+i*w; hx_=a+w-.1 if i%2==0 else a+.1
    def ex(a=a,hx_=hx_):
        for p,q,r,s in((a+.2,a+w-.2,.6,.66),(a+.2,a+w-.2,DC-.5,DC-.44),(a+.2,a+.26,.66,DC-.5),(a+w-.26,a+w-.2,.66,DC-.5)): box('wdm',p,q,17.0,17.03,r,s,'ward')
        box('wdh',hx_-.025,hx_+.025,16.93,16.97,3.2,5.4,'brass')
    shutter('y',-1,17.1,a,a+w,.3,DC-.05,'ward','lo' if i%2==0 else 'hi',95,'Wardrobe',th=.07,extra=ex)
box('wdk',4.14,RX,17.05,17.2,0,.285,'ward')
# ---------- SEATING by the balcony ----------
chair(1.75,4.35,R(-105)); chair(4.75,2.05,R(40))
lathe('tt',2.35,1.95,[(.78,1.62),(.8,1.66),(.8,1.72),(.78,1.75)],'marble',48); lathe('tb',2.35,1.95,[(.42,0),(.38,.1),(.3,1.0),(.36,1.62)],'wood'); vase(2.35,1.95,1.75,.5,.17,3,.33,22)
