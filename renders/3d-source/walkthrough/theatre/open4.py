# ================= 4th floor open plan, version 3: no Bedroom-1; the theatre keeps its wall, with the door moved east (tmodel.py).
# Feet, same axes as the floor model. Bedroom-1 is open to the living room and the front balcony and holds the dining table (hall4.py);
# the kitchen's right-hand counter is a peninsula with a breakfast bar.

# ---- ceiling over the old walls: flush with the false ceilings on either side
ROOM[0]='kitchen'; UP[0]=1; box('cfl',-.4,.02,0,19.4,DC,RH,'ceil'); UP[0]=0
ROOM[0]='living'; UP[0]=1; box('cfl',-.4,11.38,18.98,19.4,DC,RH,'ceil'); UP[0]=0

# ---- kitchen peninsula: walnut flutes on its back, a marble breakfast bar towards the lounge
ROOM[0]='kitchen'
box('pkb',-.38,-.335,0,12.0,.33,2.78,'black'); box('pkb',-.38,-.335,12.0,15.0,.33,DC-.03,'black'); box('pkp',-.38,-.30,0,15.0,0,.33,'black')
flutes('x',-.34,1,.04,11.96,.33,2.76,'walnutd',.2,.07); flutes('x',-.34,1,12.03,14.97,.33,DC-.03,'walnutd',.2,.07)
box('bart',-.38,1.2,5.2,11.85,2.78,2.9,'marble',.012); box('barled',.95,1.05,5.35,11.7,2.72,2.77,'led')
for y in(5.3,11.63): box('barl',.98,1.1,y,y+.12,0,2.78,'brass')

# ---- Bedroom-1: its tray ceiling, lights and balcony curtains, the panelled wall by the toilet, the breakfast bar stools
s_=open(MD+'/bed1.py').read(); exec(compile(s_[:s_.index('# bed per plan')],'bed1.py','exec'))
for y in(6.1,8.5,10.9):
    x=1.65; lathe('st',x,y,[(.5,.03),(.52,.05),(.08,.1),(.05,.18),(.05,1.95)],'brass',24); lathe('sts',x,y,[(.24,1.95),(.5,2.0),(.54,2.1),(.5,2.22),(.02,2.25)],'tlea',32); ring(x,y,.72,.34,.022,'brass',28,6)
potplant(12.4,18.4,4.6,9); potplant(10.9,.95,4.0,10)   # in the corner by the pillar, clear of the way in from the kitchen
