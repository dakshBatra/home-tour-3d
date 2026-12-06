# Front setback, boundary wall and gates, from the ground floor drawing (GFL).
# Boundary wall y -10.37..-9.62. Solid from the north party wall to x -1.24, then the gate line to the south wall at 20.13,
# with two lamp pillars at x 4.76 and 14.13 (the drawing's 6' + 9'-4 1/2" + 6').
ROOM[0]='gyard'
def slope(nm,x0,x1,y0,y1,m,dz=0,n=1):
    v=[];f=[]
    for i in range(n+1): y=y0+(y1-y0)*i/n; v+=[(x0,y,GZ(y)+dz),(x1,y,GZ(y)+dz)]
    for i in range(n): f.append((2*i,2*i+1,2*i+3,2*i+2))
    return mesh(nm,v,f,m)
# setback floor inside the gate (part of the parking), apron outside it down to the footpath
slope('ysl',-11.23,20.13,-9.62,-.37,'gtile',0,4); box('ythr',-1.24,20.13,-10.37,-9.62,-1.4,-.6,'stonec')
slope('apr',-12.6,21.4,-16.0,-10.37,'pave',0,3); mesh('aprf',[(-12.6,-16.0,-1.32),(21.4,-16.0,-1.32),(21.4,-16.0,-2),(-12.6,-16.0,-2)],[(0,1,2,3)],'conc')
for k in range(4): y=-15.4+k*1.3; slope('ast',4.0,15.4,y,y+.12,'blackm',.006)
slope('drn',-1.24,20.13,-9.58,-9.12,'dgrey',.008)
for k in range(53): x=-1.1+k*.4; slope('drs',x,x+.14,-9.54,-9.16,'black',.014)
# side boundary walls along the setback, the solid front wall with the name, the end pier
WH=5.3
for a,b in((-11.98,-11.23),(20.13,20.88)): box('cw',a,b,-10.37,-.37,-1.4,WH,'gwall'); box('cwc',a-.06,b+.06,-10.43,-.37,WH,WH+.14,'blackm')
box('fw',-11.98,-1.24,-10.37,-9.62,-1.4,WH,'gwall'); box('fwc',-12.04,-1.24,-10.43,-9.56,WH,WH+.14,'blackm')
box('fws',-11.98,-2.0,-10.47,-10.37,-1.2,WH,'stonec')
box('gp',-2.0,-1.24,-10.52,-9.47,-1.4,WH+.7,'stonec'); box('gpc',-2.07,-1.17,-10.59,-9.40,WH+.7,WH+.86,'blackm')
words('HOUSE OF DAKSH BATRA',.46,-6.9,-10.5,3.55,'sign',.06,'w',1.18); box('sgb',-11.2,-2.6,-10.50,-10.47,2.95,4.2,'black')
l=light('AREA',(-6.9,-11.3,4.7),26,(1,.74,.45),rot=(R(90),0,0)); l.data.shape='RECTANGLE'; l.data.size=8.4*F; l.data.size_y=.2*F
# bell and letter box on the end pier, beside the walk-in gate
box('bell',-1.84,-1.40,-10.56,-10.52,3.9,4.7,'steel',.01); box('bels',-1.77,-1.47,-10.575,-10.56,4.3,4.6,'screen')
box('lbx',-1.95,-1.29,-10.80,-10.52,2.2,3.2,'black',.02); box('lbs',-1.85,-1.39,-10.815,-10.80,2.85,2.92,'steel')
# lamp pillars
for x in(4.76,14.13):
    box('gp',x-.5,x+.5,-10.52,-9.47,-1.4,WH+.7,'stonec'); box('gpc',x-.57,x+.57,-10.59,-9.40,WH+.7,WH+.86,'blackm')
    box('gl_',x-.22,x+.22,-10.22,-9.78,WH+.86,WH+1.65,'shade'); box('glc',x-.27,x+.27,-10.27,-9.73,WH+1.65,WH+1.73,'black'); light('POINT',(x,-10.0,WH+1.3),30,(1,.78,.5),.4)
# step lights in the side walls of the setback
for y in(-8.0,-4.0):
    for x,s in((20.11,-1),(-11.21,1)): box('stl',x-.02,x+.02,y-.35,y+.35,GZ(y)+1.0,GZ(y)+1.25,'lamph'); light('POINT',(x+s*.4,y,GZ(y)+1.15),3.5,(1,.78,.5),.1)
# planter along the inside of the solid wall
box('plb',-11.23,-2.0,-9.62,-8.5,-.6,1.4,'stonec'); box('plt',-11.15,-2.08,-9.55,-8.58,1.25,1.3,'soil'); shrub(-11.0,-2.3,-9.5,-8.6,1.3,1.6,500,'lf2',71)
# gates: black steel frame with wooden slats, like the doors of the house. All three open inwards.
GH_=5.2
def leafp(L,z0,n):
    P=[box('gfr',0,L,-.07,.07,z0,z0+.2,'black'),box('gfr',0,L,-.07,.07,z0+GH_-.2,z0+GH_,'black')]
    for k in range(n+1): x=(L-.16)*k/n; P.append(box('gfv',x,x+.16,-.07,.07,z0+.2,z0+GH_-.2,'black'))
    z=z0+.29; k=0
    while z<z0+GH_-.35: P.append(box('gsl',.1,L-.1,-.045,.02,z,z+.2,'bronze' if k in(10,11) else 'slat')); z+=.315; k+=1
    return P
gy=-9.95; z0=-.22
for hx,L,a0,a1,lab in((5.28,4.16,0,80,'Gate'),(13.61,4.16,180,100,'Gate'),(-1.22,5.46,0,85,'Small gate'),(14.65,5.46,0,85,'Side gate')):
    with mv('hinge',lab,'door',pivot=(hx,gy),ang=a1-a0,len=L,a0=a0):
        P=leafp(L,z0,3 if L<5 else 4); P.append(rod((L-.25,.12,2.8),(L-.25,.12,4.0),.04,'steel')); grp(hx,gy,a0,P)
box('gst',5.26,13.63,-10.02,-9.88,-.62,-.58,'steel')
# soffit of the 5' balcony projection over the setback is built in site.py ('bsf'); planting at the south end
potplant(19.3,-1.5,4.6,301,'plant','clay',.6,1.4); potplant(19.3,-3.3,3.6,302,'green','dgrey',.55,1.3)
