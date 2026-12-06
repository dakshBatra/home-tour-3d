# ================= DRESSING ROOMS + TOILETS =================
CL=['linen','grey','navy','cotton','dgrey','clay','green','dfab','card','rust','blush','ivory']
def dress(tagn,x0,x1,y0,y1,wx,oy1,window):
    ROOM[0]=tagn; H=DC; flatceil(x0,x1,y0,y1,H)
    xm=(x0+wx)/2; downlights([(x,y) for x in(x0+1.2,wx-1.0) for y in(y0+1.3,(y0+y1)/2,y1-1.3)],z=H,e=15)
    UP[0]=1; box('lin',xm-.05,xm+.05,y0+.8,y1-.8,H-.03,H,'spot'); UP[0]=0
    nb=5; w=(y1-y0)/nb; bk=x1-.04; fr=wx+.05
    box('wb',bk,x1,y0+.01,y1-.01,0,H,'walnut'); box('wbase',fr,bk,y0+.01,y1-.01,0,.35,'walnut'); box('wtop',fr,bk,y0+.01,y1-.01,H-.5,H,'walnut')
    for i in range(nb+1): yy=min(max(y0+i*w,y0+.05),y1-.05); box('wv',fr,bk,yy-.04,yy+.04,.35,H-.5,'walnut'); box('wl',fr+.1,fr+.14,yy-.055,yy+.055,.4,H-.55,'led')
    rnd=random.Random(int(y0)+3)
    for i in range(nb):
        a,b=y0+i*w+.05,y0+(i+1)*w-.05; c=(a+b)/2; mx_=(fr+bk)/2; kind=('hang2','show','long','hang2','show')[i]
        box('sh',fr+.05,bk,a,b,7.6,7.66,'walnut')
        for k in range(2): bag(mx_,a+.35+k*(b-a-.7),7.66,.62,.5,rnd.choice(CL)) if i%2 else puff(mx_,c,7.95,1.3,1.0,.55,rnd.choice(('card','wick')),.01,12,6) if k==0 else None
        if kind=='hang2':
            for zt in(7.35,3.75):
                rod((mx_,a,zt),(mx_,b,zt),.035,'brass'); n=8
                for k in range(n): garment(mx_,a+.12+(b-a-.24)*k/(n-1),zt-.14,rnd.uniform(2.5,2.95),1.45,rnd.choice(CL),k+i*9)
            box('sh',fr+.05,bk,a,b,3.98,4.04,'walnut')
        elif kind=='long':
            rod((mx_,a,7.35),(mx_,b,7.35),.035,'brass'); n=8
            for k in range(n): garment(mx_,a+.12+(b-a-.24)*k/(n-1),7.2,rnd.uniform(3.6,4.5),1.45,rnd.choice(CL),k+50)
            for z in(.4,1.15,1.9): drawer('x',-1,fr+.16,1.0,a,b,z,z+.72,'walnut',th=.06,slide=.8,handle=.5)
            box('drt',fr+.05,bk,a,b,2.62,2.68,'walnut')
        else:
            for q,z in enumerate((.4,1.35,2.3,3.5,4.85,6.2)):
                box('sh',fr+.05,bk,a,b,z-.05,z,'walnut'); box('shl',fr+.12,fr+.16,a,b,z-.07,z-.05,'led')
                if q<3: [shoe(mx_-.2,a+.18+k*.3,z,rnd.choice(('black','card','cotton','clay'))) for k in range(4)]
                elif q<5: [bag(mx_-.1,a+.33+k*(b-a-.66),z,.6,.62,rnd.choice(('clay','green','black','card','red','ivory'))) for k in range(2)]
                else: [box('fold',mx_-.5,mx_+.5,c-.45,c+.45,z+k*.11,z+(k+1)*.11-.01,rnd.choice(CL),.04) for k in range(5)]
        if kind!='show':
            with mv('hinge','Wardrobe','cab',pivot=(fr-.06,a-.04),ang=95):
                box('gd',fr-.03,fr-.01,a+.03,b-.03,.46,H-.58,'smokel')
                for p,q,r,s in((a-.04,a+.03,.38,H-.5),(b-.03,b+.04,.38,H-.5),(a+.03,b-.03,.38,.46),(a+.03,b-.03,H-.58,H-.5)): box('gf',fr-.06,fr,p,q,r,s,'black')
                box('gh',fr-.13,fr-.07,b-.02,b+.02,3.3,5.3,'brass')
    UP[0]=1; q_=light('AREA',(wx-1.2,(y0+y1)/2,H-.1),60,(1,.88,.74),size=1,rot=(0,R(-35),0)); q_.data.shape='RECTANGLE'; q_.data.size=.6*F; q_.data.size_y=(y1-y0-1)*F; q_.visible_glossy=False; UP[0]=0
    # fluted beige wall + LED mirror on the wall beside the opening
    flutes('x',x0,1,oy1+.15,y1-.05,.33,H,'ward',.16,.06); skirtx(x0,oy1+.15,y1-.05,1); c=(oy1+y1)/2+.05
    box('ml',x0+.07,x0+.11,c-1.12,c+1.12,.95,7.75,'led'); box('mb',x0+.1,x0+.16,c-1.07,c+1.07,1.0,7.7,'black',.01); box('mm',x0+.16,x0+.17,c-1.03,c+1.03,1.04,7.66,'mirror')
    lathe('pouf',xm+.25,(y0+y1)/2,[(.82,.1),(.95,.25),(.98,.9),(.93,1.28),(.75,1.42)],'bouc',48); ring(xm+.25,(y0+y1)/2,.12,.86,.04,'brass')
    box('rug',x0+.75,wx-.5,y0+.9,y1-1.0,0,.04,'rug',.015)
    if window:
        box('bn',15.1,18.0,y0+.02,y0+1.2,.15,1.35,'ward',.02); box('bnc',15.12,17.98,y0+.04,y0+1.22,1.35,1.62,'bouc',.1,5); pillow('p',1.2,1.2,.45,'clay',(15.8,y0+.55,2.15),(R(70),0,R(180)))
        curtain('rb',14.75,15.35,y0+.28,.03,H,'curt',.1,.3); curtain('rb',17.75,18.4,y0+.28,.03,H,'curt',.1,.3)
    else: frameart('y',y0,15.1,17.0,3.8,6.8,1,'artbl'); mouldy(y0,14.0,17.9,.9,8.9,1)
dress('dress1',13.5,20.5,0,6.88,18.5,3.38,True)
dress('dress2',13.13,20.13,37.38,44.88,18.12,40.5,False)
def wc(xr,y):
    S_=((.42,.95,.72),(.6,1.2,.9),(.85,1.6,1.1),(1.1,1.8,1.2),(1.3,1.86,1.24),(1.35,1.85,1.23)); n=24; v=[];f=[]
    def sec(L,W,z,o=.4): cx=L*.45; return [(xr-o,y-W/2,z)]+[(xr-o-cx-(L-cx)*math.cos(R(-90+180*i/n)),y+W/2*math.sin(R(-90+180*i/n)),z) for i in range(n+1)]+[(xr-o,y+W/2,z)]
    for z,L,W in S_: v+=sec(L,W,z)
    k=n+3
    for j in range(len(S_)-1):
        for i in range(k-1): a=j*k+i; f.append((a,a+k,a+k+1,a+1))
    f+=[tuple(range(k)),tuple(range((len(S_)-1)*k,len(S_)*k))]; fixn(mesh('wc',v,f,'white',True))
    v=[];f=[]
    for z,L,W in((1.36,1.86,1.25),(1.38,1.89,1.28),(1.45,1.89,1.28),(1.48,1.85,1.24),(1.48,1.78,1.17)): v+=sec(L,W,z)
    for j in range(4):
        for i in range(k-1): a=j*k+i; f.append((a,a+k,a+k+1,a+1))
    f.append(tuple(range(4*k,5*k))); fixn(mesh('wcl',v,f,'white',True))
    box('cis',xr-.4,xr-.04,y-1.05,y+1.05,0,3.75,'tw'); box('cist',xr-.43,xr-.04,y-1.08,y+1.08,3.75,3.83,'blackm',.01); box('fl',xr-.43,xr-.4,y-.4,y+.4,2.75,3.25,'black',.01)
    for q in(-.18,.18): box('flb',xr-.445,xr-.43,y+q-.14,y+q+.14,2.85,3.15,'dgrey',.01)
    rod((xr-.45,y-.85,2.2),(xr-.45,y-.45,2.2),.025,'black'); r=ring(0,0,0,.12,.07,'cotton',24,8); r.rotation_euler=(R(90),0,0); r.location=((xr-.45)*F,(y-.65)*F,2.2*F)
    vase(xr-.22,y+.75,3.83,.35,.12,int(y),.25,14,'green'); lathe('cn',xr-.22,y+.2,[(.11,3.83),(.11,4.1)],'ceramic',20)
def toilet(tagn,x0,x1,y0,y1,dx1,py,gx0,gx1,vx,vy1,by,wy,ty_,hole,bk):
    ROOM[0]=tagn; H=DC; flatceil(x0,x1,y0,y1,H); UP[0]=1
    for a,b,c,d in((x0,x1,y0,y0+.06),(x0,x1,y1-.06,y1),(x0,x0+.06,y0,y1),(x1-.06,x1,y0,y1)): box('cl',a,b,c,d,H-.04,H,'led')
    UP[0]=0; downlights([(x0+1.4,y0+1.6),(x0+1.4,y0+4),(x1-1.6,y0+1.3),(x1-1.6,wy),(x1-1.8,(py+y1)/2),(x0+2.4,(py+y1)/2)],z=H,e=15)
    tiles('x',x0,1,y0,y1,0,H); tiles('x',x1,-1,y0,y1,0,H); tiles('y',y0,1,x0,x1,0,H,((x0-.1,dx1+.02,-.1,7.2),)); tiles('y',y1,-1,x0,x1,0,H,hole)
    leaves('y',y1,-1,x0+.1,x1-.1,.05,H-.1,hole)
    box('flr',x0,x1,py,y1,.0,.03,'wgrey'); tiles('z',0,1,x0,x1,y0,py,tw=2,th=2,off=.004); box('drn',x0+2,x1-.5,y1-.3,y1-.12,.03,.045,'black')
    # shower ledge + partition (exactly on the drawn lines)
    box('ldg',x0,x0+1.24,py+.09,y1-.04,0,1.5,'tw'); box('ldgt',x0,x0+1.28,py+.06,y1-.04,1.5,1.58,'blackm',.01)
    for k,(c,h) in enumerate((('clay',.5),('dgrey',.6),('white',.45))): lathe('btl',x0+.35,py+.6+k*.3,[(.09,1.58),(.09,1.58+h),(.03,1.62+h),(.03,1.7+h)],c,20)
    box('twl',x0+.3,x0+1.0,y1-1.1,y1-.35,1.58,1.8,'cotton',.07,4); box('twl',x0+.33,x0+.97,y1-1.07,y1-.38,1.8,2.0,'ivory',.07,4)
    for a,b in((x0,gx0),(gx1,x1)): box('gp',a+.04,b-.04,py+.03,py+.055,.06,7.4,'glass')
    for a,b,c,d in((x0,x1,7.36,7.44),(x0,gx0,0,.07),(gx1,x1,0,.07),(gx0-.04,gx0+.02,0,7.4),(gx1-.02,gx1+.04,0,7.4),(x0+.03,x0+.09,0,7.4),(x1-.09,x1-.03,0,7.4)): box('gpf',a,b,py,py+.085,c,d,'black')
    L=gx1-gx0-.08; mvc=mv('hinge','Shower door','door',pivot=(gx0+.02,py+.045),ang=78,len=L,a0=0); mvc.__enter__(); P=[box('gd',.03,L,-.012,.012,.1,7.3,'glass')]+[box('gdf',a,b,-.03,.03,c,d,'black') for a,b,c,d in((0,.06,.08,7.3),(L-.06,L,.08,7.3),(0,L,.08,.14),(0,L,7.24,7.3))]+[rod((L-.2,-.1,3.2),(L-.2,-.1,4.2),.025,'black')]; grp(gx0+.02,py+.045,0,P); mvc.__exit__()
    # shower set
    X=x1-.05; rod((X-.15,ty_,3.6),(X-.15,ty_,7.9),.035,'black'); rod((X-.15,ty_,7.88),(X-1.35,ty_,7.88),.035,'black'); lathe('rh',X-1.3,ty_,[(.46,7.68),(.48,7.72),(.1,7.76),(.04,7.85)],'black',40); box('mx',X-.2,X,ty_-.5,ty_+.5,3.5,3.66,'black',.03); lathe('hs',X-.32,ty_+.1,[(.05,5.3),(.12,5.42),(.12,5.48)],'black',20); rod((X-.3,ty_+.1,5.35),(X-.3,ty_+.1,4.7),.03,'black'); rod((X,ty_-.2,2.3),(X-.6,ty_-.2,2.25),.045,'black')
    wc(x1,wy)
    # vanity
    vm=(y0+vy1)/2; [drawer('x',-1,vx+.11,.8,y0+.05,vy1,z0_,z1_,'walnutyl',th=.06,slide=.7,fill='ok') for z0_,z1_ in((1.16,1.79),(1.81,2.44))]; box('vnt',vx,X,y0+.04,vy1+.02,2.45,2.6,'whitem',.015);  box('vnl',vx+.2,X,y0+.1,vy1-.05,1.1,1.14,'led')
    with ins(): carcass('x',-1,X,vx+.11,y0+.05,vy1,1.15,2.45,'walnutyl')
    bx=(vx+X)/2-.05; lathe('bas',bx,by,[(.3,2.6),(.5,2.75),(.58,3.05),(.555,3.07),(.47,2.8),(.25,2.68),(.2,2.675)],'white',48); lathe('wst',bx,by,[(.06,2.676),(.06,2.69)],'black',16)
    rod((X-.16,by,2.6),(X-.16,by,3.75),.045,'black'); rod((X-.16,by,3.72),(X-.65,by,3.68),.035,'black'); rod((X-.16,by,3.75),(X-.16,by+.14,3.85),.02,'black')
    lathe('sd',vx+.35,y0+.3,[(.1,2.6),(.1,2.95),(.03,3.0),(.03,3.12)],'dgrey',20); box('ht',X-.5,X-.15,vy1-.5,vy1-.15,2.6,2.68,'cotton',.02)
    mw=min(1.0,(vy1-y0)/2-.15); mcy=max(by,y0+mw+.15); n=40; pts=[(mw*abs(math.cos(t))**.55*(1 if math.cos(t)>0 else -1),1.75*abs(math.sin(t))**.55*(1 if math.sin(t)>0 else -1)) for t in[2*math.pi*i/n for i in range(n)]]
    mesh('mi',[(X-.12,mcy+a,5.75+b) for a,b in pts],[tuple(range(n))],'mirror'); mesh('mil',[(X-.06,mcy+a*1.05,5.75+b*1.03) for a,b in pts],[tuple(range(n))],'led'); 
    for i in range(n): a,b=pts[i],pts[(i+1)%n]; rod((X-.11,mcy+a[0],5.75+a[1]),(X-.11,mcy+b[0],5.75+b[1]),.025,'black',6)
    light('POINT',(X-.9,mcy,6.2),7,size=.4)
    # lit shelves above WC
    for z in(5.2,6.5): box('sw',X-.6,X,wy-.95,wy+.95,z,z+.1,'walnutyl',.01); box('swl',X-.12,X-.08,wy-.9,wy+.9,z-.03,z,'led')
    for k in range(3): r=rod((X-.5,wy-.7+k*.27,5.42),(X-.05,wy-.7+k*.27,5.42),.12,'cotton',20)
    vase(X-.3,wy+.55,5.3,.4,.15,31,.28,16,'green'); lathe('cn',X-.3,wy-.4,[(.13,6.6),(.13,6.95)],'shade',20); lathe('cn2',X-.3,wy+.3,[(.1,6.6),(.16,6.75),(.07,7.1)],'ceramic',20)
    # towel rail on the free left wall
    c=(dx1 and (y0+py)/2)+.9; rod((x0+.22,c-.9,4.4),(x0+.22,c+.9,4.4),.025,'black')
    for q in(-.9,.9): rod((x0,c+q,4.4),(x0+.22,c+q,4.4),.025,'black')
    box('tw1',x0+.15,x0+.3,c-.75,c-.05,2.5,4.45,'cotton',.06,4); box('tw2',x0+.15,x0+.3,c+.1,c+.7,3.0,4.45,'clay',.06,4)
toilet('toilet1',13.5,20.5,7.25,15.25,16.25,12.25,15.0,17.5,19.26,9.5,8.38,10.9,13.8,(),0)
toilet('toilet2',13.13,20.13,45.25,55.0,15.87,51.67,14.88,17.37,18.29,48.67,46.71,50.15,53.4,((14.6,16.77,4.95,7.65),),0)
