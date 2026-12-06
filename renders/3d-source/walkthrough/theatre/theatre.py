# ================= HOME THEATRE on the 4th floor: Bedroom-2, its dressing room, the store and the washing area as one room. Feet, same axes as the floor model.
# The screen is on the far (outer) wall where the store and washing area were; three stepped rows of recliners (4, 4 and 3) face it.
ROOM[0]='theatre'; X0,X1,Y0,Y1=-11.0,12.75,35.75,51.75; AX0,AX1,AY0,AY1=13.13,20.13,37.38,44.88
M.update(tfab=mat('tfab',(.072,.066,.064),.95,sheen=.25,bump=.5,bscale=300),tceil=mat('tceil',(.050,.047,.050),.92),tcar=mat('tcar',(.085,.070,.066),1,sheen=.2,bump=.9,bscale=230),tpan=mat('tpan',(.115,.034,.030),.95,sheen=.4,bump=.5,bscale=320),tlea=mat('tlea',(.235,.105,.048),.42,bump=.25,bscale=90),star=mat('star',emit=(.85,.90,1),es=14),scrn=mat('scrn',(.55,.56,.58),.8),sign=mat('sign',emit=(1,.78,.50),es=3.5),pcorn=mat('pcorn',(.78,.56,.16),.9),bottle=mat('bottle',(.04,.10,.05),.12))
s_=open(D+'/../site/site.py').read(); exec(s_[s_.index('def words('):s_.index('# ---------------------------------------------------------------- leaves, trees')])
s_=open(MD+'/lib2.py').read(); exec(s_[s_.index('def trayceil('):s_.index('def flatceil(')].replace('def trayceil(','def tray_t(').replace("'ceil'","'tceil'"))
# ---- flat false wall over the old outer wall and its two pillars, for the screen
box('fwl',-11.62,X0,Y0,Y1,0,DC,'black')
# ---- carpet, with two steps for the back rows
for a,b,c,d in((X0,11.13,Y0,37.75),(X0,X1,37.75,Y1),(X1,AX1,AY0+.37,AY1),(AX0,AX1,AY0,AY0+.38)): box('carp',a,b,c,d,0,.035,'tcar')
SY=45.3; PY0,PY1=40.7,51.10; PB,PC,HB,HC=2.25,8.05,.55,1.1          # SY: middle of the seats and the screen; PB/PC: front edges of the two steps, HB/HC: their heights
box('plat',PB,X1,PY0,PY1,.035,HB,'tcar',.015); box('plat',PC,X1,PY0,PY1,HB,HC,'tcar',.015)
for PX0,PH in((PB,HB),(PC,HC)): box('nos',PX0-.03,PX0+.02,PY0,PY1,PH-.10,PH+.012,'brass'); box('nos',PX0,X1,PY0-.03,PY0+.02,PH-.10,PH+.012,'brass'); box('nol',PX0-.05,PX0-.02,PY0+.1,PY1-.1,PH-.17,PH-.11,'led'); box('nol',PX0+.1,X1-.1,PY0-.05,PY0-.02,PH-.17,PH-.11,'led')
# ---- ceiling: dark border, warm cove, fibre stars in the raised part
tray_t(X0,X1,Y0,Y1,1.6,bb=6.2,notch=(11.13,37.75)); UP[0]=1
box('fc',X1,AX1,AY0,AY1,DC,DC+.14,'tceil')
rnd=random.Random(44); v=[];f=[]
for i in range(540):
    x,y=rnd.uniform(-9.65,11.4),rnd.uniform(41.75,50.3); s=.016+.030*rnd.random()**3; k=len(v); z=TC-.006; v+=[(x-s,y,z),(x,y+s,z),(x+s,y,z),(x,y-s,z)]; f.append((k,k+1,k+2,k+3))
mesh('stars',v,f,'star')
for a,b in((-8.6,-4.2),(.2,4.6),(5.4,9.8)): box('acs',a,b,40.35,40.62,DC-.012,DC+.02,'black'); [box('acv',a+.05,b-.05,40.40+k*.07,40.42+k*.07,DC-.02,DC-.010,'dgrey') for k in range(3)]
UP[0]=0
downlights([(x,37.35) for x in(-9.4,-5.6,-1.8,2.0,5.8,9.6)]+[(14.9,39.2),(14.9,42.6),(18.2,39.2),(18.2,42.6)],z=DC,e=13)
# ---- walls: dark fabric, acoustic panels, walnut slats
def panel_(ax,p,s,a0,a1,z0,z1,m,th=.12): box('apn',*((min(p,p+s*th),max(p,p+s*th),a0,a1) if ax=='x' else (a0,a1,min(p,p+s*th),max(p,p+s*th))),z0,z1,m,.03)
def skin(ax,p,s,a0,a1,z0=0,z1=DC): box('skn',*((min(p,p+s*.03),max(p,p+s*.03),a0,a1) if ax=='x' else (a0,a1,min(p,p+s*.03),max(p,p+s*.03))),z0,z1,'tfab')
skin('y',Y0,1,.28,11.13); skin('y',Y0,1,X0,-3.28); skin('y',Y0,1,-3.28,.28,DH+.15,DC); skin('y',AY1,-1,AX0,15.90,DH+.15,DC); skin('x',X1,-1,AY1,51.12); skin('y',Y1,-1,X0,-1.28); skin('y',Y1,-1,10.03,11.13); skin('x',11.13,-1,Y0,37.75); skin('y',AY0,1,AX0,AX1); skin('x',AX1,-1,AY0,AY1); skin('y',AY1,-1,15.90,AX1); skin('y',37.75,1,11.13,13.10); skin('y',51.12,-1,11.16,X1); skin('x',11.13,-1,51.12,Y1)
# long walls: fabric panels with sconces between them and lit film posters (five on the walkway side past the door, three more on each long wall towards the screen)
for i in range(5):
    a=.75+i*2.06; panel_('y',Y0+.03,1,a,a+1.72,.5,8.5,'tpan' if i%2 else 'tfab'); box('apl',a-.03,a+1.75,Y0+.03,Y0+.06,.44,.50,'brass')
    if i%2==0: frameart('y',Y0+.15,a+.26,a+1.46,4.1,6.1,1,('artbw','artbl','art')[i//2])
for i,a in enumerate((-9.70,-7.64,-5.58)):
    for yw,s in((Y0+.03,1),(Y1-.03,-1)): panel_('y',yw,s,a,a+1.72,.5,8.5,'tfab' if i==1 else 'tpan'); box('apl',a-.03,a+1.75,min(yw,yw+s*.03),max(yw,yw+s*.03),.44,.50,'brass')
frameart('y',Y0+.15,-7.64+.26,-7.64+1.46,4.1,6.1,1,'artbl'); frameart('y',Y1-.15,-7.64+.26,-7.64+1.46,4.1,6.1,-1,'art')
for x in(-7.81,-5.75): box('scb',x-.07,x+.07,Y1-.16,Y1-.03,5.2,6.6,'brass',.02); lathe('scu',x,Y1-.26,[(.09,6.35),(.10,6.75)],'shade',18); lathe('scd',x,Y1-.26,[(.10,5.05),(.09,5.45)],'shade',18); light('POINT',(x,Y1-.5,6.9),6,size=.1); light('POINT',(x,Y1-.5,4.9),6,size=.1)
for i in range(6): x=(-9.70,-7.64,.75,2.81,4.87,6.93)[i]+1.89; box('scb',x-.07,x+.07,Y0+.03,Y0+.16,5.2,6.6,'brass',.02); lathe('scu',x,Y0+.26,[(.09,6.35),(.10,6.75)],'shade',18); lathe('scd',x,Y0+.26,[(.10,5.05),(.09,5.45)],'shade',18); light('POINT',(x,Y0+.5,6.9),6,size=.1); light('POINT',(x,Y0+.5,4.9),6,size=.1)
# ---- screen wall: 150 inch screen on slats, halo light, two slim towers, low cabinet, subwoofer
SZ,SW,SH_=5.15,10.9,6.13                                              # 150 inch, 16:9
flutes('x',X0+.03,1,Y0+.1,Y1-.1,.33,DC,'walnutd',.22,.08); box('skb',X0,X0+.14,Y0+.1,Y1-.1,0,.33,'black')
a,b,c,d=SY-SW/2,SY+SW/2,SZ-SH_/2,SZ+SH_/2
for p,q,r_,t_ in((a-.02,b+.02,c-.05,c),(a-.02,b+.02,d,d+.05),(a-.05,a,c,d),(b,b+.05,c,d)): box('halo',X0+.14,X0+.18,p,q,r_,t_,'led')
box('scf',X0+.18,X0+.33,a-.14,b+.14,c-.14,d+.14,'black'); box('scr',X0+.33,X0+.335,a,b,c,d,'scrn')
l=light('AREA',(X0+.8,SY,SZ),50,(.62,.74,1),rot=(0,R(-90),0)); l.data.shape='RECTANGLE'; l.data.size=SH_*F; l.data.size_y=SW*F
for y in(SY-SW/2-.62,SY+SW/2+.62): box('spk',X0+.15,X0+.75,y-.24,y+.24,.1,6.6,'black',.03)
for y in(SY-SW/2-.62,SY+SW/2+.62):
    for z,r_ in((5.9,.10),(5.2,.17),(4.5,.17),(3.8,.17)):
        q=lathe('spc',0,0,[(.02,.0),(r_*.6,.012),(r_,.03),(r_+.02,.0)],'dgrey',24); q.rotation_euler=(0,R(90),0); q.location=((X0+.752)*F,y*F,z*F)
box('con',X0+.15,X0+1.35,SY-4.0,SY+4.0,.55,1.75,'walnutd',.02); box('cot',X0+.15,X0+1.40,SY-4.05,SY+4.05,1.75,1.82,'blackm',.01); box('col',X0+.2,X0+.3,SY-3.9,SY+3.9,.49,.54,'led'); [box('cog',X0+1.35,X0+1.36,SY-4.0+k*2.0-.012,SY-4.0+k*2.0+.012,.58,1.72,'black') for k in(1,2,3)]
box('avr',X0+.45,X0+1.2,SY-.7,SY+.7,1.82,2.25,'black',.02); box('avd',X0+1.2,X0+1.21,SY-.35,SY+.35,2.0,2.14,'screen'); lathe('avk',0,0,[(.10,0),(.10,.05),(.02,.05)],'steel',18); q=TAGS['theatre'][-1]; q.rotation_euler=(0,R(90),0); q.location=((X0+1.2)*F,(SY+.52)*F,2.05*F)
box('cen',X0+.5,X0+1.1,SY-2.6,SY-1.0,1.82,2.4,'black',.03)
# ---- recliners: front row of four on the floor, four on the first step, three on the top step
def recl(x,y,ang,n=3,rec=(),z=0):
    W=1.98; A=.62; L=n*W+(n+1)*A; P=[box('rbs',-L/2+.08,L/2-.08,-1.15,1.35,.06,.28,'black'),box('rbl',-L/2+.2,L/2-.2,-1.18,-1.15,.16,.21,'led')]
    for i in range(n+1):
        ax=-L/2+A/2+i*(W+A); P+= [puff(ax,-.02,1.12,A-.02,2.75,1.72,'tlea',.03,9,seed=i),lathe('cup',ax,-1.0,[(.175,1.975),(.185,2.02),(.145,2.02),(.135,1.90),(.02,1.895)],'steel',20),lathe('cul',ax,-1.0,[(.137,1.985),(.137,2.0)],'led',20)]
    for i in range(n):
        cx=-L/2+A+W/2+i*(W+A); r_=i in rec
        P.append(puff(cx,-.28,1.28,W-.03,2.05,.66,'tlea',.07,7,seed=i+3))
        for k,(yb,zb,hb) in enumerate(((.72,1.95,.95),(.86,2.68,.85),(1.0,3.30,.72))): q=puff(cx,yb+(.10*k if r_ else 0),zb-(.07*k if r_ else 0),W-.06,.62,hb,'tlea',.10,6,seed=i*3+k); q.rotation_euler=(R(-20 if r_ else -11),0,0); P.append(q)
        P.append(box('rbk',cx-W/2+.02,cx+W/2-.02,1.05,1.32,.5,3.3,'tlea',.08,4))
        if r_: q=puff(cx,-2.05,1.28,W-.10,1.35,.36,'tlea',.05,6,seed=i+9); q.rotation_euler=(R(-4),0,0); P+=[q,box('rar',cx-.5,cx-.42,-1.9,-1.0,.85,.95,'steel'),box('rar',cx+.42,cx+.5,-1.9,-1.0,.85,.95,'steel')]
        else: P.append(puff(cx,-1.26,.82,W-.06,.30,1.02,'tlea',.05,6,seed=i+9))
    return grp(x,y,ang,P,z)
recl(-1.2,SY,-90,4,(1,)); recl(4.6,SY,-90,4,(3,),HB); recl(10.4,SY,-90,3,(),HC)
pillow('p',1.3,1.3,.45,'navy',(10.75,SY-2.6,HC+2.25),(R(68),0,R(-90)))
# ---- low walnut ledge behind the open part of the back row
box('hw',X1,13.08,41.95,44.80,0,4.15,'walnutd',.01); box('hwt',X1-.06,13.14,41.90,44.82,4.15,4.23,'blackm',.01); box('hwl',13.08,13.10,42.0,44.75,4.08,4.12,'led'); vase(12.92,44.3,4.23,.35,.11,8,.2,12,'green'); light('POINT',(13.6,43.4,3.8),5,size=.1)
# back wall: slats and two fabric panels, rear speakers
flutes('x',X1-.03,-1,44.95,51.05,.33+HC,DC,'walnutd',.22,.08)
for y in(45.9,50.1): box('rsp',X1-.60,X1-.12,y-.35,y+.35,6.2,7.3,'black',.04)
# ---- projector under the stars
rod((6.9,SY,TC),(6.9,SY,8.85),.04,'black'); box('prj',6.25,7.55,SY-.75,SY+.75,8.35,8.85,'black',.06); q=lathe('prl',0,0,[(.02,.10),(.15,.10),(.19,0),(.19,.14)],'steel',24); q.rotation_euler=(0,R(-90),0); q.location=(6.25*F,(SY+.3)*F,8.60*F)
# ---- blackout curtains on the balcony door
curtain('blk',-2.7,.55,51.12,.04,DC,'tpan',.15,.36); curtain('blk',7.6,10.95,51.12,.04,DC,'tpan',.15,.36); box('pel',-2.9,11.1,50.85,51.74,DC-.5,DC,'walnutd')
# ---- snack bar in the old dressing corner
bx=18.15
box('bb',bx+.12,AX1-.03,AY0+.04,AY1-.04,.0,.30,'black'); box('bb',bx,AX1-.03,AY0+.04,43.0,.30,3.0,'walnutd',.01); box('bt',bx-.08,AX1-.03,AY0+.04,AY1-.04,3.0,3.12,'blackm',.01); box('bl',bx-.02,bx,AY0+.1,42.95,2.92,2.97,'led'); [box('bg',bx-.012,bx,y-.012,y+.012,.36,2.94,'black') for y in(38.8,40.2,41.6)]; [box('bh',bx-.05,bx-.01,y-.5,y+.5,2.62,2.66,'brass') for y in(38.1,39.5,40.9,42.3)]
box('fr',bx+.08,AX1-.03,43.0,AY1-.04,.30,3.0,'black'); box('frl',bx+.5,AX1-.1,43.12,AY1-.16,2.82,2.88,'led'); box('fri',AX1-.25,AX1-.2,43.1,AY1-.14,.4,2.9,'steel')
for z in(.42,1.25,2.05):
    box('frs',bx+.25,AX1-.2,43.1,AY1-.14,z,z+.03,'steel')
    for k in range(6): [lathe('fb',bx+.45+j*.42,43.3+k*.25,[(.02,z+.03),(.085,z+.04),(.085,z+.42),(.035,z+.52),(.035,z+.62)],('red','bottle','brass','navy','alloyb','rust')[(k+j)%6] if (k+j)%6!=4 else 'steel',10) for j in range(2)]
box('frg',bx-.01,bx+.01,43.1,AY1-.14,.42,2.9,'smokel'); [box('frf',bx-.03,bx+.04,a_,b_,c_,d_,'black') for a_,b_,c_,d_ in((43.0,43.1,.3,3.0),(AY1-.14,AY1-.04,.3,3.0),(43.1,AY1-.14,.3,.42),(43.1,AY1-.14,2.9,3.0))]; box('frh',bx-.10,bx-.05,43.16,43.22,1.2,2.4,'brass')
box('bk',AX1-.07,AX1-.03,AY0+.04,AY1-.04,3.12,DC,'rmarble')
for z in(5.0,6.3,7.6): box('bs',AX1-.85,AX1-.07,AY0+.5,AY1-.5,z,z+.09,'walnutd',.01); box('bsl',AX1-.13,AX1-.09,AY0+.55,AY1-.55,z-.035,z,'led')
rnd=random.Random(17)
for z in(5.09,6.39,7.69):
    y=AY0+.75
    while y<AY1-.7:
        k=rnd.random()
        if k<.45: h=rnd.uniform(.75,.95); lathe('bo',AX1-.45,y,[(.02,z),(.11,z+.01),(.11,z+h*.62),(.04,z+h*.8),(.04,z+h)],rnd.choice(('bottle','rust','navy','brass','ceramic')),14); y+=.36
        elif k<.8: lathe('gl',AX1-.45,y,[(.09,z),(.11,z+.45)],'glass2',14); y+=.32
        else: lathe('jr',AX1-.45,y,[(.02,z),(.2,z+.01),(.2,z+.5),(.14,z+.56)],rnd.choice(('pcorn','card','ceramic')),18); lathe('jl',AX1-.45,y,[(.15,z+.55),(.15,z+.64),(.02,z+.65)],'brass',16); y+=.58
# popcorn machine, coffee machine, bowls
px,py=19.15,38.65; box('pm',px-.55,px+.55,py-.6,py+.6,3.12,3.75,'red',.03); box('pmt',px-.6,px+.6,py-.65,py+.65,5.0-.22,4.98,'red',.03); [box('pmp',a_,a_+.05,b_,b_+.05,3.75,4.78,'brass') for a_ in(px-.54,px+.49) for b_ in(py-.59,py+.54)]; box('pmg',px-.53,px-.52,py-.54,py+.54,3.77,4.77,'glass'); lathe('pmk',px,py,[(.02,4.35),(.2,4.36),(.22,4.6),(.02,4.62)],'steel',18); box('pml',px-.3,px+.3,py-.3,py+.3,4.74,4.77,'led')
v=[];f=[]; rp=random.Random(3)
for i in range(260):
    a_,r_=rp.uniform(0,6.28),rp.random()**.5; x,y=px+.47*r_*math.cos(a_),py+.50*r_*math.sin(a_); z=3.80+.34*(1-r_*r_)+rp.uniform(-.03,.05); s=rp.uniform(.04,.065); k=len(v); v+=[(x-s,y,z),(x,y-s,z),(x+s,y,z),(x,y+s,z),(x,y,z+s),(x,y,z-s)]; f+=[(k,k+1,k+4),(k+1,k+2,k+4),(k+2,k+3,k+4),(k+3,k,k+4),(k+1,k,k+5),(k+2,k+1,k+5),(k+3,k+2,k+5),(k,k+3,k+5)]
mesh('pc',v,f,'pcorn'); light('POINT',(px-.2,py,4.6),2,size=.1)
box('cm',18.75,19.75,40.5,41.5,3.12,4.55,'black',.06); box('cmp',18.70,18.78,40.6,41.4,4.0,4.45,'steel',.02); lathe('cmc',18.55,41.0,[(.02,3.2),(.12,3.21),(.15,3.5),(.135,3.5),(.11,3.25)],'ceramic',18); box('cmt',18.35,18.8,40.7,41.3,3.12,3.18,'steel')
for y,m_ in((42.2,'pcorn'),(42.85,'rust')): lathe('bw',18.75,y,[(.12,3.12),(.15,3.14),(.28,3.36),(.26,3.36),(.10,3.18)],'white',24); lathe('bwp',18.75,y,[(.02,3.40),(.14,3.37),(.23,3.31)],m_,18)
words('HOME  THEATRE',.46,AX0+3.5,AY0+.04,7.95,'sign',.04,'w',1.12); ob=TAGS['theatre'][-1]; ob.rotation_euler=(0,0,R(180)); ob.location=(2*(AX0+3.5)*F,2*(AY0+.06)*F,0)
# ledge with two stools, and "now showing" frames
box('lg',13.55,17.6,AY0+.03,AY0+1.15,3.40,3.52,'blackm',.01); box('lgl',13.6,17.55,AY0+.05,AY0+.09,3.34,3.40,'led'); [box('lgb',x,x+.1,AY0+.04,AY0+.95,0,3.4,'black') for x in(13.75,17.3)]
for x in(14.75,16.45): lathe('st',x,AY0+1.95,[(.62,.035),(.64,.06),(.10,.12),(.06,.2),(.06,2.35)],'brass',28); lathe('sts',x,AY0+1.95,[(.30,2.35),(.60,2.42),(.64,2.55),(.58,2.70),(.02,2.74)],'tpan',32); ring(x,AY0+1.95,.95,.42,.025,'brass',28,6)
for x,m_ in((14.3,'artbw'),(15.7,'art'),(17.05,'artbl')): box('nsf',x-.62,x+.62,AY0+.03,AY0+.14,4.2,6.75,'black',.01); box('nsl',x-.58,x+.58,AY0+.14,AY0+.145,4.25,4.30,'led'); box('nsl',x-.58,x+.58,AY0+.14,AY0+.145,6.65,6.70,'led'); box('nsa',x-.52,x+.52,AY0+.14,AY0+.15,4.38,6.57,m_)
