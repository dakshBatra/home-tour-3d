# 4th floor drawing, version 3: the architect's first floor sheet with Bedroom-1 opened up for a dining table for 10, 13 seats in the living room,
# and Bedroom-2 (with its dressing room, store and washing area) the home theatre behind its own wall, its door moved to the corner by the main door.
# The round lift taken out, a new title block. Sheet 2: the living room and the theatre larger, with a section through the recliners.
import zlib, math, sys, datetime
from reportlab.pdfbase.pdfmetrics import stringWidth
exec(open(sys.path[0]+'/geo.py').read())
SRC, OUT = sys.argv[1], sys.argv[2]

PURP=(.51,0,.68); BLK=(0,0,0); GRY=(.5,.5,.5); FURN=(.58,.44,0); FUR2=(.76,.64,.52); BLUE=(0,0,1); RED=(1,0,0); GRN=(0,.6,0); LGRY=(.73,.73,.73)
FONTS={'TB':'Times-Bold','TR':'Times-Roman','H':'Helvetica','HB':'Helvetica-Bold'}

class Pen:
    """PDF drawing operators. tf maps drawing units to points."""
    def __init__(s,tf): s.o=[]; s.tf=tf
    def w(s,v): s.o.append(f'{v:.2f} w')
    def col(s,c,fill=None):
        s.o.append('%.3f %.3f %.3f RG'%c); s.o.append('%.3f %.3f %.3f rg'%(fill or c))
    def dash(s,a=None): s.o.append(f'[{a[0]} {a[1]}] 0 d' if a else '[] 0 d')
    def pt(s,x,y): X,Y=s.tf(x,y); return f'{X:.2f} {Y:.2f}'
    def line(s,x0,y0,x1,y1): s.o.append(f'{s.pt(x0,y0)} m {s.pt(x1,y1)} l S')
    def poly(s,P,close=False,fill=False,stroke=True):
        q=[f'{s.pt(*P[0])} m']+[f'{s.pt(*p)} l' for p in P[1:]]
        s.o.append(' '.join(q)+(' h' if close else '')+(' B' if fill and stroke else ' f' if fill else ' S'))
    def rect(s,x0,x1,y0,y1,fill=False,stroke=True): s.poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],True,fill,stroke)
    def arc(s,cx,cy,r,a0,a1,n=None,move=True):
        n=n or max(2,int(abs(a1-a0)/15)+1); P=[(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
        s.poly(P)
    def circle(s,cx,cy,r,fill=False,stroke=True):
        P=[(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a))) for a in range(0,360,10)]; s.poly(P,True,fill,stroke)
    def text(s,t,x,y,size,font='TB',c=BLK,al='c',rot=0,raw=False):
        X,Y=(x,y) if raw else s.tf(x,y); W=stringWidth(t,FONTS[font],size); dx={'c':-W/2,'l':0,'r':-W}[al]
        ca,sa=math.cos(math.radians(rot)),math.sin(math.radians(rot)); X+=dx*ca; Y+=dx*sa
        e=t.encode('cp1252').replace(b'\\',b'\\\\').replace(b'(',b'\\(').replace(b')',b'\\)').decode('latin1')
        s.o.append('%.3f %.3f %.3f rg'%c); s.o.append(f'BT /{font} {size:.2f} Tf {ca:.4f} {sa:.4f} {-sa:.4f} {ca:.4f} {X:.2f} {Y:.2f} Tm ({e}) Tj ET')
    def raw(s,t): s.o.append(t)
    def get(s): return '\n'.join(s.o)+'\n'

def fi(v):
    """feet to 4'-6 3/4" style, rounded to 1/4 inch"""
    q=round(v*48)/48; f=int(q+1e-9); i=(q-f)*12; ii=int(i+1e-9); fr=i-ii; fs={0:'',.25:'¼',.5:'½',.75:'¾'}[round(fr*4)/4]
    return f"{f}'-{ii}{fs}\""

def dim(p,x0,y0,x1,y1,off,t=None,size=13,c=BLK):
    """dimension line parallel to the measured span, ticks at the ends, text above"""
    hor=abs(y1-y0)<1e-6; L=abs(x1-x0) if hor else abs(y1-y0); t=t or fi(L)
    p.col(c); p.w(.6); p.dash()
    if hor:
        y=y0+off; p.line(x0,y,x1,y); [p.line(x,y0+(.15 if off>0 else -.15),x,y+(.35 if off>0 else -.35)) for x in(x0,x1)]
        for x in(x0,x1): p.line(x-.22,y-.22,x+.22,y+.22)
        p.text(t,(x0+x1)/2,y+.18,size,'H',c)
    else:
        x=x0+off; p.line(x,y0,x,y1); [p.line(x0+(.15 if off>0 else -.15),y,x+(.35 if off>0 else -.35),y) for y in(y0,y1)]
        for y in(y0,y1): p.line(x-.22,y-.22,x+.22,y+.22)
        X,Y=p.tf(x-.18,(y0+y1)/2); p.text(t,X,Y,size,'H',c,'c',90,raw=True)


# ---------------------------------------------------------------- shared pieces (model feet)
X0,X1,Y0,Y1=-11.0,12.75,35.75,51.75; AX0,AX1,AY0,AY1=13.13,20.13,37.38,44.88; SY=45.3; SW,SH,SZ=10.9,6.13,5.15
PY0,PY1=40.7,51.10; PB,PC,HB,HC=2.25,8.05,.55,1.1; ROWS=((-1.2,4,(1,),0),(4.6,4,(3,),HB),(10.4,3,(),HC))
DA,DB,DH_=7.25,10.75,7.5     # the theatre door: opening from x 7'-3" to 10'-9", hinge at 7'-6" (the architect had it at -3'-3" to 3")
def run(p,x0,x1,y0,y1,back,n,arms=(),bd=.46,aw=.42):
    """a sofa in plan: the back on side back (+x -x +y -y), n seat cushions, arms at the 'lo' and/or 'hi' end of its length"""
    p.rect(x0,x1,y0,y1)
    if back in('+y','-y'):
        yb=y1-bd if back=='+y' else y0+bd; yf=y0 if back=='+y' else y1; p.line(x0,yb,x1,yb)
        a0=x0+(aw if 'lo' in arms else 0); a1=x1-(aw if 'hi' in arms else 0)
        for a in ([a0] if 'lo' in arms else [])+([a1] if 'hi' in arms else []): p.line(a,yf,a,yb)
        for i in range(1,n): x=a0+(a1-a0)*i/n; p.line(x,yf,x,yb)
    else:
        xb=x1-bd if back=='+x' else x0+bd; xf=x0 if back=='+x' else x1; p.line(xb,y0,xb,y1)
        a0=y0+(aw if 'lo' in arms else 0); a1=y1-(aw if 'hi' in arms else 0)
        for a in ([a0] if 'lo' in arms else [])+([a1] if 'hi' in arms else []): p.line(xf,a,xb,a)
        for i in range(1,n): y=a0+(a1-a0)*i/n; p.line(xf,y,xb,y)
def corner(p,x0,x1,y0,y1,backs,bd=.46):
    p.rect(x0,x1,y0,y1)
    for b in backs:
        if b=='+x': p.line(x1-bd,y0,x1-bd,y1)
        if b=='-x': p.line(x0+bd,y0,x0+bd,y1)
        if b=='+y': p.line(x0,y1-bd,x1,y1-bd)
        if b=='-y': p.line(x0,y0+bd,x1,y0+bd)
def dchair(p,x,y,face):
    """dining chair: seat and a curved back opposite the way it faces (degrees, 0 = +x)"""
    p.rect(x-.7,x+.7,y-.7,y+.7); b=face+180; p.w(1.0); p.arc(x,y,.86,b-70,b+70); p.w(.6)
def armchair(p,x,y,face):
    b=face+180; c,s=math.cos(math.radians(face)),math.sin(math.radians(face))
    P=[(x+u*c-v*s,y+u*s+v*c) for u,v in((-1.0,-1.1),(1.05,-1.1),(1.05,1.1),(-1.0,1.1))]; p.poly(P,True)
    p.w(1.0); p.arc(x,y,1.12,b-62,b+62); p.w(.6)
def plant(p,x,y,r=.52): p.col(GRN); p.w(.6); p.circle(x,y,r); p.circle(x,y,r*.45)
def lamp(p,x,y,r=.58): p.circle(x,y,r); p.circle(x,y,r*.55)

# ---------------------------------------------------------------- the theatre, shared by both sheets (model feet)
# Bedroom-2, its dressing room, the store and the washing area are one room. The screen is on the outer (north) wall,
# on a flat false wall between its two pillars; 11 recliners in three rows face it, the back two rows on steps.
def theatre(p,big=False,elec=True):
    # false wall over the old outer wall, between its two pillars
    p.col(BLK,(.88,.88,.88)); p.w(.6); p.dash(); p.poly([(-11.62,37.38),(X0,37.38),(X0,50.13),(-11.25,50.13),(-11.25,46.12),(-11.62,46.12)],True,True)
    # walnut ledge where the wall to the dressing room was, wall end
    p.col(BLK); p.w(.72); p.dash(); p.line(12.75,44.88,13.13,44.88)
    p.col(FURN); p.w(.6); p.rect(12.75,13.08,41.95,44.80)
    # screen wall: slats, screen, towers, console
    p.col(FURN); p.w(.5); p.rect(X0,X0+.30,Y0+.1,Y1-.1)
    for i in range(1,int((Y1-Y0-.2)/.30)): y=Y0+.1+i*.30; p.line(X0,y,X0+.30,y)
    p.col(BLK); p.w(2.2 if big else 1.6); p.line(X0+.36,SY-SW/2,X0+.36,SY+SW/2); p.w(.6)
    for y in(SY-SW/2-.62,SY+SW/2+.62): p.col(BLK); p.rect(X0+.15,X0+.75,y-.24,y+.24,fill=True)
    p.col(FURN); p.w(.6); p.rect(X0+.15,X0+1.40,SY-4.05,SY+4.05); p.col(BLK); p.rect(X0+.5,X0+1.1,SY-2.6,SY-1.0,fill=True); p.col(FURN); p.rect(X0+.45,X0+1.2,SY-.7,SY+.7)
    # the two steps under the back rows (the top one hatched closer)
    p.col(FUR2); p.w(.5)
    for a,b,s in((PB,PC,.5),(PC,X1,.25)):
        x=a+s
        while x<b-.05: p.line(x,PY0,x,PY1); x+=s
    p.col(FURN); p.w(.9); p.rect(PB,X1,PY0,PY1); p.rect(PC,X1,PY0,PY1)
    # recliners: 4 on the floor, 4 on the first step, 3 on the top step, all facing the screen
    def row(x,n,rec):
        W,A=1.98,.62; L=n*W+(n+1)*A
        p.col(FURN); p.w(.7); p.rect(x-1.15,x+1.35,SY-L/2+.08,SY+L/2-.08)
        for i in range(n+1):
            ay=SY-(-L/2+A/2+i*(W+A)); p.col(FURN); p.rect(x-1.15,x+1.35,ay-A/2+.01,ay+A/2-.01); p.circle(x-1.0,ay,.14)
        for i in range(n):
            cy=SY-(-L/2+A+W/2+i*(W+A)); p.col(FURN); p.w(.6); p.rect(x-1.30,x+1.05,cy-W/2+.03,cy+W/2-.03); p.rect(x+1.05,x+1.32,cy-W/2+.02,cy+W/2-.02)
            p.rect(x-1.41,x-1.26,cy-W/2+.05,cy+W/2-.05)
            if i in rec: p.dash((2,2)); p.rect(x-2.73,x-1.41,cy-W/2+.08,cy+W/2-.08); p.dash()
    for x,n,rec,_ in ROWS: row(x,n,rec)
    # fabric panels (posters and sconces between them) along both long walls
    p.col(FURN); p.w(.5)
    for a in(-9.70,-7.64,-5.58): p.rect(a,a+1.72,Y1-.16,Y1-.03)
    for i in range(8): a=-9.70+2.06*i; p.rect(a,a+1.72,Y0+.03,Y0+.16)
    # rear speakers on the back wall
    p.col(BLK)
    for y in(45.9,50.1): p.rect(X1-.60,X1-.12,y-.35,y+.35,fill=True)
    # blackout curtains on the balcony door
    p.col(FURN); p.w(.5)
    for a,b in((-2.7,.55),(7.6,10.95)):
        n=int((b-a)/.25); p.poly([(a+i*(b-a)/n,51.12+(.08 if i%2 else -.08)) for i in range(n+1)])
    # snack bar
    bx=18.15; p.col(FURN); p.w(.7); p.rect(bx-.08,AX1-.03,AY0+.04,AY1-.04); p.line(bx-.08,43.0,AX1-.03,43.0); p.w(.5)
    p.rect(18.75,19.75,40.5,41.5); p.rect(19.15-.55,19.15+.55,38.65-.6,38.65+.6); p.circle(19.15,38.65,.3)
    for y in(42.2,42.85): p.circle(18.75,y,.28)
    p.dash((3,2)); p.rect(AX1-.85,AX1-.07,AY0+.5,AY1-.5); p.dash()
    p.rect(13.55,17.6,AY0+.03,AY0+1.15)
    for x in(14.75,16.45): p.circle(x,AY0+1.95,.62)
    # projector (on the ceiling) and its throw to the screen
    p.col(BLK); p.w(.6); p.dash((4,2)); p.rect(6.25,7.55,SY-.75,SY+.75); p.dash((8,3)); p.col(LGRY); p.line(6.25,SY,X0+.4,SY); p.dash()
    # the door from the living room, opening into the theatre's walkway
    p.col(BLK); p.w(.8); p.dash(); p.line(DH_,Y0,DH_,Y0+3.0); p.w(.4); p.arc(DH_,Y0,3.0,0,90); p.w(.6)
    # ---- ceiling, shown dashed: raised tray with fibre-optic stars, AC diffusers
    p.col(GRY); p.w(.5); p.dash((5,3)); bx0,bx1,by0,by1=X0+1.6,X1-1.6,Y0+6.2,Y1-1.6; p.rect(bx0,bx1,by0,by1); p.dash((1,3)); p.rect(bx0-.25,bx1+.25,by0-.25,by1+.25); p.dash((5,3))
    for a,b in((-8.6,-4.2),(.2,4.6),(5.4,9.8)): p.rect(a,b,40.35,40.62)
    p.dash()
    import random; r=random.Random(44)
    p.col(GRY)
    for i in range(110):
        x,y=r.uniform(bx0+.3,bx1-.3),r.uniform(by0+.3,by1-.3)
        if abs(y-SY)<.9 and 6.1<x<7.7: continue
        p.raw('%s m %s l S'%(p.pt(x-.06,y),p.pt(x+.06,y))); p.raw('%s m %s l S'%(p.pt(x,y-.06),p.pt(x,y+.06)))
    if not elec: return
    # ---- electrical points (purple): lights, switches, sockets, AV
    p.col(PURP); p.w(.6)
    def dl(x,y): p.circle(x,y,.22); p.line(x-.16,y-.16,x+.16,y+.16); p.line(x-.16,y+.16,x+.16,y-.16)
    for x in(-9.4,-5.6,-1.8,2.0,5.8,9.6): dl(x,37.35)
    for x,y in((14.9,39.2),(14.9,42.6),(18.2,39.2),(18.2,42.6)): dl(x,y)
    for x in(-7.81,-5.75): p.poly([(x+.26*math.cos(math.radians(a)),Y1+.26*math.sin(math.radians(a))) for a in range(180,361,15)],True,True)
    for x in(-7.81,-5.75,-3.69,-1.63,.43,2.49,4.55): p.poly([(x+.26*math.cos(math.radians(a)),Y0+.26*math.sin(math.radians(a))) for a in range(0,181,15)],True,True)
    def sock(x,y,lab,ang=0):
        p.rect(x-.17,x+.17,y-.17,y+.17); p.line(x-.1,y,x+.1,y)
        if lab: p.text(lab,x+.30*math.cos(math.radians(ang)),y+.30*math.sin(math.radians(ang))-.1,7.5,'HB',PURP,'l' if math.cos(math.radians(ang))>.3 else 'r' if math.cos(math.radians(ang))<-.3 else 'c')
    def sw(x,y,lab=''):
        p.rect(x-.3,x+.3,y-.12,y+.12,fill=True)
        if lab: p.text(lab,x,y+.32,7.5,'HB',PURP)
    sw(11.75,Y1-.12,'SB+DIMMER'); sw(13.5,AY0+.12,'SB')
    p.rect(11.01,11.13,36.0,36.6,fill=True); p.text('SB',10.85,36.15,7.5,'HB',PURP,'r')          # by the door's latch side, on the pillar
    for y in(SY-1.6,SY+1.6): sock(X0+.25,y,'')
    p.text('AV SOCKETS + HDMI',X0+1.7,SY+4.4,7.5,'HB',PURP,'l')
    sock(6.9,SY+1.15,'PROJ. 6A + HDMI (CEILING)' if big else '',180)
    for y in(42.6,50.2): sock(X1-.25,y,'')
    for k,(x,n,_,_) in enumerate(ROWS): sock(x+.9,SY-(n*1.98+(n+1)*.62)/2-.32,'RECLINER' if k==0 else '',0)
    for y in(SY-SW/2-.62,SY+SW/2+.62): p.text('SPK',X0+.9,y,7,'HB',PURP,'l')
    p.text('SPK',X1-.8,45.9,7,'HB',PURP,'r'); p.text('SPK',X1-.8,50.1,7,'HB',PURP,'r')
    sock(AX1-.25,44.3,'16A',180); sock(AX1-.25,40.0,'6A',180); sock(AX1-.25,39.2,'6A',180)
    p.rect(-3.6,-1.4,Y1-.25,Y1-.05,fill=True); p.text('AC (HIGH WALL / DUCTED)',-2.5,Y1-.65,7,'HB',PURP)

# the wall between the living room and the theatre, its door moved east (sheet 1: lines over the whited-out architect's wall)
def theatre_wall_lines(p):
    p.col(BLK); p.w(.72); p.dash()
    for y in(35.38,35.75): p.line(-10.96,y,DA,y); p.line(DB,y,11.09,y)
    for x in(DA,DB): p.line(x,35.38,x,35.75)

# ---------------------------------------------------------------- the living room half: 13 seats round two coffee tables (both sheets)
def living_half(p):
    p.col(FUR2); p.w(.5); p.dash((3,2)); p.rect(-9.6,8.6,21.6,34.9); p.dash()
    p.col(FURN); p.w(.7)
    run(p,-5.5,4.5,22.2,25.05,'-y',4,('lo','hi')); run(p,-5.5,4.5,31.45,34.3,'+y',4,('lo','hi')); run(p,-8.85,-6.0,24.75,31.75,'-x',3,('lo','hi'))
    p.w(.6)
    for y in(26.35,30.15): armchair(p,6.6,y,180)
    p.circle(7.15,28.25,.45)
    for cx in(-2.8,1.8): p.rect(cx-1.8,cx+1.8,26.9,29.6); p.rect(cx-1.45,cx+1.45,27.3,29.2)
    for x,y in((-7.4,23.6),(-7.4,32.9)): p.rect(x-.75,x+.75,y-.75,y+.75); p.circle(x,y,.5)
    plant(p,10.6,20.4)
    p.col(FURN); p.w(.5); p.rect(-6.05,5.05,35.26,35.37)          # panelled wall behind the back sofa
    # ceiling, dashed: a fan over the seats, an AC cassette by the door
    p.col(GRY); p.w(.5); p.dash((5,3)); p.circle(-.5,28.25,2.15); p.rect(5.5,8.3,29.8,32.6); p.dash()

# ---------------------------------------------------------------- the dining room where Bedroom-1 was (sheet 1)
def dining(p):
    dx,dy=8.6,9.25
    p.col(FUR2); p.w(.5); p.dash((3,2)); p.rect(dx-4.0,dx+4.0,dy-5.3,dy+5.3); p.dash()
    p.col(FURN); p.w(.8); p.rect(dx-1.65,dx+1.65,dy-4.1,dy+4.1); p.w(.5); p.rect(dx-1.5,dx+1.5,dy-3.95,dy+3.95); p.w(.6)
    for i in range(4): yy=dy-3.0+2.0*i; dchair(p,dx-2.25,yy,0); dchair(p,dx+2.25,yy,180)
    dchair(p,dx,dy-4.75,90); dchair(p,dx,dy+4.75,270)
    p.col(GRY); p.w(.5); p.dash((5,3)); p.circle(dx,dy,1.35); p.dash()
    plant(p,12.4,18.4); plant(p,10.9,.95)
    # breakfast bar on the kitchen peninsula, three stools; tall fridge unit at its end
    p.col(FURN); p.w(.7); p.rect(-.38,1.2,5.2,11.85)
    for y in(6.1,8.5,10.9): p.circle(1.65,y,.5)
    p.rect(-2.3,-.38,12.0,15.0); p.line(-2.3,12.0,-.38,15.0); p.line(-2.3,15.0,-.38,12.0)
    p.text('DINING',dx,2.95,16,'TB'); p.text("13'-2\"X19'-0\"",dx,2.1,13,'TR')
    X,Y=p.tf(dx+.1,dy); p.text('TABLE FOR 10',X,Y,8,'HB',FURN,'c',90,raw=True)
    X,Y=p.tf(.45,8.5); p.text('BREAKFAST BAR',X,Y,7,'HB',FURN,'c',90,raw=True)
    p.text('TALL UNIT',-1.34,13.4,6,'HB',FURN); p.text('CHANDELIER ABOVE',dx,15.25,7,'HB',GRY)

# ---------------------------------------------------------------- sheet 1
d=open(SRC,'rb').read(); s=d.index(b'stream',d.index(b'/Length'))+7
L=int(d[d.index(b'/Length')+7:d.index(b'/Filter')].strip()); orig=zlib.decompress(d[s:s+L])
def strip_title(src,ymax=119.6):
    # drop every path of the architect's title block (everything drawn wholly below y 119.6), so it is gone, not just covered
    T=src.split(); out=[]; path=[]; ys=[]; nums=[]; dropped=0
    PATH={b'm',b'l',b'c',b'v',b'y',b'h',b're'}; PAINT={b'S',b's',b'f',b'F',b'f*',b'B',b'B*',b'b',b'b*',b'n'}
    for t in T:
        if t[:1].isdigit() or t[:1] in b'-.': nums.append(t); continue
        if t in PATH:
            if t==b're': x,y,w,h=map(float,nums); ys+=[y,y+h]
            else: ys+=[float(v) for v in nums[1::2]]
            path+=nums+[t]; nums=[]; continue
        if t in(b'W',b'W*'): path+=nums+[t]; nums=[]; ys.append(1e9); continue
        if t in PAINT:
            if path and ys and max(ys)<ymax: dropped+=1
            else: out+=path+nums+[t]
            path=[]; ys=[]; nums=[]; continue
        out+=path+nums+[t]; path=[]; ys=[]; nums=[]
    out+=path+nums
    print('title block paths removed:',dropped)
    return b'\n'.join(out)
orig=strip_title(orig)
p=Pen(P)
# cover what changes with white: Bedroom-2, Dress, the store and the washing area with the walls between them (the pillars stay)
p.col((1,1,1)); p.w(.1); p.dash()
for a,b,c,e in((-3.21,12.71,37.79,51.71),(-3.21,11.09,35.79,37.82),(12.71,20.09,37.79,44.84),(13.17,20.09,37.42,37.82),(-11.58,-3.21,37.42,50.09),(-10.96,-3.21,35.79,37.42),(-10.96,-3.21,50.09,51.71),(-10.96,-3.55,51.71,52.11)): p.rect(a,b,c,e,fill=True,stroke=False)
p.circle(-9.67,33.55,1.56,fill=True,stroke=False)
p.raw('1 1 1 rg 148.5 9.6 1360 108.9 re f')
# the dimension line that ran through the old lift
p.col(BLK); p.w(.72); p.line(-10.027,31.9,-10.027,35.2)
# new wall that closes the old washing area off from the balcony
p.line(-11.0,51.75,-3.63,51.75); p.line(-11.0,52.13,-3.63,52.13)
# open plan: Bedroom-1 (everything in it), the wall and door to the kitchen, the wall to the living room and its dimensions; the wall to the theatre, redrawn with its door moved
p.col((1,1,1)); p.w(.1); p.dash()
for a,b,c,e in((0.04,13.09,0.04,18.96),(-.42,0.04,0.04,15.6),(-1.6,0.04,15.6,18.96),(-.42,11.34,18.96,21.5),(-10.96,11.09,35.34,35.79),(-2.34,-.36,12.0,15.6),(-1.0,-.4,19.4,21.6)): p.rect(a,b,c,e,fill=True,stroke=False)
# version 3: the architect's dining table, sofa set (with the dimensions that place it) and room label in the living room
for a,b,c,e in((-9.52,-4.45,23.45,30.78),(-.6,11.31,27.45,35.34),(11.39,11.8,34.35,34.8),(-2.4,1.4,24.8,26.15)): p.rect(a,b,c,e,fill=True,stroke=False)
p.col(BLK); p.w(.72); p.line(-.38,0,-.38,15.5)
theatre_wall_lines(p)
dining(p)
living_half(p)
theatre(p)
p.text('LIVING ROOM',-.5,26.2,15,'TB'); p.text("23'-0\"X16'-0\"",-.5,25.5,13,'TR')
p.text('13 SEATS: TWO 4-SEATERS, A 3-SEATER, 2 ARMCHAIRS',-.5,20.55,7.5,'HB',FURN)
p.text('FAN',-.5,30.6,7,'HB',GRY); p.text('AC',6.9,32.05,7,'HB',GRY)
p.text('PANELLED WALL',-.5,34.62,6.5,'HB',FURN); p.text('THEATRE DOOR',9.65,34.6,7,'HB',GRY)
p.text('HOME THEATRE',-6.45,46.5,16,'TB'); p.text("24'-4½\"X16'-0\"",-6.45,43.9,14,'TR')
p.text('SNACK BAR',16.0,41.55,15,'TB'); p.text("7'-0\"X7'-6\"",16.0,40.95,13,'TR')
for x,t in((PB+.5,'STEP +6½"'),(PC+.45,'STEP +1\'-1"')): X,Y=P(x,47.6); p.text(t,X,Y,7.5,'HB',FURN,'c',90,raw=True)
X,Y=P(X0+.75,SY+1.3); p.text('150" SCREEN',X,Y,9,'HB',BLK,'c',90,raw=True)
p.text('PROJECTOR (CEILING)',6.9,SY-1.15,7.5,'HB',BLK); p.text('6A + HDMI POINT',6.9,SY-1.55,7,'HB',PURP)
p.text('STAR CEILING IN RAISED TRAY',-6.6,50.6,8,'HB',GRY)
p.text('LINEAR AC DIFFUSERS',-6.4,41.0,7.5,'HB',GRY)
X,Y=P(12.55,44.1); p.text('4\'-2" HIGH LEDGE',X,Y,7,'HB',FURN,'c',90,raw=True)
p.text('DRINKS FRIDGE',19.1,43.75,6.5,'HB',FURN)
p.text('POPCORN',19.15,37.72,6,'HB',FURN); p.text('COFFEE',19.25,41.65,6,'HB',FURN)
p.text('STAND-UP LEDGE + 2 STOOLS',15.6,AY0+.45,6.5,'HB',FURN)
p.text('BLACKOUT CURTAINS',4.2,51.35,7,'HB',FURN)
# key dimensions inside the theatre
dim(p,X0+.36,SY-SW/2,X0+.36,SY+SW/2,1.25,fi(SW)+' SCREEN',8,BLUE)
dim(p,X0+.36,38.8,-.75,38.8,0,'FRONT ROW TO SCREEN '+fi(-.75-X0-.36),8,BLUE)
# changes, legend and notes in the right margin
lx,ly=1318,1720
p.raw('0 0 0 RG 0.6 w')
def mt(t,y,size=9,font='H',c=BLK): p.text(t,lx,y,size,font,c,'l',raw=True)
mt('VERSION 3: WHAT CHANGES',ly,11,'HB'); y=ly-18
for t in('Living room and dining for 23:','13 seats round two coffee tables in','the living room (two 4-seaters, a','3-seater, 2 armchairs) and a table','for 10 where Bedroom-1 was, by the','kitchen\'s breakfast bar, under the','chandelier. No walls between the','kitchen, dining and living room.','',
         'Home theatre behind its own wall:','Bedroom-2, its Dress, the store and','the washing area are one theatre','with 11 recliners on two steps and','a snack bar. Its door moves 10\'-6"','to the corner by the main door,','clear of the back sofa. A new wall','shuts the old washing area off','from the balcony.','',
         'Dressing room 1 is the way to','Toilet 1. Check that none of the','removed walls is load-bearing.','','The round lift in the living room is','removed (as on every floor).'):
    mt(t,y,8.5); y-=12
y-=10; mt('THEATRE ELECTRICAL',y,11,'HB',PURP); y-=20
def leg(draw,t):
    global y
    X,Y=lx+8,y+3; p.col(PURP); p.w(.6); p.dash(); draw(X,Y); p.text(t,lx+24,y,8,'H',BLK,'l',raw=True); y-=16
leg(lambda X,Y:(p.raw(f'{X-5:.1f} {Y-5:.1f} m {X+5:.1f} {Y+5:.1f} l S {X-5:.1f} {Y+5:.1f} m {X+5:.1f} {Y-5:.1f} l S'),p.raw(' '.join([f'{X+6*math.cos(a/9):.1f} {Y+6*math.sin(a/9):.1f} '+('m' if a==0 else 'l') for a in range(0,57)])+' S')),'Downlight (dimmable)')
leg(lambda X,Y:p.raw(' '.join([f'{X+6*math.cos(a/9):.1f} {Y-3+6*math.sin(a/9):.1f} '+('m' if a==0 else 'l') for a in range(0,29)])+' h f'),'Wall sconce')
leg(lambda X,Y:p.raw(f'{X-8:.1f} {Y-3:.1f} 16 6 re f'),'Switch board')
leg(lambda X,Y:(p.raw(f'{X-5:.1f} {Y-5:.1f} 10 10 re S'),p.raw(f'{X-3:.1f} {Y:.1f} m {X+3:.1f} {Y:.1f} l S')),'Socket (6A / 16A / AV)')
leg(lambda X,Y:p.raw(f'0 0 0 rg {X-5:.1f} {Y-4:.1f} 10 8 re f'),'Speaker (L, C, R, 2 rear)')
leg(lambda X,Y:(p.raw('0.5 0.5 0.5 RG [5 3] 0 d'),p.raw(f'{X-9:.1f} {Y:.1f} m {X+9:.1f} {Y:.1f} l S [] 0 d')),'Ceiling item (above)')
y-=6
for t in('Cove LED around the tray, fibre-','optic stars in the raised middle,','LED strip under the riser nosing.','Run the speaker wires and HDMI','in conduit before plastering.'):
    mt(t,y,8); y-=11
# north point
cx,cy=1410,300; p.raw('0 0 0 RG 0 0 0 rg 0.8 w'); p.raw(' '.join([f'{cx+38*math.cos(a/18):.1f} {cy+38*math.sin(a/18):.1f} '+('m' if a==0 else 'l') for a in range(0,114)])+' S')
p.raw(f'{cx-30:.1f} {cy:.1f} m {cx+12:.1f} {cy+9:.1f} l {cx+12:.1f} {cy-9:.1f} l h f'); p.text('N',cx-46,cy-5,14,'HB',BLK,'c',raw=True)
p.text('ROAD / FRONT (WEST)',cx,cy-60,8,'HB',BLK,'c',raw=True); p.raw(f'{cx:.1f} {cy-44:.1f} m {cx:.1f} {cy-30:.1f} l S {cx-5:.1f} {cy-38:.1f} m {cx:.1f} {cy-46:.1f} l {cx+5:.1f} {cy-38:.1f} l S')
# title block
p.raw('0 0 0 RG 0.9 w 148.5 9.6 m 1508.9 9.6 l S')
for x in(560,1000,1240): p.raw(f'0.6 w {x} 9.6 m {x} 118.98 l S')
p.raw('0.6 w 1000 64 m 1508.9 64 l S'); p.raw('0 0 0 RG 0.72 w 147.6 118.98 m 1508.94 118.98 l S 147.6 9 m 1509.12 9 l S')
p.text('HOUSE OF DAKSH BATRA',354,74,30,'TB',BLK,'c',raw=True); p.text('Walkthrough companion drawing',354,46,11,'TR',(.3,.3,.3),'c',raw=True)
p.text('FOURTH FLOOR PLAN, VERSION 3',780,80,20,'TB',BLK,'c',raw=True); p.text('LIVING ROOM FOR 20, HOME THEATRE',780,54,16,'TB',RED,'c',raw=True); p.text('Owner: Deepika Chachi',780,28,11,'TR',BLK,'c',raw=True)
def tb(l,v,x,y): p.text(l,x+10,y,8,'HB',BLUE,'l',raw=True); p.text(v,x+10,y-14,10,'TR',BLK,'l',raw=True)
tb('BASED ON','First floor drawing (Opt-2); floors 1-3 identical',1000,100); tb('DATE',datetime.date.today().strftime('%d/%m/%Y'),1240,100)
tb('SCALE','N.T.S. (dimensions in feet-inches)',1000,46); tb('SHEET','1 of 2',1240,46)
over=p.get()

# ---------------------------------------------------------------- sheet 2: the living room and the theatre, plan + a section through the recliners
W2,H2=1684,1191
S2=26.5; OX,OY=430, 135-16.8*26.5
q=Pen(lambda x,y:(OX+x*S2,OY+y*S2))
# walls round the room (cut), filled grey like the columns on sheet 1
walls=[(-12,-11.62,18.7,35.38),(-12,-11,18.7,19.38),(-12,-11.62,35.38,46.12),(-12,-11.25,46.12,52.13),(-12,-11,35.38,37.38),(-12,-11,50.13,52.13),(-11.25,12.75,51.75,52.13),(12.75,13.13,44.88,52.13),
       (11.38,12.12,18.7,22.37),(11.38,12.12,26.12,35.38),(11.13,13.13,35.38,37.75),(13.13,20.13,37.0,37.38),(20.13,20.87,37.0,45.25),(15.87,20.13,44.88,45.25),(-11,DA,35.38,35.75),(DB,11.13,35.38,35.75)]
q.col(BLK,(.78,.78,.78)); q.w(.9); q.dash()
for a,b,c,e in walls: q.rect(a,b,c,e,fill=True)
# openings: balcony slider in the back wall, toilet door, main door
q.col((1,1,1)); q.rect(-1.28,10.03,51.76,52.12,fill=True,stroke=False); q.col(BLK); q.w(.6)
for y in(51.78,51.94,52.10): q.line(-1.28,y,10.03,y)
q.line(-1.28,51.75,-1.28,52.13); q.line(10.03,51.75,10.03,52.13)
q.col(FURN); q.w(.4); q.line(13.38,45.17,13.38,47.42); q.arc(13.38,45.17,2.25,0,90)
q.w(.6); q.line(11.38,22.37,7.63,22.37); q.w(.4); q.arc(11.38,22.37,3.75,90,180)
# open to the kitchen and the dining room
q.col(GRY); q.w(.6); q.dash((9,3)); q.line(-11.62,19.38,11.38,19.38); q.dash()
q.col(GRY); q.text('TOILET',16.7,47.4,12,'TB',GRY); q.text('BALCONY',.4,54.45,12,'TB',GRY); q.text('STAIRS AND LIFT',16.4,29.0,12,'TB',GRY)
q.text('KITCHEN (OPEN)',-6.0,18.25,12,'TB',GRY); q.text('DINING (OPEN)',6.0,18.25,12,'TB',GRY)
X,Y=q.tf(12.95,24.25); q.text('MAIN DOOR',X,Y,9,'HB',GRY,'c',90,raw=True)
living_half(q)
theatre(q,True)
q.col(BLK); q.w(.6); q.dash()
for x in(DA,DB): q.line(x,35.38,x,35.75)
q.text('LIVING ROOM',-.5,26.2,18,'TB'); q.text("23'-0\" X 16'-0\", 13 SEATS",-.5,25.5,10,'TR')
q.text('FAN',-.5,30.6,7.5,'HB',GRY); q.text('AC',6.9,32.05,7.5,'HB',GRY)
q.text('TWO 4-SEATERS, A 3-SEATER, 2 ARMCHAIRS',-.5,20.55,8,'HB',FURN)
q.text('PANELLED WALL BEHIND THE SOFA',-.5,34.62,7,'HB',FURN); q.text('THEATRE DOOR',9.6,34.6,7.5,'HB',GRY)
q.text('HOME THEATRE',-6.6,47.0,20,'TB'); q.text("24'-4½\" X 16'-0\"",-6.6,46.25,12,'TR')
X,Y=q.tf(X0+.85,SY+1.15); q.text('150" SCREEN (16:9), '+fi(SW)+' X '+fi(SH),X,Y,9,'HB',BLK,'c',90,raw=True)
q.text('PROJECTOR ON CEILING',6.9,SY-1.15,8,'HB')
for x,n,_,_ in ROWS: q.text(f'{n} RECLINERS',x,SY-(n*1.98+(n+1)*.62)/2-.75 if n==4 else PY0-.55,8,'HB',FURN)
for x,t in((PB+.5,'STEP 6½"'),(PC+.45,'STEP 1\'-1"')): X,Y=q.tf(x,47.6); q.text(t,X,Y,7.5,'HB',FURN,'c',90,raw=True)
q.text('SNACK BAR',16.2,41.6,13,'TB'); q.text('DRINKS FRIDGE',19.1,43.75,7,'HB',FURN); q.text('POPCORN',19.15,37.72,6.5,'HB',FURN); q.text('COFFEE',19.25,41.65,6.5,'HB',FURN); q.text('LEDGE + 2 STOOLS',15.6,AY0+.45,7,'HB',FURN)
X,Y=q.tf(12.55,44.0); q.text('4\'-2" WALNUT LEDGE',X,Y,7,'HB',FURN,'c',90,raw=True)
q.text('BLACKOUT CURTAINS',4.2,51.35,7.5,'HB',FURN)
q.text('STAR CEILING (RAISED TRAY 9\'-9")',-6.6,50.55,8.5,'HB',GRY); q.text('LINEAR AC DIFFUSERS',-6.4,41.0,7.5,'HB',GRY)
# section marks
q.col(BLK); q.w(1.6)
for x0_,x1_,tx in((-13.3,-12.3,-12.8),(21.3,22.3,21.8)): q.line(x0_,SY,x1_,SY); q.text('A',tx,SY+.35,11,'HB')
q.w(.6)
# dimensions
dim(q,-11.62,Y1+.38,X1,Y1+.38,1.4,None,11,BLUE); dim(q,-11.62,19.38,11.38,19.38,-2.3,None,11,BLUE)
dim(q,AX0,AY0,AX1,AY0,-1.9,None,11,BLUE); dim(q,-11.62,19.38,-11.62,35.38,-1.25,None,11,BLUE); dim(q,-11.62,Y0,-11.62,Y1,-1.25,None,11,BLUE); dim(q,AX1,AY0,AX1,AY1,1.3,None,11,BLUE)
dim(q,X0+.36,SY-SW/2,X0+.36,SY+SW/2,1.25,fi(SW)+' SCREEN',8,BLUE)
dim(q,DA,35.75,DB,35.75,3.55,'DOOR '+fi(DB-DA),8,BLUE)
# section A-A through the recliners at the screen's centre, looking east: x across, z up
ZX,ZZ=1090,896; SZ_=20.5
r=Pen(lambda x,z:(ZX+(x+11.62)*SZ_,ZZ+z*SZ_))
r.col(BLK,(.78,.78,.78)); r.w(.9)
r.rect(-12,-11.62,-.6,11.0,fill=True); r.rect(12.75,13.13,-.6,11.0,fill=True); r.rect(-12,13.13,-.6,0,fill=True); r.rect(-12,13.13,11.0,11.6,fill=True)
r.col(BLK,(.88,.88,.88)); r.w(.6); r.rect(-11.62,X0,0,9.0,fill=True)
r.col(BLK); r.w(.6); r.line(X0,9.0,X0+1.6,9.0); r.line(X0+1.6,9.0,X0+1.6,9.75); r.line(X0+1.6,9.75,11.15,9.75); r.line(11.15,9.75,11.15,9.0); r.line(11.15,9.0,12.75,9.0)
r.col(FURN); r.rect(PB,X1,0,HB); r.rect(PC,X1,HB,HC); r.col(BLK); r.w(2); r.line(X0+.36,SZ-SH/2,X0+.36,SZ+SH/2); r.w(.6)
r.col(FURN); r.rect(X0+.15,X0+1.4,0,1.82); r.col(BLK); r.rect(X0+.15,X0+.75,0,6.6,fill=True); r.col(FURN)
for x,_,_,z in ROWS:
    r.poly([(x-1.4,z+.3),(x-1.4,z+1.5),(x+.9,z+1.6),(x+1.3,z+3.4),(x+1.05,z+3.5),(x+.7,z+1.95),(x-1.35,z+1.95)],True)
    r.circle(x+.55,z+3.9,.38)
    # eye line to the screen centre
    r.col(LGRY); r.dash((5,3)); r.line(x+.4,z+3.85,X0+.36,SZ); r.dash(); r.col(FURN)
r.col(BLK); r.dash((4,2)); r.rect(6.25,7.55,8.35,8.85); r.line(6.9,8.85,6.9,9.75); r.dash((8,3)); r.col(LGRY); r.line(6.25,8.6,X0+.36,SZ+SH/2-.1); r.line(6.25,8.6,X0+.36,SZ-SH/2+.1); r.dash()
r.col(BLK); r.rect(X1-.6,X1-.12,6.2,7.3,fill=True)
r.text('FALSE CEILING 9\'-0"',-7.6,8.55,7.5,'HB',GRY); r.text('RAISED TRAY 9\'-9" WITH STARS',.9,10.05,7.5,'HB',GRY)
r.text('SLAB 11\'-0"',.9,11.85,7.5,'HB',GRY); r.text('PROJECTOR',6.9,8.0,7.5,'HB')
X,Y=r.tf(X0+.7,SZ); r.text('SCREEN '+fi(SZ-SH/2)+' TO '+fi(SZ+SH/2)+' AFF',X+12,Y,7.5,'HB',BLK,'c',90,raw=True)
dim(r,-12.0,0,-12.0,SZ-SH/2,-.55,fi(SZ-SH/2),8,BLUE); dim(r,-12.0,SZ-SH/2,-12.0,SZ+SH/2,-.55,fi(SH),8,BLUE); dim(r,X1,0,X1,9.0,1.0,"9'-0\"",8,BLUE)
for k,(x,_,_,z) in enumerate(ROWS): dim(r,X0+.36,-1.25-.7*k,x+.45,-1.25-.7*k,0,f'ROW {k+1} EYES TO SCREEN '+fi(x+.45-X0-.36),7.5,BLUE)
r.text('SECTION A-A (THROUGH THE RECLINERS, LOOKING EAST)',.75,-4.0,13,'TB')
# notes, seats and title on sheet 2
nx,ny=1080,770
def nt(t,y,size=9,font='H',c=BLK): q.text(t,nx,y,size,font,c,'l',raw=True)
nt('LIVING ROOM FOR 20 AND HOME THEATRE: NOTES',ny,12,'HB'); yy=ny-18
for t in('1. Living room 23\'-0" x 16\'-0", open to the kitchen and to the dining where Bedroom-1 was (sheet 1):',
         '    two 4-seaters face each other over two coffee tables, a 3-seater and 2 armchairs; 23 seats with the table.',
         '2. The wall to the theatre stays. Its door moves 10\'-6" to the corner by the main door, clear of the back sofa;',
         '    a panelled wall with LED strips sits behind the sofa where the door was.',
         '3. Theatre: 11 power recliners, 4 on the floor, 4 on a 6½" step, 3 on a second step (1\'-1" up);',
         '    each step carpeted, with a lit nosing.',
         '4. Screen: 150" 16:9 on the outer (north) wall, bottom '+fi(SZ-SH/2)+' above the floor; projector on the ceiling.',
         '5. Sound: 2 tower speakers, a centre speaker on the console, 2 rear speakers on the back wall.',
         '6. Theatre walls: dark fabric panels with posters and sconces on both long walls, walnut slats behind the',
         '    screen and the back row. Ceiling: 9\'-0" border with a warm cove, raised 9\'-9" middle with fibre-optic stars.',
         '7. Snack bar in the old dressing room: counter, drinks fridge, popcorn and coffee machines, a ledge.',
         '8. No store or washing area on this floor. Their walls, the store door and the wall between Bedroom-2 and',
         '    Dress are removed: get them checked first. A new wall shuts the old washing area off from the balcony.',
         '9. Heights not on the architect\'s drawing are assumptions; confirm on site.'):
    nt(t,yy,8.0); yy-=12.5
yy-=14; nt('SEATS ON THE 4TH FLOOR',yy,12,'HB'); yy-=18
for a,b in(('Living room: two 4-seaters, a 3-seater, 2 armchairs','13'),('Dining table','10'),('Living room and dining together','23'),
           ('Home theatre recliners','11'),('Breakfast bar stools','3'),('Snack bar stools','2')):
    bold=a.endswith('together'); nt(a,yy,9,'HB' if bold else 'H'); q.text(b,nx+430,yy,9,'HB' if bold else 'H',BLK,'r',raw=True); yy-=13
q.raw('0 0 0 RG 0.9 w 40 30 1604 1131 re S 40 120 m 1644 120 l S 600 30 m 600 120 l S 1200 30 m 1200 120 l S')
q.text('HOUSE OF DAKSH BATRA',320,82,26,'TB',BLK,'c',raw=True); q.text('Walkthrough companion drawing',320,52,11,'TR',(.3,.3,.3),'c',raw=True)
q.text('LIVING ROOM AND HOME THEATRE, 4TH FLOOR',900,82,20,'TB',BLK,'c',raw=True); q.text('Plan and section, version 3. Owner: Deepika Chachi',900,54,11,'TR',BLK,'c',raw=True)
q.text('SCALE  N.T.S.',1420,86,10,'HB',BLUE,'c',raw=True); q.text('DATE  '+datetime.date.today().strftime('%d/%m/%Y'),1420,66,10,'HB',BLUE,'c',raw=True); q.text('SHEET 2 of 2',1420,46,10,'HB',BLUE,'c',raw=True)
sheet2=q.get()+r.get()

# ---------------------------------------------------------------- write the PDF
fonts=''.join(f'/{k} << /Type /Font /Subtype /Type1 /BaseFont /{v} /Encoding /WinAnsiEncoding >> ' for k,v in FONTS.items())
objs=[]
def add(b): objs.append(b); return len(objs)
c1=zlib.compress(orig,9); o1=add(b'<< /Length %d /Filter /FlateDecode >>\nstream\n'%len(c1)+c1+b'\nendstream')
c2=zlib.compress(over.encode('latin1'),9); o2=add(b'<< /Length %d /Filter /FlateDecode >>\nstream\n'%len(c2)+c2+b'\nendstream')
c3=zlib.compress(sheet2.encode('latin1'),9); o3=add(b'<< /Length %d /Filter /FlateDecode >>\nstream\n'%len(c3)+c3+b'\nendstream')
pages=len(objs)+3
p1=add(f'<< /Type /Page /Parent {pages} 0 R /MediaBox [0 0 1684 2384] /Contents [{o1} 0 R {o2} 0 R] /Resources << /ProcSet [/PDF /Text] /Font << {fonts}>> >> >>'.encode())
p2=add(f'<< /Type /Page /Parent {pages} 0 R /MediaBox [0 0 {W2} {H2}] /Contents [{o3} 0 R] /Resources << /ProcSet [/PDF /Text] /Font << {fonts}>> >> >>'.encode())
assert len(objs)+1==pages
add(f'<< /Type /Pages /Kids [{p1} 0 R {p2} 0 R] /Count 2 >>'.encode()); cat=add(f'<< /Type /Catalog /Pages {pages} 0 R >>'.encode())
info=add(b'<< /Title (House Of Daksh Batra - 4th Floor Plan, Living Room for 20 and Home Theatre (version 3)) /Creator (Home Tour walkthrough) >>')
out=b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n'; offs=[]
for i,b in enumerate(objs): offs.append(len(out)); out+=f'{i+1} 0 obj\n'.encode()+b+b'\nendobj\n'
x=len(out); out+=f'xref\n0 {len(objs)+1}\n0000000000 65535 f \n'.encode()+b''.join(f'{o:010d} 00000 n \n'.encode() for o in offs)
out+=f'trailer\n<< /Size {len(objs)+1} /Root {cat} 0 R /Info {info} 0 R >>\nstartxref\n{x}\n%%EOF\n'.encode()
open(OUT,'wb').write(out); print(OUT,len(out)//1024,'KB')
