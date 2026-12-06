# ================= BEDROOM-2  16'0" x 16'0" (blush guest-bedroom look) =================
ROOM[0]='bed2'
X0,X1,Y0,Y1=-3.25,12.75,35.75,51.75
trayceil(X0,X1,Y0,Y1,1.6,bb=3.6,notch=(11.75,37.38))
downlights([(x,50.9) for x in(-1.5,2,6,9.8)]+[(x,38.6) for x in(-1.6,2.5,6,9.6)]+[(-2.45,y) for y in(42,45,48)]+[(11.9,y) for y in(40.3,42,49.7)])
fan(4.6,44.6,'black','black'); ac(1.2,47.6)
# headboard wall: wallpaper with branches, LED frame (plan right wall)
px=X1
box('wp',px-.05,px,41.0,50.9,.33,DC,'wpap')
rnd=random.Random(12); v=[];f=[]; bv=[];bf=[]
def branch(y,z,a,L,w,dep):
    for i in range(int(L/.18)):
        a+=rnd.uniform(-.22,.22); y2,z2=y+.18*math.cos(a),z+.18*math.sin(a); w2=w*.965
        if not(41.1<y2<50.8 and 2.5<z2<DC-.1): return
        n_=(-math.sin(a),math.cos(a)); k=len(v); dq=k*.00002; v.extend([(px-.058-dq,y-n_[0]*w,z-n_[1]*w),(px-.058-dq,y2-n_[0]*w2,z2-n_[1]*w2),(px-.058-dq,y2+n_[0]*w2,z2+n_[1]*w2),(px-.058-dq,y+n_[0]*w,z+n_[1]*w)]); f.append((k,k+1,k+2,k+3)); y,z,w=y2,z2,w2
        if dep and rnd.random()<.17: branch(y,z,a+rnd.choice((-1,1))*rnd.uniform(.35,.9),L*rnd.uniform(.25,.45),w*.65,dep-1)
        if w<.032 and rnd.random()<.42:
            for q in range(rnd.randint(1,3)):
                t=rnd.uniform(0,6.28); r_=rnd.uniform(.05,.12); c=(y+rnd.uniform(-.14,.14),z+rnd.uniform(-.14,.14)); k=len(bv); P=[(c[0]+r_*math.cos(t)*u-r_*.45*math.sin(t)*s_,c[1]+r_*math.sin(t)*u+r_*.45*math.cos(t)*s_) for u,s_ in((-1,0),(-.3,-1),(.5,-.8),(1,0),(.5,.8),(-.3,1))]; bv.extend([(px-.1-k*.00001,*p) for p in P]); bf.append(tuple(range(k,k+6)))
for y,z,a,L in((50.7,4.2,2.5,7.5),(50.7,6.6,2.9,6),(41.2,5.2,.6,7),(41.2,8.2,-.1,5),(47,8.7,-2.4,4),(50.6,8.5,-2.9,4.5)): branch(y,z,a,L,.05,3)
mesh('twigs',v,f,'twig'); mesh('bloss',bv,bf,'bloss')
for y in(40.97,50.93): box('ledv',px-.09,px-.02,y-.03,y+.03,.33,DC,'led')
by0,by1=42.81,48.81; hx=px-.06; mc=(by0+by1)/2
box('hb_back',hx-.18,hx,by0-1.6,by1+1.6,.2,4.3,'blush',.05); box('hbl',hx-.1,hx-.02,by0-1.6,by1+1.6,4.3,4.36,'led')
n=23
for i in range(n): w=(by1-by0+3.2)/n; box('hb',hx-.42,hx-.12,by0-1.6+i*w+.005,by0-1.6+(i+1)*w-.005,.4,4.28,'blush',.13,5)
box('bed_base',6.75,hx-.2,by0,by1,.22,1.15,'blush',.1,5)
for i in range(14): w=(by1-by0-.2)/14; box('bf',6.66,6.86,by0+.1+i*w,by0+.1+(i+1)*w-.01,.25,1.12,'blush',.09,4)
box('mattress',6.9,hx-.4,by0+.12,by1-.12,1.12,1.98,'linen',.18,6)
drape('duvet','x',6.98,10.6,mc,3.0,2.07,.62,'ivory',.05,.075,.09); drape('duvet_fold','x',9.5,10.62,mc,3.03,2.2,.6,'cotton',.05,.05,.09)
drape('blanket','x',6.85,8.9,mc,3.1,2.17,1.0,'blush',.06,.055,.04,skew=.12,nf=3); drape('throw','x',7.4,8.3,mc,3.17,2.25,1.1,'clay',.05,.05,.03,skew=-.3,nf=5)
for y in(mc-1.5,mc+1.5): pillow('pb',2.5,1.75,.62,'cotton',(11.65,y,2.75),(R(62),0,R(-90))); pillow('pb2',2.35,1.6,.6,'blush',(11.2,y*.985+mc*.015,2.66),(R(54),0,R(-90)))
pillow('pr',1.9,1.1,.5,'clay',(10.6,mc,2.5),(R(48),0,R(-90)))
for y0,y1 in((41.1,42.7),(48.95,50.5)):
    x0=11.42; box('stt',x0-.04,hx-.42,y0-.03,y1+.03,1.85,1.93,'marble',.015)
    with ins(): carcass('x',-1,hx-.42,x0+.05,y0,y1,.6,1.85,'lac')
    for z0_,z1_ in((.62,1.21),(1.23,1.84)): drawer('x',-1,x0+.05,.8,y0,y1,z0_,z1_,'lac',th=.06,slide=.7)
    for a in(x0+.08,hx-.6):
        for b in(y0+.08,y1-.12): box('stl',a,a+.05,b,b+.05,0,.6,'brass')
    c=(y0+y1)/2; X=x0+.45; rod((X,c,DC),(X,c,5.35),.012,'brass'); lathe('cnp',X+(11.9-X),42 if c<45 else 49.7,[(.23,DC-.035),(.24,DC-.005),(.24,DC+.005)],'brass'); globe(X,c,5.05,.33); lathe('gc',X,c,[(.1,5.3),(.12,5.42)],'brass',20); light('POINT',(X,c,4.6),8,size=.3)
    vase(x0+.55,c+.35,1.93,.5,.16,int(y0),.3,18); box('bk',x0+.1,x0+.65,c-.6,c-.15,1.93,2.0,'clay',.01)
box('rug',4.2,12.0,41.3,50.3,0,.06,'rug',.02)
puff(5.75,mc,1.15,1.5,4.2,.8,'ivory',.04,8)
for x in(5.2,6.2):
    for y in(mc-1.8,mc+1.8): rod((x,y,.8),(x,y,.05),.04,'brass')
# TV wall on the plan's LCD point, y=44.7 (left wall)
ty=44.7
box('tvm',X0,X0+.1,41.45,47.95,.33,DC,'rmarble')
for y in(41.4,48.0): box('tvl',X0,X0+.07,y-.03,y+.03,.33,DC,'led')
box('tv',X0+.14,X0+.26,ty-2.38,ty+2.38,3.0,5.7,'tv',.015); box('con',X0+.1,X0+1.25,ty-3.1,ty+3.1,1.1,1.8,'lac',.02); flutes('x',X0+1.25,1,ty-3.1,ty+3.1,1.12,1.78,'lac',.14,.04); box('cont',X0+.1,X0+1.36,ty-3.14,ty+3.14,1.8,1.87,'marble',.01); box('conl',X0+.15,X0+.25,ty-3,ty+3,1.05,1.09,'led')
box('sb',X0+.5,X0+.8,ty-1.5,ty+1.5,1.87,2.05,'black',.03); vase(X0+.75,ty+2.6,1.87,.7,.2,9,.35,20); lathe('cbo',X0+.75,ty-2.5,[(.05,1.87),(.17,1.95),(.2,2.07)],'ceramic')
# arched mirror, globe light and chair in the rear-left corner
yc=49.75; n=36; pts=[(-.95,.35),(.95,.35)]+[(.95*math.cos(math.pi*i/n),6.0+.95*math.sin(math.pi*i/n)) for i in range(n+1)]
mesh('mir',[(X0+.06,yc+a,b) for a,b in pts],[tuple(range(len(pts)))],'mirror')
for i in range(len(pts)): a,b=pts[i],pts[(i+1)%len(pts)]; rod((X0+.07,yc+a[0],a[1]),(X0+.07,yc+b[0],b[1]),.04,'brass',8)
chair(-1.55,49.9,-115,'ivory'); lathe('tt',-2.5,48.35,[(.5,1.62),(.52,1.68),(.5,1.72)],'marble',40); lathe('tb',-2.5,48.35,[(.35,0),(.3,.06),(.05,.1),(.05,1.62)],'brass'); globe(-2.5,48.35,2.1,.36); light('POINT',(-1.9,48.4,2.6),5,size=.3)
# wardrobe per plan x 1.75-11.13, 2 ft deep
nd=6; w=(11.12-1.75)/nd
with ins():
    carcass('y',1,35.78,37.7,1.75,11.12,0,DC,'ward',[1.75+i*w-.025 for i in range(1,nd)],(7.3,))
    for i in range(nd):
        a=1.75+i*w+.06; b=1.75+(i+1)*w-.06
        if i in(0,2,3,5): hangers('y',36.75,a,b,7.0,3.2,4.3,8,i*13+5); BX('y','fold',36.1,37.3,a+.15,b-.15,.06,.5,('card','wick','blush')[i%3])
        else:
            for z in(1.3,2.5,3.7,4.9,6.1):
                BX('y','cbh',35.85,37.6,a,b,z,z+.05,'ward'); [BX('y','fold',36.6,37.5,a+.08+q*.68,a+.68+q*.68,z+.05+k*.13,z+.05+k*.13+.12,CLO[(i*5+k+q+int(z))%12]) for k in range(3) for q in range(2)]
        BX('y','fold',36.4,37.3,a+.15,b-.15,7.36,8.1,('ivory','card','clay')[i%3])
for i in range(nd):
    a=1.75+i*w; h_=a+w-.1 if i%2==0 else a+.1
    def ex(a=a,h_=h_):
        for p,q,r,s in((a+.2,a+w-.2,.6,.66),(a+.2,a+w-.2,DC-.5,DC-.44),(a+.2,a+.26,.66,DC-.5),(a+w-.26,a+w-.2,.66,DC-.5)): box('wdm',p,q,37.77,37.80,r,s,'ward')
        box('wdh',h_-.025,h_+.025,37.83,37.87,3.2,5.4,'brass')
    shutter('y',1,37.7,a,a+w,.3,DC-.05,'ward','lo' if i%2==0 else 'hi',95,'Wardrobe',th=.07,extra=ex)
box('wdk',1.75,11.12,37.6,37.75,0,.285,'ward')
# curtains on the slider
curtain('sheerL',-1.1,.7,51.35,.03,DC,'sheer',.07,.26); curtain('curtL',-2.6,-.7,51.05,.03,DC,'curt',.13,.34); curtain('sheerR',8.0,9.9,51.35,.03,DC,'sheer',.07,.26); curtain('curtR',9.4,11.0,51.05,.03,DC,'curt',.13,.34)
box('pel',-2.9,11.1,50.75,51.74,DC-.25,DC,'ceil')
for a,b in((35.85,37.6),): frameart('x',X0,a+.25,b-.25,4.3,6.7,1,'artbl')
skirtx(X0,41.0,41.4,1); skirtx(X0,48.05,51.7,1); skirtx(X0,35.8,37.7,1)
