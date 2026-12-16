# ================= 4th floor, version 3: a living room for 20 or more, the theatre walled off as before. Feet, same axes as the floor model.
# 13 seats round two coffee tables in the living room; the dining table for 10 moves into the lounge, beside the kitchen's breakfast bar.
# The theatre itself (recliners, steps, screen, snack bar) is theatre.py, run from tmodel.py.
UD=2.85                                                                                      # sofa depth

# ---- living room: two 4-seat sofas facing each other over two coffee tables, a 3-seater at the kitchen end, two armchairs at the door end
ROOM[0]='living'
box('rug',-9.6,8.6,21.6,34.9,0,.06,'rug',.02)
sofa(-.5,23.625,180,10.0,UD,4,cus=((-4.0,'green',1.4,-6),(-1.4,'grey',1.25,5),(1.4,'rust',1.3,-5),(4.0,'green',1.4,7)))
sofa(-.5,32.875,0,10.0,UD,4,cus=((-4.0,'green',1.4,6),(-1.4,'rust',1.3,-5),(1.4,'grey',1.25,5),(4.0,'green',1.4,-7)))
sofa(-7.425,28.25,90,7.0,UD,3,cus=((-2.9,'navy',1.35,7),(2.9,'navy',1.35,-7)))
chair(6.6,26.35,R(90),'rust'); chair(6.6,30.15,R(90),'rust')
lathe('dtb',7.15,28.25,[(.42,0),(.45,.06),(.4,1.55),(.45,1.6)],'walnutd',32); vase(7.15,28.25,1.6,.4,.13,72,.25,14)
for cx in(-2.8,1.8):
    box('cft',cx-1.8,cx+1.8,26.9,29.6,1.2,1.35,'marble',.04,5); box('cfb',cx-1.45,cx+1.45,27.3,29.2,.06,1.2,'walnutd',.03)
vase(-3.6,28.1,1.35,.45,.24,73,.42,26,'green'); box('bk',-2.3,-1.4,27.7,28.4,1.35,1.43,'paper',.01); box('bk',-2.25,-1.5,27.75,28.35,1.43,1.5,'rust',.01)
lathe('bw',2.6,28.5,[(.06,1.35),(.22,1.45),(.26,1.6)],'ceramic'); box('bk',.6,1.5,27.8,28.6,1.35,1.43,'paper',.01); lathe('cdl',1.1,28.9,[(.12,1.35),(.1,1.45),(.03,1.5),(.03,1.9)],'brass',20)
for x,y in((-7.4,23.6),(-7.4,32.9)):
    box('ct',x-.75,x+.75,y-.75,y+.75,1.6,1.7,'marble',.02); lathe('ctb',x,y,[(.5,0),(.45,.08),(.12,.12),(.12,1.6)],'brass'); lathe('lb',x,y,[(.28,1.7),(.3,1.75),(.08,1.85),(.06,2.6)],'brass'); lathe('lsh',x,y,[(.5,2.5),(.38,3.4)],'shade',40); light('POINT',(x,y,2.95),7,size=.3)
potplant(10.6,20.4,4.2,3)

# ---- dining for 10 in the lounge, beside the breakfast bar: the living room's table, chairs, settings and chandelier, moved
ROOM[0]='bed1'
_l=open(MD+'/living.py').read(); _l=_l[_l.index('# --- dining'):]
assert _l.count('dx,dy=-7.11,27.07')==1 and _l.count('dy-5.6,dy+4.4')==1
exec(compile(_l.replace('dx,dy=-7.11,27.07','dx,dy=8.6,9.25').replace('dy-5.6,dy+4.4','dy-5.3,dy+5.3'),'living.py','exec'))
chandelier(8.6,9.25,7.2,1.35,e=70)
