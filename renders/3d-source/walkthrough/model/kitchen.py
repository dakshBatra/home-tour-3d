# ================= KITCHEN 11'3" x 13'4" + WET AREA 11'3" x 6'0" =================
ROOM[0]='kitchen'
KX0,KX1=-11.62,-.38
flatceil(KX0,KX1,0,19.38,DC)
downlights([(x,y) for x in(-8.6,-3.4) for y in(1.6,4.6,8,11.2,14.4,17.6)],e=17)
UP[0]=1; box('lin',-6.06,-5.94,7.5,16.5,DC-.03,DC,'spot'); UP[0]=0
def run(xw,s,y0,y1,doors,skip=()):
    """base units against wall xw with opening doors and drawers"""
    xf=xw+s*1.86; X=lambda a,b:(min(a,b),max(a,b)); n=doors; w=(y1-y0)/n
    a,b=X(xw,xw+s*1.6); box('kk',a,b,y0,y1,0,.35,'dgrey'); a,b=X(xw,xw+s*1.99); box('kc',a,b,y0,y1,2.78,2.9,'marble')
    a,b=X(xw,xw+s*.05); box('ks',a,b,y0,y1,2.9,4.75,'marble')
    with ins(): carcass('x',s,xw+s*.66,xf,y0,y1,.35,2.78,'cab',[y0+i*w-.025 for i in range(1,n)],top=False)
    for i in range(n):
        p,q=y0+i*w,y0+(i+1)*w
        if i%2:
            for z0,z1 in((.37,1.5),(1.53,2.15),(2.18,2.66)): drawer('x',s,xf,1.1,p,q,z0,z1,'cab',slide=.95,fill='plates' if z0<1.6 else 'cut')
        else:
            shutter('x',s,xf,p,q,.37,2.66,'cab','lo' if i%4 else 'hi',95,'Cabinet')
            with ins():
                BX('x','cbh',xw+s*.7,xf-s*.15,p+.05,q-.05,1.5,1.55,'cab'); xm=xw+s*1.3; c=(p+q)/2
                if not(xw<-5 and 2<c<6): lathe('pan',xm,c-.28,[(.22,.42),(.26,.48),(.27,.95),(.25,.95)],'steel',20); lathe('pan2',xm,c+.35,[(.18,.42),(.2,.46),(.2,1.1)],'white',18); lathe('pan3',xm,c,[(.28,1.56),(.33,1.62),(.34,2.0),(.32,2.0)],('steel','red','dgrey')[i%3],20)
    a,b=X(xf-s*.0,xf+s*.03); box('kg',a,b,y0,y1,2.67,2.77,'brass')
def upper(xw,s,y0,y1,n,glass=(),z0=4.75,z1=None):
    z1=z1 or DC; X=lambda a,b:(min(a,b),max(a,b)); w=(y1-y0)/n; xf=xw+s*1.1
    for i in range(n):
        p,q=y0+i*w,y0+(i+1)*w; hg='lo' if i%2 else 'hi'
        if i in glass:
            a,b=X(xw,xw+s*.06); box('uk',a,b,p,q,z0,z1,'walnut'); a,b=X(xw,xf)
            for yy in(p,q-.06): box('uks',a,b,yy,yy+.06,z0,z1,'walnut')
            for z in(z0,z0+1.4,z0+2.8,z1-.06): box('ush',a,b,p,q,z,z+.05,'walnut')
            for z in(z0+1.38,z0+2.78,z1-.08): a2,b2=X(xw+s*.1,xw+s*.16); box('ul',a2,b2,p+.1,q-.1,z-.02,z,'led')
            for yy in(p+.08,q-.11): a3,b3=X(xw+s*.9,xw+s*.95); box('ulv',a3,b3,yy,yy+.03,z0+.1,z1-.1,'led')
            rnd=random.Random(int(p*10))
            for z in(z0+.05,z0+1.45,z0+2.85):
                for k in range(3): r=rnd.uniform(.12,.2); lathe('cup',xw+s*.55,p+.3+(q-p-.6)*k/2,[(r*.6,z),(r,z+.2),(r*.9,z+rnd.uniform(.3,.7))],rnd.choice(['white','ceramic','glass2','white']),20)
            a,b=X(xf,xf+s*.05); hu=p+.02 if hg=='lo' else q-.02
            with mv('hinge','Glass cabinet','cab',pivot=(xf+s*.05,hu),ang=(1 if hg=='lo' else -1)*-s*95):
                box('ug',a,b,p+.1,q-.1,z0+.1,z1-.1,'smokel')
                for c,d,e_,f_ in((p+.02,p+.12,z0,z1),(q-.12,q-.02,z0,z1),(p+.12,q-.12,z0,z0+.1),(p+.12,q-.12,z1-.1,z1)): box('uf',a,b,c,d,e_,f_,'black')
        else:
            with ins():
                carcass('x',s,xw+s*.02,xf,p,q,z0,z1,'cab',(),(z0+1.4,z0+2.8)); rnd=random.Random(int(p*13))
                for z in(z0+.05,z0+1.45,z0+2.85):
                    for k in range(2): r=rnd.uniform(.14,.24); lathe('cup',xw+s*.55,p+.35+(q-p-.7)*k,[(r*.7,z),(r,z+.15),(r,z+rnd.uniform(.35,.8)),(r*.8,z+.8)][:3],rnd.choice(['white','ceramic','card','clay']),14)
            shutter('x',s,xf,p,q,z0+.02,z1-.02,'cab',hg,95,'Cabinet')
    a,b=X(xw+s*.35,xw+s*.45); box('ucl',a,b,y0+.05,y1-.05,z0-.03,z0,'led')
run(KX0,1,0,19.38,12); run(KX1,-1,0,12.0,8)
upper(KX0,1,1.7,5.9,3); upper(KX0,1,6.2,11.4,4,glass=(1,)); upper(KX0,1,14.1,17.3,2,glass=(1,)); upper(KX1,-1,.2,12.0,8,glass=(2,5))
for a,b in((-.37,1.63),(17.38,19.38)): box('colc',KX0,-10.98,max(a,0),b,2.9,4.75,'marble')
# hood + hob at plan position y=12.75
box('hdc',KX0,KX0+1.1,11.4,14.1,6.4,DC,'cab'); box('hd',KX0,KX0+1.55,11.45,14.05,5.55,6.4,'dgrey',.02); box('hdl',KX0+.3,KX0+1.2,11.8,13.7,5.53,5.55,'led')
box('hob',-11.35,-9.95,11.5,14.0,2.9,2.93,'tv',.01)
for px_,py_,r in((-10.95,12.2,.26),(-10.35,12.2,.2),(-10.95,13.35,.2),(-10.35,13.35,.26)): ring(px_,py_,2.97,r,.03,'black',24,6); lathe('brn',px_,py_,[(r*.5,2.93),(r*.45,2.98)],'dgrey',20); [box('gr',px_-r,px_+r,py_-.015,py_+.015,3.0,3.03,'black'),box('gr',px_-.015,px_+.015,py_-r,py_+r,3.0,3.03,'black')]
lathe('pot',-10.35,13.35,[(.3,3.04),(.34,3.1),(.36,3.5)],'red',32); lathe('potl',-10.35,13.35,[(.36,3.5),(.3,3.6),(.05,3.66),(.05,3.74)],'red',32)
# double sink in wet area (plan y 2.5..5.5)
for a,b in((2.55,3.95),(4.05,5.45)): box('snk',-11.3,-9.98,a,b,2.885,2.905,'steel',.01); box('snkd',-11.2,-10.08,a+.1,b-.1,2.906,2.91,'dgrey'); rod((-11.35,(a+b)/2,2.9),(-11.35,(a+b)/2,4.0),.035,'brass'); rod((-11.35,(a+b)/2,4.0),(-10.75,(a+b)/2,3.95),.03,'brass'); rod((-10.75,(a+b)/2,3.97),(-10.75,(a+b)/2,3.7),.03,'brass')
# glass partition between kitchen and wet area (plan y 6.04, out to x -7.5)
box('gp',-9.6,-7.5,6.02,6.06,.06,7.6,'glass'); box('gp',KX0+1.15,-9.63,6.02,6.06,2.9,7.6,'glass')
for a,b,c,d in((-7.55,-7.47,0,7.66),(-9.63,-7.5,0,.07),(-10.5,-7.5,7.58,7.66)): box('gpf',a,b,5.98,6.1,c,d,'black')
# tall fridge / oven unit inside the drawn right-hand counter footprint (power points at y=14)
with ins():
    carcass('x',-1,KX1,-2.3,12.0,15.0,0,DC,'cab',(),(6.92,)); BX('x','frb',KX1-.06,KX1-.1,12.06,14.94,.1,6.9,'white')
    for p in(12.06,13.47,14.86): BX('x','frs',KX1-.1,-2.2,p,p+.08,.1,6.9,'white')
    for z in(.12,1.4,2.6,3.8,5.0,6.0): BX('x','frh',KX1-.1,-2.1,12.14,14.86,z,z+.04,'white')
    rnd=random.Random(8)
    for z in(1.44,2.64,3.84,5.04):
        for k in range(7): r=rnd.uniform(.1,.19); lathe('btl',-1.4+rnd.uniform(-.3,.3),12.35+k*.39,[(r,z),(r,z+rnd.uniform(.3,.7)),(r*.4,z+.8)],rnd.choice(('green','clay','white','red','leafp','ivory','navy')),12)
for h,p,q,hy in(('lo',12.05,13.5,13.35),('hi',13.5,14.95,13.65)):
    shutter('x',-1,-2.3,p,q,.15,6.9,'dgrey',h,105,'Fridge',th=.09,extra=lambda hy=hy:box('frh',-2.52,-2.47,hy-.03,hy+.03,2.6,5.0,'brass'))
    shutter('x',-1,-2.3,p,q,6.95,DC-.05,'cab',h,95,'Cabinet')
# props
vase(-1.3,9.9,2.9,.6,.2,31,.42,24,'green'); vase(-10.9,8.2,2.9,.45,.17,32,.3,16,'green'); lathe('jar',-10.9,9.2,[(.2,2.9),(.22,3.4),(.12,3.5)],'ceramic'); lathe('jar',-10.95,9.75,[(.16,2.9),(.17,3.25),(.1,3.33)],'walnut')
for a,h in((15.0,1.2),(15.35,.95)): box('brd',-11.5,-11.42,a,a+.75,2.9,2.9+h,'walnut',.03)
box('mw',-1.6,-.45,6.6,8.3,2.9,3.85,'dgrey',.02); box('mwg',-1.63,-1.6,6.7,7.85,3.0,3.75,'tv'); lathe('frt',-1.5,4.5,[(.2,2.9),(.45,3.05),(.52,3.2)],'wick')
for i in range(6): a=i*1.05; lathe('fr',-1.5+.24*math.cos(a),4.5+.24*math.sin(a),[(.03,3.05),(.13,3.12),(.15,3.22),(.1,3.33),(.02,3.36)],['red','leafp','clay'][i%3],16)
