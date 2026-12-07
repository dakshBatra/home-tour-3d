# ================= 4th floor open plan: no Bedroom-1, no wall between the living room and the theatre. Feet, same axes as the floor model.
# Bedroom-1 is a lounge open to the living room and the front balcony, the kitchen's right-hand counter is a peninsula with a breakfast bar,
# and a blackout curtain on a ceiling track (drawn open) can close the theatre off from the living room.

# ---- ceiling over the old walls: flush with the false ceilings on either side
ROOM[0]='kitchen'; UP[0]=1; box('cfl',-.4,.02,0,19.4,DC,RH,'ceil'); UP[0]=0
ROOM[0]='living'; UP[0]=1; box('cfl',-.4,11.38,18.98,19.4,DC,RH,'ceil'); box('cfl',-11.62,11.13,35.36,35.77,DC,RH,'ceil'); UP[0]=0

# ---- theatre curtain: walnut pelmet where the wall was, black track, blackout curtain drawn open to both ends
box('pel',-11.0,11.13,35.30,35.82,DC-.45,DC,'walnutd',.01); box('trk',-11.0,11.13,35.52,35.60,DC-.52,DC-.45,'black')
box('pll',-10.9,11.03,35.30,35.34,DC-.47,DC-.44,'led'); box('thr',-11.0,11.13,35.66,35.75,0,.035,'brass')
curtain('c4',-10.95,-9.25,35.56,.04,DC-.53,'tpan',.24,.26); curtain('c4',9.35,11.07,35.56,.04,DC-.53,'tpan',.24,.26)

# ---- low walnut console where the TV wall was: the living room's sofas face it, the lounge sits beyond
box('dvp',1.5,9.5,19.75,20.65,0,.28,'black'); box('dvc',1.3,9.7,19.6,20.8,.28,2.5,'walnutd',.02); box('dvt',1.25,9.75,19.55,20.85,2.5,2.58,'blackm',.01)
for yy in(19.7,20.66): box('dvl',1.55,9.45,yy,yy+.04,.22,.26,'led')
for x in(3.4,5.5,7.6): box('dvg',x-.012,x+.012,19.585,20.815,.32,2.46,'black')
vase(2.3,20.2,2.58,.95,.24,61,.45,24); lathe('dvs',5.0,20.2,[(.02,2.58),(.3,2.6),(.36,2.9),(.2,3.3),(.26,3.6),(.02,3.62)],'ceramic',32)
box('bk',6.4,7.3,19.9,20.5,2.58,2.68,'paper',.01); box('bk',6.45,7.2,19.95,20.45,2.68,2.76,'rust',.01); lathe('bw',8.6,20.2,[(.06,2.58),(.3,2.7),(.36,2.86)],'brass',32)

# ---- kitchen peninsula: walnut flutes on its back, a marble breakfast bar towards the lounge
ROOM[0]='kitchen'
box('pkb',-.38,-.335,0,12.0,.33,2.78,'black'); box('pkb',-.38,-.335,12.0,15.0,.33,DC-.03,'black'); box('pkp',-.38,-.30,0,15.0,0,.33,'black')
flutes('x',-.34,1,.04,11.96,.33,2.76,'walnutd',.2,.07); flutes('x',-.34,1,12.03,14.97,.33,DC-.03,'walnutd',.2,.07)
box('bart',-.38,1.2,5.2,11.85,2.78,2.9,'marble',.012); box('barled',.95,1.05,5.35,11.7,2.72,2.77,'led')
for y in(5.3,11.63): box('barl',.98,1.1,y,y+.12,0,2.78,'brass')

# ---- lounge in Bedroom-1: its tray ceiling, lights and balcony curtains, the panelled wall by the toilet, then the seating
s_=open(MD+'/bed1.py').read(); exec(compile(s_[:s_.index('# bed per plan')],'bed1.py','exec'))
for y in(6.1,8.5,10.9):
    x=1.65; lathe('st',x,y,[(.5,.03),(.52,.05),(.08,.1),(.05,.18),(.05,1.95)],'brass',24); lathe('sts',x,y,[(.24,1.95),(.5,2.0),(.54,2.1),(.5,2.22),(.02,2.25)],'tlea',32); ring(x,y,.72,.34,.022,'brass',28,6)
box('rug',4.4,12.75,5.0,15.95,0,.06,'rug',.02)
sofa(11.6,10.4,-90,7.6,2.7,3,'bouc',cus=((-2.3,'rust',1.4,6),(0,'navy',1.3,-4),(2.3,'green',1.4,-7)))
sofa(7.3,15.35,0,5.6,2.7,2,'bouc',cus=((-1.6,'green',1.4,7),(1.6,'rust',1.4,-6)))
chair(5.3,6.0,R(-30),'rust'); chair(8.9,5.6,R(24),'rust')
lathe('lcb',7.7,10.3,[(.75,0),(.72,.08),(.5,.2),(.45,1.26)],'walnutd',40); lathe('lct',7.7,10.3,[(.02,1.26),(1.38,1.26),(1.42,1.3),(1.42,1.36),(1.38,1.4),(.02,1.4)],'marble',56)
vase(7.3,10.0,1.4,.45,.2,51,.35,20,'green'); box('bk',7.9,8.7,10.5,11.1,1.4,1.48,'paper',.01); box('bk',7.95,8.6,10.55,11.0,1.48,1.55,'navy',.01); lathe('bw',8.2,9.6,[(.06,1.4),(.24,1.5),(.28,1.66)],'ceramic')
for x,y,lamp in((11.6,15.5,True),(11.6,5.85,False)):
    lathe('stb',x,y,[(.42,0),(.38,.06),(.1,.12),(.1,1.85)],'brass',32); lathe('stt',x,y,[(.02,1.85),(.56,1.85),(.58,1.9),(.56,1.95),(.02,1.95)],'marble',40)
    if lamp: lathe('lb',x,y,[(.26,1.95),(.28,2.0),(.07,2.1),(.05,2.85)],'brass'); lathe('lsh',x,y,[(.5,2.75),(.38,3.65)],'shade',40); light('POINT',(x,y,3.2),8,size=.2)
    else: vase(x,y,1.95,.6,.17,53,.3,18)
potplant(12.4,18.4,4.6,9); potplant(10.9,.95,4.0,10)   # in the corner by the pillar, clear of the way in from the kitchen
