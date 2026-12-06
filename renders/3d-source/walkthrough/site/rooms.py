# ================= ground floor rooms from the drawing (GFL): drawing room 12'0" x 16'0", bedroom 11'7 1/2" x 16'0" with its toilet 7'0" x 9'0",
# an outer toilet 7'0" x 4'7 1/2" that opens to the rear setback, and the rear setback itself.
M.update(olive=mat('olive',(.155,.165,.085),.95,sheen=.4,bump=.5,bscale=380),sagep=mat('sagep',(.30,.31,.215),.85))
src_=open(MD+'/shell.py').read(); exec(src_[src_.index('def frame('):src_.index('DOORS=')]); exec(src_[src_.index('def win('):src_.index("ROOM[0]='bed1'; sl(")])
H_=10.6; FY,FI,RY,RI=35.37,35.74,52.11,51.74            # front wall outer/inner face, rear wall outer/inner face
DD=(-2.74,.77); BD=(1.14,4.64); SD2=(-8.86,-1.24); SD1=(3.14,10.01); D3=(13.13,15.89); V1=(17.01,19.01); TD=(37.74,40.49)
def WL(t,a,b,c,d,z0=0,z1=H_,m='wall'):
    q=ROOM[0]; ROOM[0]=t; box('wall',a,b,c,d,z0,z1,m); ROOM[0]=q
# ---- front wall: parking face, then the room faces, with the two doors side by side at the partition
for a,b in((-11.23,DD[0]),(DD[1],BD[0]),(BD[1],11.18)): WL('gpark',a,b,FY,FY+.185,0,H_,'gwall')
for a,b in(DD,BD): WL('gpark',a,b,FY,FY+.185,DC-1.85,H_,'gwall')
WL('gdrg',-11.23,DD[0],FY+.185,FI); WL('gdrg',DD[0],DD[1],FY+.185,FI,DH+.15); WL('groom',BD[1],11.13,FY+.185,FI); WL('groom',BD[0],BD[1],FY+.185,FI,DH+.15)
WL('gpark',DD[0],DD[1],FY,FY+.185,DH+.15,DC-1.85,'gwall'); WL('gpark',BD[0],BD[1],FY,FY+.185,DH+.15,DC-1.85,'gwall')
# partition between the two rooms (4 1/2"), party wall and columns on the north side, the bedroom's corner by the stairs
WL('gdrg',.77,.955,FI,RI); WL('groom',.955,1.14,FI,RI)
WL('gdrg',-12.0,-11.23,FY,RY,0,H_,'wall'); WL('gdrg',-11.23,-10.98,FI,37.37); WL('gdrg',-11.23,-10.98,50.13,RI)
WL('groom',11.13,12.76,FY+.185,37.74); WL('groom',11.13,12.76,51.13,RI)
# bedroom | toilets wall with the toilet door, wall between the two toilets, south party wall
WL('groom',12.76,12.945,TD[1],RI); WL('groom',12.76,12.945,TD[0],TD[1],DH+.15); WL('gbath',12.945,13.13,TD[1],46.74); WL('gbath',12.945,13.13,TD[0],TD[1],DH+.15); WL('gwc',12.945,13.13,46.74,RI)
WL('gbath',13.13,20.13,46.74,46.925); WL('gwc',13.13,20.13,46.925,47.11); WL('gbath',20.13,20.88,37.74,46.74,0,H_,'gwall'); WL('gwc',20.13,20.88,46.74,RY,0,H_,'gwall')
# rear wall: room face inside, setback face outside, with the two sliders, the outer toilet door and its vent
for t,a,b in(('gdrg',-11.23,SD2[0]),('gdrg',SD2[1],.77),('groom',1.14,SD1[0]),('groom',SD1[1],11.13)): WL(t,a,b,RI,RI+.185)
WL('gdrg',SD2[0],SD2[1],RI,RI+.185,8.2); WL('groom',SD1[0],SD1[1],RI,RI+.185,8.2); WL('gdrg',.77,.955,RI,RI+.185); WL('groom',.955,1.14,RI,RI+.185)
for t,a,b in(('gwc',D3[1],V1[0]),('gwc',V1[1],20.13)): WL(t,a,b,RI,RI+.185)
WL('gwc',D3[0],D3[1],RI,RI+.185,DH+.15); WL('gwc',V1[0],V1[1],RI,RI+.185,0,5.4); WL('gwc',V1[0],V1[1],RI,RI+.185,7.4)
for a,b in((-11.23,SD2[0]),(SD2[1],SD1[0]),(SD1[1],D3[0]),(D3[1],V1[0]),(V1[1],20.13)): WL('grear',a,b,RI+.185,RY,0,H_,'gwall')
for a,b,z0 in((SD2[0],SD2[1],8.2),(SD1[0],SD1[1],8.2),(D3[0],D3[1],DH+.15)): WL('grear',a,b,RI+.185,RY,z0,H_,'gwall')
WL('grear',V1[0],V1[1],RI+.185,RY,0,5.4,'gwall'); WL('grear',V1[0],V1[1],RI+.185,RY,7.4,H_,'gwall'); WL('grear',11.13,13.13,51.13,RY,0,H_,'gwall')
# ---- floors
ROOM[0]='gdrg'; box('floor_',-11.23,.77,FI,RI,-.2,0,'onyx')
ROOM[0]='groom'; box('floor_',1.14,12.76,FI,RI,-.2,0,'floor'); box('floor_',12.76,13.13,TD[0],TD[1],-.2,0,'floor')
# ---- doors
ROOM[0]='gpark'
for a,b in(DD,BD): frame('x',a,b,FY,FI)
for a0,a1 in(DD,BD):
    for p,q,r_,s_ in((a0+.2,a0+.31,0,DH-.02),(a1-.31,a1-.2,0,DH-.02),(a0+.2,a1-.2,DH-.11,DH),(a0+.2,a1-.2,0,.034)): box('stop',p,q,FY+.14,FY+.23,r_,s_,'door')
ROOM[0]='gdrg'; leaf_(DD[1]-.22,FY+.29,DD[1]-DD[0]-.47,180,90,'Drawing room door',m='walnut')
ROOM[0]='groom'; leaf_(BD[0]+.22,FY+.29,BD[1]-BD[0]-.47,0,90,'Bedroom door',m='walnut')
words('DRAWING',.24,(DD[0]+DD[1])/2,FY-.02,7.75,'sign',.03,'w',1.25); words('BEDROOM',.24,(BD[0]+BD[1])/2,FY-.02,7.75,'sign',.03,'w',1.25)
ROOM[0]='groom'; frame('y',TD[0],TD[1],12.76,13.13); ROOM[0]='gbath'; leaf_(13.0,TD[0]+.22,TD[1]-TD[0]-.47,90,0,'Toilet door')
ROOM[0]='gwc'; frame('x',D3[0],D3[1],RI,RY); leaf_(D3[0]+.22,RI+.12,D3[1]-D3[0]-.47,0,-88,'Outer toilet door')
win(V1[0],V1[1],RI+.12,5.4,7.4,1,True)
# ---- the two rear sliders (SD1, SD2), like the balcony sliders upstairs
def sl2(x0,x1,y,lab,SH=8.2):
    f=.17; mid=(x0+x1)/2
    def pan(a,b,yy):
        for p,q,r,s_ in((a,a+f,.05,SH-.12),(b-f,b,.05,SH-.12),(a+f,b-f,.05,.28),(a+f,b-f,SH-.32,SH-.12)): box('slf',p,q,yy-.06,yy+.06,r,s_,'black',.008)
        box('slg',a+f,b-f,yy-.01,yy+.01,.28,SH-.32,'glass')
    pan(x0+.1,mid+.1,y+.14)
    with mv('slide',lab,'door',vec=(-(mid-x0-.25),0),seg=(mid-.1,y,x1-.1,y)): pan(mid-.1,x1-.1,y)
    for p,q,r,s_ in((x0,x0+.1,0,SH),(x1-.1,x1,0,SH),(x0,x1,SH-.12,SH),(x0,x1,0,.05)): box('slo',p,q,y-.1,y+.26,r,s_,'black')
ROOM[0]='gdrg'; sl2(SD2[0],SD2[1],51.86,'Sliding door'); ROOM[0]='groom'; sl2(SD1[0],SD1[1],51.86,'Sliding door')
# =============================================================== DRAWING ROOM
ROOM[0]='gdrg'; X0,X1,Y0,Y1=-11.23,.77,FI,RI
trayceil(X0,X1,Y0,Y1,1.6); chandelier(-5.6,43.74,7.25,1.2,seed=7,e=55)
downlights([(x,y) for x in(-10.1,-.35) for y in(38.2,43.7,49.3)]+[(x,y) for x in(-7.6,-3.6) for y in(36.6,50.9)],z=DC,e=12)
# sofas along the north wall facing the TV on the partition, a three-seater along the front wall, two coffee tables, corner tables
sofa(-9.8,47.2,90,5.6,2.7,3,'bouc',((-1.8,'olive',1.4,8),(1.8,'rust',1.3,-8))); sofa(-9.8,41.3,90,5.6,2.7,3,'bouc',((-1.8,'rust',1.3,8),(1.8,'olive',1.4,-8)))
sofa(-5.7,37.14,180,5.8,2.7,3,'ivory',((-2.0,'olive',1.4,6),(0,'grey',1.25,-5),(2.0,'rust',1.4,-7)))
for y0,y1 in((45.6,48.4),(39.6,42.4)):
    box('ctt',-7.27,-5.57,y0,y1,1.25,1.35,'walnut',.02); box('ctm',-7.17,-5.67,y0+.1,y1-.1,1.18,1.25,'black')
    for a in(-7.15,-5.75):
        for b in(y0+.12,y1-.22): box('ctl',a,a+.1,b,b+.1,0,1.2,'brass')
    vase(-6.42,(y0+y1)/2+.5,1.35,.5,.16,int(y0),.3,18,'green'); box('ctb',-6.9,-6.1,(y0+y1)/2-.9,(y0+y1)/2-.3,1.35,1.48,('rust','olive')[int(y0)%2],.01)
for y0,y1 in((36.13,37.67),(50.03,51.56)):
    lathe('st',-9.9,(y0+y1)/2,[(.7,1.85),(.72,1.92),(.7,1.98)],'marble',36); lathe('stb',-9.9,(y0+y1)/2,[(.45,0),(.45,.05),(.1,.1),(.1,1.85)],'black',20)
    lathe('lb',-9.9,(y0+y1)/2,[(.25,1.98),(.18,2.2),(.04,2.3),(.04,3.1)],'brass',20); lathe('ls',-9.9,(y0+y1)/2,[(.5,3.0),(.36,3.8)],'shade',28); light('POINT',(-9.9,(y0+y1)/2,3.4),10,size=.25)
box('rug',-8.4,-3.9,38.6,49.4,0,.05,'rug',.015)
# TV wall on the partition
ty=44.42; box('tvp',X1-.09,X1,40.4,48.4,.33,DC,'sagep'); box('tvm',X1-.15,X1-.09,41.4,47.4,.33,DC,'marble')
for y in(41.36,47.44): box('tvl',X1-.13,X1-.09,y-.03,y+.03,.33,DC,'led')
box('tv',X1-.30,X1-.18,ty-2.38,ty+2.38,3.0,5.7,'tv',.015); box('con',X1-1.25,X1-.15,ty-3.3,ty+3.3,1.1,1.8,'walnut',.02); box('cont',X1-1.30,X1-.15,ty-3.34,ty+3.34,1.8,1.87,'marble',.01); box('conl',X1-.3,X1-.2,ty-3.2,ty+3.2,1.05,1.09,'led')
box('sb',X1-.8,X1-.5,ty-1.5,ty+1.5,1.87,2.05,'black',.03); vase(X1-.75,ty+2.75,1.87,.7,.2,23,.35,20,'green'); lathe('cbo',X1-.75,ty-2.7,[(.05,1.87),(.17,1.95),(.2,2.07)],'ceramic')
# split AC above the sofas, art on the front wall, plants, curtains on the slider
box('acu',X0,X0+.75,42.7,45.7,7.55,8.55,'white',.06); box('acg',X0+.6,X0+.77,42.8,45.6,7.6,7.75,'steel')
frameart('y',Y0,-8.3,-5.6,4.4,6.8,1,'art'); frameart('y',Y0,-5.2,-3.1,4.4,6.8,1,'artbw')
potplant(-.12,49.95,5.4,81,'plant','clay',.6,1.4)
curtain('sheerA',-8.6,-6.4,51.35,.03,DC,'sheer',.07,.26); curtain('curtA',-10.4,-8.4,51.05,.03,DC,'curt',.13,.34); curtain('sheerB',-3.6,-1.4,51.35,.03,DC,'sheer',.07,.26); curtain('curtB',-1.6,.4,51.05,.03,DC,'curt',.13,.34)
box('pel',-10.8,.6,50.75,51.74,DC-.25,DC,'ceil')
skirtx(X0+.25,37.4,50.1,1); skirty(Y0,-10.98,DD[0],1); skirtx(X1,Y0+.1,40.35,-1); skirtx(X1,48.45,Y1-.05,-1)
# =============================================================== BEDROOM
ROOM[0]='groom'; X0,X1,Y0,Y1=1.14,12.76,FI,RI
trayceil(X0,X1,Y0,Y1,1.6,notch=(11.13,37.74))
downlights([(x,y) for x in(2.4,5.6,9.2) for y in(37.0,50.6)]+[(2.3,y) for y in(41.4,45.8,50.2)]+[(11.9,y) for y in(39.0,41.9,49.7)])
fan(6.9,44.2,'black','black')
box('acu',X1-.75,X1,51.0-3.4,51.0-.4,7.55,8.55,'white',.06) if 0 else box('acu',2.4,5.4,FI,FI+.75,7.65,8.6,'white',.06)
# headboard wall: fluted walnut, olive headboard (same bed as Bedroom-2 upstairs, which stands straight above)
px=X1; flutes('x',px,-1,40.9,50.9,.33,DC,'walnut',.20,.07)
for y in(40.86,50.94): box('ledv',px-.09,px-.02,y-.03,y+.03,.33,DC,'led')
by0,by1=42.81,48.81; hx=px-.10; mc=(by0+by1)/2
box('hb_back',hx-.18,hx,by0-1.6,by1+1.6,.2,4.45,'olive',.05); box('hbl',hx-.1,hx-.02,by0-1.6,by1+1.6,4.45,4.51,'led')
for i in range(6):
    w=(by1-by0+3.2)/6
    for z0_,z1_ in((.5,2.45),(2.47,4.42)): box('hb',hx-.40,hx-.12,by0-1.6+i*w+.01,by0-1.6+(i+1)*w-.01,z0_,z1_,'olive',.10,4)
box('bed_base',6.75,hx-.2,by0,by1,.30,1.15,'walnut',.03); box('bdp',7.1,hx-.4,by0+.35,by1-.35,0,.30,'black'); box('bdl',7.08,hx-.5,by0+.33,by1-.33,.27,.30,'led')
box('mattress',6.9,hx-.4,by0+.12,by1-.12,1.12,1.98,'linen',.18,6)
drape('duvet','x',6.98,10.6,mc,3.0,2.07,.62,'ivory',.05,.075,.09); drape('duvet_fold','x',9.5,10.62,mc,3.03,2.2,.6,'cotton',.05,.05,.09)
drape('blanket','x',6.85,8.9,mc,3.1,2.17,1.0,'olive',.06,.055,.04,skew=.12,nf=3); drape('throw','x',7.4,8.2,mc,3.17,2.25,1.1,'rust',.05,.05,.03,skew=-.3,nf=5)
for y in(mc-1.5,mc+1.5): pillow('pb',2.5,1.75,.62,'cotton',(11.6,y,2.75),(R(62),0,R(-90))); pillow('pb2',2.35,1.6,.6,'olive',(11.15,y*.985+mc*.015,2.66),(R(54),0,R(-90)))
pillow('pr',1.9,1.1,.5,'rust',(10.55,mc,2.5),(R(48),0,R(-90)))
for y0,y1 in((41.1,42.7),(48.95,50.5)):
    x0=11.38; box('stt',x0-.04,hx-.42,y0-.03,y1+.03,1.85,1.93,'marble',.015)
    with ins(): carcass('x',-1,hx-.42,x0+.05,y0,y1,.6,1.85,'walnutyl')
    for z0_,z1_ in((.62,1.21),(1.23,1.84)): drawer('x',-1,x0+.05,.8,y0,y1,z0_,z1_,'walnutyl',th=.06,slide=.7)
    for a in(x0+.08,hx-.6):
        for b in(y0+.08,y1-.12): box('stl',a,a+.05,b,b+.05,0,.6,'brass')
    c=(y0+y1)/2; X=x0+.45; rod((X,c,DC),(X,c,5.75),.012,'brass'); lathe('pd',X,c,[(.05,5.75),(.10,5.70),(.34,4.95),(.35,4.90)],'shade',28); light('POINT',(X,c,4.7),8,size=.3)
    vase(x0+.5,c+.32,1.93,.5,.16,int(y0)+4,.3,18,'green'); box('bk',x0+.1,x0+.62,c-.6,c-.15,1.93,2.0,'rust',.01)
box('rug',4.2,12.0,41.3,50.3,0,.06,'rug',.02)
puff(5.75,mc,1.15,1.5,4.2,.8,'bouc',.04,8)
for x in(5.2,6.2):
    for y in(mc-1.8,mc+1.8): rod((x,y,.8),(x,y,.05),.04,'black')
# TV wall on the partition, opposite the bed
ty=mc
box('tvp',X0,X0+.09,41.0,50.6,.33,DC,'sagep'); box('tvm',X0+.09,X0+.15,42.2,49.4,.33,DC,'marble')
for y in(42.16,49.44): box('tvl',X0+.09,X0+.13,y-.03,y+.03,.33,DC,'led')
box('tv',X0+.18,X0+.30,ty-2.38,ty+2.38,3.0,5.7,'tv',.015); box('con',X0+.15,X0+1.25,ty-3.3,ty+3.3,1.1,1.8,'walnut',.02); box('cont',X0+.15,X0+1.30,ty-3.34,ty+3.34,1.8,1.87,'marble',.01); box('conl',X0+.2,X0+.3,ty-3.2,ty+3.2,1.05,1.09,'led')
box('sb',X0+.5,X0+.8,ty-1.5,ty+1.5,1.87,2.05,'black',.03); vase(X0+.75,ty+2.75,1.87,.7,.2,19,.35,20,'green'); lathe('cbo',X0+.75,ty-2.7,[(.05,1.87),(.17,1.95),(.2,2.07)],'ceramic')
# wardrobe along the front wall, beside the door (not on the drawing)
WA,WB=5.0,11.12; nd=4; w=(WB-WA)/nd
carcass('y',1,35.78,37.7,WA,WB,0,DC,'ward',[WA+i*w-.025 for i in range(1,nd)],(7.3,))
for i in range(nd):
    a=WA+i*w+.06; b=WA+(i+1)*w-.06
    if i in(0,3): hangers('y',36.75,a,b,7.0,3.2,4.3,6,i*13+5); BX('y','fold',36.1,37.3,a+.15,b-.15,.06,.5,('card','wick','blush')[i%3])
    else:
        for z in(1.3,2.5,3.7,4.9,6.1):
            BX('y','cbh',35.85,37.6,a,b,z,z+.05,'ward'); [BX('y','fold',36.6,37.5,a+.08+q*.6,a+.6+q*.6,z+.05+k*.13,z+.05+k*.13+.12,CLO[(i*5+k+q+int(z))%12]) for k in range(3) for q in range(2)]
    BX('y','fold',36.4,37.3,a+.15,b-.15,7.36,8.1,('ivory','card','clay')[i%3])
for i in range(nd):
    a=WA+i*w; h_=a+w-.1 if i%2==0 else a+.1
    def ex(a=a,h_=h_):
        for p,q,r,s in((a+.2,a+w-.2,.6,.66),(a+.2,a+w-.2,DC-.5,DC-.44),(a+.2,a+.26,.66,DC-.5),(a+w-.26,a+w-.2,.66,DC-.5)): box('wdm',p,q,37.77,37.80,r,s,'ward')
        box('wdh',h_-.025,h_+.025,37.83,37.87,3.2,5.4,'brass')
    shutter('y',1,37.7,a,a+w,.3,DC-.05,'ward','lo' if i%2==0 else 'hi',95,'Wardrobe',th=.07,extra=ex)
box('wdk',WA,WB,37.6,37.75,0,.285,'ward')
curtain('sheerL',3.3,5.2,51.35,.03,DC,'sheer',.07,.26); curtain('curtL',1.4,3.4,51.05,.03,DC,'curt',.13,.34); curtain('sheerR',8.0,9.9,51.35,.03,DC,'sheer',.07,.26); curtain('curtR',9.8,11.0,51.05,.03,DC,'curt',.13,.34)
box('pel',1.3,11.1,50.75,51.74,DC-.25,DC,'ceil')
potplant(1.95,50.1,5.0,64,'plant','clay',.6,1.4)
skirtx(X0,Y0+.1,41.0,1); skirtx(X0,50.6,Y1-.05,1); skirty(Y0,BD[1],WA,1)
# =============================================================== TOILETS: fittings as upstairs
w_=[l for l in open(MD+'/wet.py').read().split('\n') if not l.startswith(("dress('","toilet('"))]; src_='\n'.join(w_)
src_=src_.replace("tiles('x',x0,1,y0,y1,0,H)","tiles('x',x0,1,y0,y1,0,H,XH[0])").replace("tiles('y',y0,1,x0,x1,0,H,((x0-.1,dx1+.02,-.1,7.2),))","tiles('y',y0,1,x0,x1,0,H,((x0-.1,dx1+.02,-.1,7.2),) if dx1>x0 else ())").replace("c=(dx1 and (y0+py)/2)+.9","c=TRY[0] or (dx1 and (y0+py)/2)+.9")
XH=[()]; TRY=[0]; exec(src_)
# attached toilet: the door is in its north wall (from the bedroom), shower behind the glass at the far end
XH[0]=((TD[0]-.1,TD[1]+.02,-.1,7.2),); TRY[0]=42.0
toilet('gbath',13.13,20.13,37.74,46.74,0,43.45,14.88,17.38,18.29,40.64,39.2,42.03,45.1,(),0)
XH[0]=(); TRY[0]=0
# outer toilet: WC and a small basin on the south wall, a hand shower, frosted vent above
ROOM[0]='gwc'; x0,x1,y0,y1=13.13,20.13,47.11,RI; H=DC; flatceil(x0,x1,y0,y1,H)
tiles('x',x0,1,y0,y1,0,H); tiles('x',x1,-1,y0,y1,0,H); tiles('y',y0,1,x0,x1,0,H); tiles('y',y1,-1,x0,x1,0,H,((D3[0]-.1,D3[1]+.02,-.1,7.2),(V1[0],V1[1],5.4,7.4)))
tiles('z',0,1,x0,x1,y0,y1,tw=2,th=2,off=.004); box('drn',16.2,16.7,49.4,49.9,.004,.02,'steel')
wc(x1,48.6)
lathe('bas',19.3,50.55,[(.2,2.6),(.38,2.7),(.42,2.95),(.40,2.97),(.33,2.75),(.18,2.66)],'white',40); box('bsb',19.85,20.13,50.0,51.1,2.35,2.62,'white',.02)
rod((20.0,50.55,2.95),(20.0,50.55,3.4),.04,'black'); rod((20.0,50.55,3.38),(19.65,50.55,3.34),.03,'black')
box('mir',20.08,20.12,49.9,51.2,4.3,6.2,'mirror'); box('mirf',20.06,20.13,49.86,51.24,4.26,4.3,'black')
box('mx',14.4,15.3,47.11,47.27,3.5,3.66,'black',.03); rod((14.85,47.2,3.6),(14.85,47.2,6.8),.03,'black'); lathe('hsh',14.85,47.38,[(.05,6.4),(.12,6.5),(.12,6.55)],'black',20)
rod((x0+.2,48.0,4.4),(x0+.2,49.6,4.4),.025,'black'); box('tw1',x0+.12,x0+.28,48.1,48.8,2.6,4.45,'cotton',.06,4)
downlights([(15.4,49.4),(18.4,49.4)],z=H,e=24); box('vfan',17.6,18.4,51.62,51.74,7.5,8.2,'white')
# =============================================================== REAR SETBACK (open court behind the rooms)
ROOM[0]='grear'
box('rfl',-11.23,20.13,RY,58.24,-.3,-.05,'pave'); box('rsf',-11.23,20.13,RY,55.38,10.6,10.75,'gceil')
for a,b,c,d in((-11.98,-11.23,RY,58.61),(20.13,20.88,RY,58.61),(-11.98,20.88,58.24,58.61)): box('rw',a,b,c,d,-1,7.0,'gwall'); box('rwc',a-.04,b+.04,c,d,7.0,7.12,'blackm')
for x in(-9.0,-1.0,6.5,15.0): box('rwl',x-.2,x+.2,58.20,58.24,5.6,6.2,'shade'); light('POINT',(x,57.9,5.9),10,(1,.78,.5),.25)
for x in(-5.0,3.0,11.0): lathe('dl',x,53.7,[(.24,10.6),(.26,10.57),(.20,10.555)],'black',18); lathe('dle',x,53.7,[(.17,10.585),(.17,10.55)],'lamph',14); light('SPOT',(x,53.7,10.5),80,(1,.86,.68),.2,spot_size=2.0,spot_blend=.6)
box('rpl',-11.23,20.13,57.1,58.24,-.05,1.3,'stonec'); box('rps',-11.15,20.05,57.18,58.16,1.15,1.22,'soil'); shrub(-11.0,19.9,57.2,58.1,1.22,2.2,1600,'lf2',91)
for i,(x,h) in enumerate(((-10.4,4.8),(-0.2,3.6),(12.0,4.4),(19.3,5.0))): potplant(x,53.0 if i%2 else 56.2,h,120+i,'plant' if i%2 else 'green',('clay','dgrey')[i%2],.6,1.4)
box('bnr',2.2,7.2,55.6,56.9,1.35,1.52,'walnuty',.02); [box('bnl',a,a+.14,55.7,56.8,-.05,1.36,'black') for a in(2.5,6.75)]
