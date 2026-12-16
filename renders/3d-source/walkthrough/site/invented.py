# The made-up street, park, neighbours and town used before the real street (STREET=invented in the environment).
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
