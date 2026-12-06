# ================= STORE =================
ROOM[0]='store'; rnd=random.Random(5)
flatceil(-11.62,-3.63,35.75,45.75,DC); downlights([(x,y) for x in(-9.2,-5.8) for y in(37.6,40.8,44)],e=17)
UP[0]=1; box('lin',-7.65,-7.55,37.5,44,DC-.03,DC,'spot'); UP[0]=0
def stuff(x0,x1,y0,y1,z,hmax):
    """fill a shelf along its long side"""
    al='y' if y1-y0>x1-x0 else 'x'; a,b=(y0,y1) if al=='y' else (x0,x1); c0,c1=(x0,x1) if al=='y' else (y0,y1); a+=.12
    while a<b-.6:
        k=rnd.choice(('box','basket','jars','linen','box','basket','case')); w=min(rnd.uniform(1.0,1.6),b-a-.05); h=rnd.uniform(.55,.95)*hmax; d0,d1=c0+.12,c1-.1
        B=lambda p,q,r,s,t,u,m,bev=.01:(box('it',r,s,p,q,t,u,m,bev) if al=='y' else box('it',p,q,r,s,t,u,m,bev))
        if k=='box': B(a,a+w,d0,d1,z,z+h,rnd.choice(('card','ivory','ward'))); B(a-.01,a+w+.01,d0-.01,d1+.01,z+h-.18,z+h+.02,rnd.choice(('card','ivory','walnut')))
        elif k=='basket': B(a,a+w,d0,d1,z,z+h*.8,'wick',.05); B(a+.08,a+w-.08,d0+.08,d1-.08,z+h*.75,z+h*.95,'cotton',.08)
        elif k=='jars':
            n=max(2,int(w/.42))
            for i in range(n): p=a+.2+i*.42; hh=rnd.uniform(.5,.85)*min(hmax,1.1); lathe('jar',*((d1-.35,p) if al=='y' else (p,d1-.35)),[(.15,z),(.17,z+hh*.1),(.17,z+hh*.8),(.12,z+hh*.85)],rnd.choice(('ceramic','white','clay')),20); lathe('jl',*((d1-.35,p) if al=='y' else (p,d1-.35)),[(.14,z+hh*.85),(.14,z+hh)],'walnut',20)
            w=n*.42
        elif k=='linen':
            for i in range(int(h/.14)): B(a,a+w,d0+.1,d1-.08,z+i*.14,z+i*.14+.13,rnd.choice(('cotton','ivory','grey','linen','blush')),.05)
        else: B(a,a+w,d0,d1,z,z+min(h*1.1,hmax*.95),rnd.choice(('navy','clay','dgrey')),.08); B(a+w*.35,a+w*.65,d1-.02,d1+.03,z+h*.5,z+h*.56,'black')
        a+=w+.15
def rack(x0,x1,y0,y1,bays):
    al=y1-y0>x1-x0; a,b=(y0,y1) if al else (x0,x1)
    for i in range(bays+1):
        p=a+(b-a)*i/bays; p=min(max(p,a+.03),b-.03)
        for c in((x0+.03,x1-.03) if al else (y0+.03,y1-.03)): box('rk',*((c-.03,c+.03,p-.03,p+.03) if al else (p-.03,p+.03,c-.03,c+.03)),0,8.6,'black')
    Z=(.35,2.05,3.75,5.45,7.15)
    for z in Z:
        box('bd',x0,x1,y0,y1,z-.08,z,'walnut' if 0 else ('walnuty' if al else 'walnutx'),.008)
        for i in range(bays): p,q=a+(b-a)*i/bays+.05,a+(b-a)*(i+1)/bays-.05; stuff(*((x0,x1,p,q) if al else (p,q,y0,y1)),z,1.35)
rack(-11.6,-10.0,37.45,45.7,3); 
ROOM[0]='store'; rack(-9.85,-3.75,44.35,45.7,2); light('POINT',(-6.6,40.5,8.4),70,(1,.86,.68),size=.6)
for x,y,h,m in((-9.0,36.6,2.3,'navy'),(-7.7,36.55,1.9,'clay')): puff(x,y,h/2+.1,1.0,.85,h,m,.02,9); rod((x-.2,y,h+.1),(x-.2,y,h+.6),.02,'steel'); rod((x+.2,y,h+.1),(x+.2,y,h+.6),.02,'steel'); rod((x-.22,y,h+.6),(x+.22,y,h+.6),.04,'black')
box('lad',-6.45,-6.35,35.9,36.1,0,6,'steel'); box('lad',-5.35,-5.25,35.9,36.1,0,6,'steel'); [box('rg',-6.4,-5.3,35.88,36.15,z,z+.08,'steel') for z in(.9,1.8,2.7,3.6,4.5,5.4)]
skirty(35.75,-11,-3.7,1)
# ================= WASHING 8'0" x 9'0" =================
ROOM[0]='wash'; WX=-11.25
flatceil(-11.25,-3.63,46.12,52.13,DC); downlights([(x,y) for x in(-9,-5.6) for y in(47.4,50.6)],e=17)
tiles('x',WX,1,46.12,50.13,0,DC,tw=2,th=1,m='wgrey'); tiles('x',-11.0,1,50.13,52.13,0,DC,tw=2,th=1,m='wgrey'); tiles('y',46.12,1,WX,-3.63,0,DC,tw=2,th=1,m='wgrey')
def washer(y0,y1,top='white',dry=False):
    x0,x1=WX+.28,-9.15; c=(y0+y1)/2; box('wm',x0,x1,y0,y1,.06,2.85,top,.03); box('wmp',x1-.005,x1+.02,y0+.05,y1-.05,2.42,2.8,'dgrey' if dry else 'white',.005)
    with mv('hinge','Washing machine','cab',pivot=(x1+.03,c+.74),ang=100):
        for r_,m,t in((.66,'steel',.09),(.54,'black',.06)): q=ring(0,0,0,r_,t,m,48,10); q.rotation_euler=(0,R(90),0); q.location=((x1+.06)*F,c*F,1.35*F)
        q=lathe('dr',0,0,[(.52,0),(.5,.06),(.3,.14),(.1,.16)],'tv',40); q.rotation_euler=(0,R(90),0); q.location=((x1+.02)*F,c*F,1.35*F)
    with ins(): q=lathe('drum',0,0,[(.5,0),(.5,.012)],'black',24); q.rotation_euler=(0,R(90),0); q.location=((x1+.001)*F,c*F,1.35*F)
    q=lathe('kn',0,0,[(.12,0),(.11,.08)],'steel',24); q.rotation_euler=(0,R(90),0); q.location=((x1+.02)*F,(c+.1)*F,2.61*F); box('scr',x1+.02,x1+.026,y0+.2,c-.3,2.5,2.72,'tv')
washer(46.9,48.92); washer(49.32,51.45,'dgrey',True)
box('ctr',WX+.03,-9.05,46.2,50.1,3.0,3.14,'whitem',.012); box('ctr',-10.96,-9.05,50.1,51.75,3.0,3.14,'whitem',.012); box('sup',WX+.05,-9.12,46.2,46.3,0,3.0,'cab')
for i in range(3): a=46.2+i*1.3; box('wc_',WX+.04,-10.0,a,a+1.3,5.3,7.7,'cab'); box('wcd',-10.0,-9.94,a+.012,a+1.288,5.32,7.68,'cab',.01)
box('wcl',-10.6,-10.5,46.3,50.0,5.27,5.3,'led')
for k,(c,h,m) in enumerate((('a',.75,'white'),('b',.6,'navy'),('c',.8,'green'),('d',.55,'ivory'))): lathe('dt',-10.7+.2*(k%2),46.7+k*.36,[(.14,3.14),(.15,3.14+h*.75),(.07,3.14+h*.85),(.07,3.14+h)],m,20)
for i in range(6): box('tl',-10.6,-9.5,49.0,50.0,3.14+i*.15,3.14+i*.15+.14,('cotton','ivory','blush','cotton','grey','ivory')[i],.06)
lathe('lb',-7.9,46.95,[(.5,0),(.62,1.0),(.66,1.9),(.6,1.9),(.55,1.6)],'wick',40); puff(-7.9,46.95,1.8,1.05,1.05,.6,'cotton',.1,4); lathe('lb',-6.3,46.9,[(.45,0),(.55,.8),(.58,1.5),(.54,1.5),(.5,1.2)],'wick',40); puff(-6.3,46.9,1.45,.95,.95,.5,'clay',.1,4)
for y in(47.4,): rod((-8.6,y,8.3),(-4.3,y,8.3),.03,'steel'); [rod((x,y,8.3),(x,y,DC),.01,'steel',6) for x in(-8.2,-4.6)]
def hang(x0,x1,y,zt,L1,L2,m,seed):
    n=40; v=[];f=[]; P=[(s,t) for s,t in[(-1,1-i/12) for i in range(13)]+[(1,i/12) for i in range(13)]]
    for i in range(n+1):
        x=x0+(x1-x0)*i/n
        for s,t in P: L=L1 if s<0 else L2; v.append((x,y+s*(.05+.09*t*math.sin(i*.7+seed)*.6+.02),zt+.04-L*t))
    k=len(P)
    for i in range(n):
        for j in range(k-1): a=i*k+j; f.append((a,a+k,a+k+1,a+1))
    mesh('cloth',v,f,m,True).modifiers.new('s','SOLIDIFY').thickness=.01
hang(-8.2,-6.5,47.4,8.3,2.3,1.9,'cotton',1); hang(-6.1,-4.8,47.4,8.3,1.6,1.8,'blush',2)
box('wsr',-4.05,-3.68,47.0,50.0,4.0,4.1,'walnuty',.01); [lathe('pt',-3.87,47.5+k*.9,[(.1,4.1),(.15,4.45),(.13,4.45)],'clay',20) for k in range(3)]; [vase(-3.87,47.5+k*.9,4.1,.35,.13,60+k,.3,14,'green','clay') for k in range(3)]
# ================= STAIRS + LIFT LOBBY (one floor-high module, repeated for the floors above and below) =================
ROOM[0]='stairs'; XA,XB,XC,XD=12.12,15.75,16.63,20.13
rs=RS; n=9; rr=rs/2/n
def liner(x0,x1,y0,y1,z0,z1): box('lnr',x0,x1,y0,y1,z0,z1,'wall')
liner(12.12,12.135,26.12,37.0,0,RS); liner(12.12,12.135,22.37,26.12,DH+.15,RS); liner(20.115,20.13,22.37,37.0,0,RS); liner(12.12,20.13,36.985,37.0,0,RS); liner(12.12,16.7,22.37,22.385,0,RS); liner(16.7,19.55,22.37,22.385,7.0,RS); liner(19.55,20.13,22.37,22.385,0,RS)
box('lbf',12.12,20.13,22.37,26.5,-.02,.004,'onyx'); box('fascia',12.13,20.12,26.47,26.5,DC,RS-.02,'lac')
for i in range(8):
    y=26.5+.875*i; z=rr*(i+1)
    box('tr',XA,XB,y-.06,y+.875,z-.12,z,'onyx'); box('ri',XA,XB,y-.0,y+.05,z-rr,z-.12,'whitem'); box('tl',XA+.05,XB-.05,y-.03,y-.0,z-.15,z-.12,'led')
    y2=33.5-.875*i; z=rs/2+rr*(i+1); box('tr',XC,XD,y2-.875,y2+.06,z-.12,z,'onyx'); box('ri',XC,XD,y2-.05,y2,z-rr,z-.12,'whitem'); box('tl',XC+.05,XD-.05,y2,y2+.03,z-.15,z-.12,'led')
box('ri',XA,XB,33.47,33.499,rs/2-rr,rs/2-.12,'whitem'); box('tr',XA,XB,33.41,33.499,rs/2-.12,rs/2,'onyx'); box('tl',XA+.05,XB-.05,33.44,33.47,rs/2-.15,rs/2-.12,'led')
box('ri',XC,XD,26.501,26.55,rs-rr,rs-.12,'whitem'); box('tr',XC,XD,26.501,26.61,rs-.12,rs,'onyx'); box('tl',XC+.05,XD-.05,26.55,26.58,rs-.15,rs-.12,'led')
for i in range(8):      # closed ends of the steps beside the open well
    y=26.5+.875*i; z=rr*(i+1); so=lambda q: -.25+(q-26.5)/7*(rs/2-.25); mesh('ste',[(XB-.012,y+.01,so(y)+.01),(XB-.012,y+.875,so(y+.875)+.01),(XB-.012,y+.875,z-.12),(XB-.012,y+.01,z-.12)],[(0,1,2,3)],'lac')
    y=33.5-.875*i; z=rs/2+rr*(i+1); so=lambda q: rs/2-.5+(33.5-q)/7*(rs/2-.1); mesh('ste',[(XC+.012,y-.01,so(y)+.01),(XC+.012,y-.875,so(y-.875)+.01),(XC+.012,y-.875,z-.12),(XC+.012,y-.01,z-.12)],[(0,1,2,3)],'lac')
box('ld',XA,XD,33.5,37.0,rs/2-.5,rs/2,'onyx')
def soffit(x0,x1,ya,za,yb,zb): mesh('sof',[(x0,ya,za),(x1,ya,za),(x1,yb,zb),(x0,yb,zb)],[(0,1,2,3)],'ceil')
soffit(XA,XB,26.5,-.25,33.5,rs/2-.5); soffit(XC,XD,33.5,rs/2-.5,26.5,rs-.6)
for x in(XB,XC): mesh('str',[(x,26.5,(rr*.9-.12 if x==XB else rs-.12)),(x,26.5,(-.25 if x==XB else rs-.6)),(x,33.5,rs/2-.5),(x,33.5,rs/2-.1)],[(0,1,2,3)],'lac')
for x,s_ in((XB+.1,1),(XC-.1,-1)):
    ya,za,yb,zb=(26.4,0,33.6,rs/2) if s_>0 else (33.6,rs/2,26.4,rs)
    rod((x,ya,za+3.1),(x,yb,zb+3.1),.07,'walnut'); rod((x,ya,za+.35),(x,yb,zb+.35),.03,'black')
    for i in range(19): t=i/18; rod((x,ya+(yb-ya)*t,za+(zb-za)*t+.1),(x,ya+(yb-ya)*t,za+(zb-za)*t+3.1),.025,'black',8)
rod((XB+.1,26.4,3.1),(XC-.1,26.4,3.1),.07,'walnut'); rod((XB+.1,33.6,rs/2+3.1),(XC-.1,33.6,rs/2+3.1),.07,'walnut')
for k in range(1,4): rod((XB+.1+k*.17,33.6,rs/2),(XB+.1+k*.17,33.6,rs/2+3.1),.025,'black',8); rod((XB+.1+k*.17,26.4,0),(XB+.1+k*.17,26.4,3.1),.025,'black',8)
for x_,y_,z_ in((XB+.1,26.4,3.1),(XC-.1,26.4,3.1),(XB+.1,33.6,rs/2+3.1),(XC-.1,33.6,rs/2+3.1)): globe(x_,y_,z_,.074,'walnut',8)
for a,b,c,d in((16.7,16.9,0,7.2),(19.35,19.55,0,7.2),(16.9,19.35,7.0,7.2)): box('lfr',a,b,22.0,22.42,c,d,'blackm')
for a,b,c,d in((13.9,16.7,0,DC),(19.55,20.11,0,DC),(16.7,19.55,7.2,DC)): box('lfc',a,b,22.38,22.41,c,d,'whitem')
box('cop',16.25,16.45,22.41,22.44,3.6,4.5,'steel'); box('cops',16.28,16.42,22.44,22.445,4.2,4.4,'screen'); box('lds',17.6,18.7,22.41,22.44,7.4,7.75,'tv')
flatceil(12.14,20.11,22.39,26.47,DC); downlights([(13.6,24.4),(16.1,24.4),(18.6,24.4)],e=20)
for (x,y,z,s) in((XA+.015,30.2,8.0,1),(XD-.015,30.2,2.8,-1)): box('wl',min(x,x+s*.12),max(x,x+s*.12),y-.12,y+.12,z-.5,z+.5,'shade'); light('POINT',(x+s*.6,y,z),24,size=.3)
box('wlc',16.07,16.31,36.85,36.97,10.0,11.0,'shade'); light('POINT',(16.19,36.2,10.6),44,size=.4)
potplant(12.95,23.05,3.6,8); frameart('x',20.115,23.4,25.4,4.0,6.8,-1,'artbw')
ROOM[0]='stairs_cp'      # only drawn in the copies above / below: closed main door + closed lift
box('cpd',11.9,11.98,22.6,25.9,0,DH,'walnut'); box('cpl',16.9,19.35,22.05,22.1,0,7.0,'steel'); box('cpm',18.115,18.135,22.1,22.105,0,7.0,'black')
for p,q,r,s_ in((22.37,22.59,0,DH+.15),(25.9,26.12,0,DH+.15),(22.37,26.12,DH,DH+.15)): box('cpf',11.9,12.16,p,q,r,s_,'door')
ROOM[0]='stairs_cap'; box('cap1',12.0,20.3,22.2,37.2,2*RS,2*RS+.2,'ceil'); box('cap2',12.0,20.3,22.2,37.2,-RS-.3,-RS-.1,'onyx')
# ================= LIFT CABIN 6'3" x 5'7" =================
ROOM[0]='lift'; LA,LB,LC,LD=13.95,20.05,16.1,21.55
box('lff',LA,LB,LC,22.0,-.05,.01,'blackm'); box('lfc_',LA,LB,LC,LD,8.0,8.1,'lac'); box('lfs',15.2,18.8,17.4,20.2,7.96,8.0,'spot'); light('POINT',(17,18.8,7.2),40,size=.8)
box('lw1',LA,LA+.05,LC,LD,0,8,'walnuty'); box('lw2',LB-.05,LB,LC,LD,0,8,'walnuty'); box('lw3',LA,LB,LC,LC+.05,0,8,'steel'); box('lmr',LA+.9,LB-.9,LC+.06,LC+.07,2.9,7.6,'mirror')
box('lw4',LA,16.9,LD-.05,LD,0,8,'steel'); box('lw5',19.35,LB,LD-.05,LD,0,8,'steel'); box('lw6',16.9,19.35,LD-.05,LD,7.0,8,'steel')
for a,b in(((LA+.25,LC+.3,2.9),(LA+.25,LD-.4,2.9)),((LB-.25,LC+.3,2.9),(LB-.25,LD-.4,2.9)),((LA+.5,LC+.22,2.6),(LB-.5,LC+.22,2.6))): rod(a,b,.05,'brass',8)
box('lcp',15.75,16.35,LD-.09,LD-.05,3.0,5.4,'brass'); box('lcs',15.85,16.25,LD-.1,LD-.09,4.85,5.25,'screen')
for k in range(3): lathe('lbt',0,0,[(.09,0),(.09,.02)],'shade',14); q=TAGS['lift'][-1]; q.rotation_euler=(R(90),0,0); q.location=(16.05*F,(LD-.1)*F,(3.5+k*.38)*F)
ROOM[0]='stairs'
box('lsill',16.88,19.37,21.9,22.39,-.12,.006,'steel')
for a,b,v_ in((16.88,18.12,-1.2),(18.13,19.37,1.2)):
    with mv('slide','Lift','lift',vec=(v_,0),seg=(a,21.97,b,21.97)): box('lft',a,b,21.94,22.0,0,7.0,'steel')
# ================= FRONT BALCONY (off Bedroom-1) =================
ROOM[0]='fbal'
tiles('z',0,1,-11.62,20.5,-5.0,-.4,tw=2,th=2,m='wgrey',off=.004)
def planter(x0,x1,y0,y1,h,seed,dens=26,hh=1.4):
    box('pl',x0,x1,y0,y1,0,h,'dgrey',.02); box('so',x0+.06,x1-.06,y0+.06,y1-.06,h-.1,h+.01,'soil'); r_=random.Random(seed); v=[];f=[]
    for i in range(int((x1-x0)*dens)):
        x,y=r_.uniform(x0+.1,x1-.1),r_.uniform(y0+.1,y1-.1); L=r_.uniform(.5,1)*hh; a=r_.uniform(0,6.28); lean=r_.uniform(.1,.55)
        for k in range(9):
            t=r_.uniform(.15,1); p=Vector((x+lean*t*math.cos(a),y+lean*t*math.sin(a)*.6,h+L*t)); d=Vector((r_.gauss(0,1),r_.gauss(0,1),r_.gauss(.2,.6))).normalized(); l_=r_.uniform(.14,.3); b=d.orthogonal().normalized()*l_*.25; j=len(v); v+=[p,p+d*l_*.5+b,p+d*l_,p+d*l_*.5-b]; f.append((j,j+1,j+2,j+3))
    mesh('gr',v,f,r_.choice(('plant','leafp','plant')))
for i,(a,b) in enumerate(((-11.3,-8.0),(-7.6,-4.3),(-3.6,-.4),(11.0,14.3),(15.0,18.3))): planter(a,b,-4.95,-4.1,1.2,70+i)
box('brug',1.2,9.0,-4.5,-.9,.01,.05,'rug',.01); chair(3.0,-2.9,R(-80),'ivory'); chair(7.4,-2.9,R(80),'ivory'); lathe('bt',5.2,-2.9,[(.75,1.4),(.78,1.46),(.75,1.5)],'marble',48); lathe('btb',5.2,-2.9,[(.45,0),(.4,.08),(.07,.15),(.07,1.4)],'black'); vase(5.2,-2.75,1.5,.45,.17,44,.35,18,'green'); lathe('cup',4.85,-3.2,[(.08,1.5),(.11,1.68)],'white',20)
for x in(-10.8,-1.2,11.0,14.5,19.2): box('wl',x-.14,x+.14,-.55,-.375,5.9,6.9,'black',.02); box('wle',x-.09,x+.09,-.57,-.55,6.0,6.8,'shade'); light('POINT',(x,-.95,6.4),6,size=.2)
potplant(19.6,-1.2,4.0,12); potplant(-10.9,-1.2,3.6,13); 
for x in(-9,-3,3,9,15): lathe('dl',x,-2.7,[(.17,RH-.08),(.17,RH-.05)],'spot',20)
# ================= REAR BALCONY (off Bedroom-2 and washing) =================
ROOM[0]='rbal'
tiles('z',0,1,-11.62,12.75,52.13,55.0,tw=2,th=2,m='wgrey',off=.004)
for i,(a,b) in enumerate(((-2.4,.8),(1.2,4.4),(8.6,11.8))): planter(a,b,54.35,54.97,1.1,80+i)
rod((-11.1,52.45,0),(-11.1,52.45,10.4),.17,'ext',20)     # 4" rain-water pipe on plan
box('bnch',-9.6,-5.4,54.25,54.95,1.3,1.42,'walnutx',.02); [box('bl',x,x+.1,54.3,54.9,0,1.3,'black') for x in(-9.4,-5.7)]
lathe('bt',6.3,54.2,[(.55,2.3),(.57,2.36),(.55,2.4)],'marble',40); lathe('btb',6.3,54.2,[(.35,0),(.3,.06),(.05,.1),(.05,2.3)],'black'); vase(6.3,54.2,2.4,.4,.15,45,.3,16,'green')
for x in(-2.45,11.4): box('wl',x-.14,x+.14,52.135,52.3,5.9,6.9,'black',.02); box('wle',x-.09,x+.09,52.3,52.32,6.0,6.8,'shade'); light('POINT',(x,52.75,6.4),6,size=.2)
potplant(12.1,52.9,3.4,15)
