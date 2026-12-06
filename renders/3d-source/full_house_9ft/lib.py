import bpy, math, random, sys, os
from mathutils import Vector, Matrix, noise
F=0.3048; random.seed(4)
ROOM=['shell']; TAGS={}
CUR=[None]; INS=[0]; MV={}
def tag(ob):
    TAGS.setdefault(ROOM[0],[]).append(ob); ob['room']=ROOM[0]
    if CUR[0]: ob['mv']=CUR[0]
    if INS[0]: ob['ins']=1
    return ob
class mv:
    '''with mv('hinge',pivot=(x,y),ang=deg,label='Door',kind='door'): parts built in CLOSED position (world feet)'''
    n=0
    def __init__(s,t,label,kind='cab',**k): mv.n+=1; s.id='m%d'%mv.n; MV[s.id]=dict(t=t,label=label,kind=kind,room=ROOM[0],**k)
    def __enter__(s): s.o=(CUR[0],INS[0]); CUR[0]=s.id; INS[0]=0; return s.id
    def __exit__(s,*a): CUR[0],INS[0]=s.o
class ins:
    def __enter__(s): s.o=INS[0]; INS[0]=1
    def __exit__(s,*a): INS[0]=s.o
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; col=sc.collection
# ---------- materials ----------
def mat(name,color=(.8,.8,.8),rough=.6,metal=0,emit=None,es=0,trans=0,sheen=0,build=None,bump=0,bscale=200,coat=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
    def s(k,v):
        if k in b.inputs: b.inputs[k].default_value=v
    s('Base Color',(*color,1)); s('Roughness',rough); s('Metallic',metal); s('Transmission Weight',trans); s('Sheen Weight',sheen); s('Coat Weight',coat)
    if emit: s('Emission Color',(*emit,1)); s('Emission Strength',es)
    tc=nt.nodes.new('ShaderNodeTexCoord')
    if bump:
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=bscale; n.inputs['Detail'].default_value=4
        nt.links.new(tc.outputs['Object'],n.inputs['Vector'])
        bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.004
        nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    if build: build(nt,b,tc)
    return m
def ramp(nt,fac,stops):
    r=nt.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements
    while len(e)<len(stops): e.new(.5)
    for el,(p,c) in zip(e,stops): el.position=p; el.color=(*c,1)
    nt.links.new(fac,r.inputs[0]); return r
def b_floor(nt,b,tc):
    mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,math.pi/2); nt.links.new(tc.outputs['Object'],mp.inputs[0])
    br=nt.nodes.new('ShaderNodeTexBrick'); nt.links.new(mp.outputs[0],br.inputs['Vector'])
    for k,v in dict(Scale=1.0).items(): br.inputs[k].default_value=v
    br.inputs['Brick Width'].default_value=1.5; br.inputs['Row Height'].default_value=.19; br.inputs['Mortar Size'].default_value=.0015
    br.inputs['Color1'].default_value=(.20,.115,.062,1); br.inputs['Color2'].default_value=(.285,.17,.095,1); br.inputs['Mortar'].default_value=(.06,.03,.015,1)
    m2=nt.nodes.new('ShaderNodeMapping'); m2.inputs['Scale'].default_value=(22,1.2,1); nt.links.new(tc.outputs['Object'],m2.inputs[0])
    n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.2; n.inputs['Detail'].default_value=8; n.inputs['Distortion'].default_value=.6; nt.links.new(m2.outputs[0],n.inputs['Vector'])
    r=ramp(nt,n.outputs[0],[(.3,(.55,.5,.45)),(.7,(1.25,1.2,1.12))])
    mx=nt.nodes.new('ShaderNodeVectorMath'); mx.operation='MULTIPLY'; nt.links.new(br.outputs['Color'],mx.inputs[0]); nt.links.new(r.outputs[0],mx.inputs[1]); nt.links.new(mx.outputs[0],b.inputs['Base Color'])
def b_art(nt,b,tc):
    def N(sc,d,r,dist):
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=d; n.inputs['Roughness'].default_value=r; n.inputs['Distortion'].default_value=dist; nt.links.new(tc.outputs['Object'],n.inputs['Vector']); return n.outputs[0]
    def M2(op,a,c):
        m=nt.nodes.new('ShaderNodeMath'); m.operation=op; nt.links.new(a,m.inputs[0])
        if isinstance(c,(int,float)): m.inputs[1].default_value=c
        else: nt.links.new(c,m.inputs[1])
        return m.outputs[0]
    base=ramp(nt,N(1.5,14,.72,.3),[(.32,(.27,.19,.125)),(.45,(.43,.33,.235)),(.56,(.55,.45,.34)),(.7,(.60,.51,.405))])
    patch=ramp(nt,N(1.9,3,.5,.2),[(.48,(0,0,0)),(.60,(1,1,1))]); fine=ramp(nt,N(15,10,.8,.9),[(.47,(0,0,0)),(.56,(1,1,1))])
    f=M2('MULTIPLY',M2('MULTIPLY',patch.outputs[0],fine.outputs[0]),.85)
    mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; nt.links.new(f,mx.inputs[0]); c=[k for k in mx.inputs if k.type=='RGBA']; nt.links.new(base.outputs[0],c[0]); c[1].default_value=(.20,.095,.035,1)
    nt.links.new([k for k in mx.outputs if k.type=='RGBA'][0],b.inputs['Base Color'])
def b_marble(c1,c2,c3):
    def f(nt,b,tc):
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.6; n.inputs['Detail'].default_value=10; n.inputs['Distortion'].default_value=2.2; nt.links.new(tc.outputs['Object'],n.inputs['Vector'])
        r=ramp(nt,n.outputs[0],[(.3,c1),(.485,c2),(.5,c3),(.515,c2),(.75,c1)]); nt.links.new(r.outputs[0],b.inputs['Base Color'])
    return f
def b_wood(a,c):
    def f(nt,b,tc):
        mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(14,14,1); nt.links.new(tc.outputs['Object'],mp.inputs[0])
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2; n.inputs['Detail'].default_value=8; n.inputs['Distortion'].default_value=.5; nt.links.new(mp.outputs[0],n.inputs['Vector'])
        r=ramp(nt,n.outputs[0],[(.3,a),(.7,c)]); nt.links.new(r.outputs[0],b.inputs['Base Color'])
    return f
def b_rug(nt,b,tc):
    mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(3,14,1); nt.links.new(tc.outputs['Object'],mp.inputs[0])
    n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=3; n.inputs['Detail'].default_value=9; n.inputs['Roughness'].default_value=.75; nt.links.new(mp.outputs[0],n.inputs['Vector'])
    r=ramp(nt,n.outputs[0],[(.35,(.42,.34,.26)),(.5,(.62,.54,.45)),(.65,(.72,.65,.56))]); nt.links.new(r.outputs[0],b.inputs['Base Color'])
WARM=(1,.62,.30)
M=dict(
 floor=mat('floor',rough=.32,build=b_floor,coat=.15),
 wall=mat('wall',(.60,.49,.375),.85), ceil=mat('ceil',(.80,.74,.66),.9),
 panel=mat('panel',(.43,.32,.215),.85,sheen=.2,bump=.6,bscale=260), art=mat('art',rough=.8,build=b_art),
 ward=mat('ward',(.50,.40,.295),.5), brass=mat('brass',(.75,.50,.22),.28,1), black=mat('black',(.012,.012,.013),.4,.3),
 door=mat('door',(.05,.046,.043),.5), fab=mat('fab',(.34,.265,.195),.95,sheen=.4,bump=.5,bscale=420), bouc=mat('bouc',(.72,.62,.50),1,sheen=.3,bump=1,bscale=170),
 linen=mat('linen',(.62,.53,.43),.95,sheen=.2,bump=.25,bscale=500), grey=mat('grey',(.27,.225,.185),.95,sheen=.3,bump=.4,bscale=400), rust=mat('rust',(.33,.135,.045),.95,sheen=.4,bump=.5,bscale=350),
 wood=mat('wood',rough=.45,build=b_wood((.10,.04,.018),(.22,.10,.045))), walnut=mat('walnut',rough=.45,build=b_wood((.14,.07,.035),(.27,.15,.075))),
 lac=mat('lac',(.66,.57,.465),.3), marble=mat('marble',rough=.15,build=b_marble((.72,.66,.58),(.66,.58,.48),(.36,.26,.18))), rmarble=mat('rmarble',rough=.18,build=b_marble((.115,.062,.042),(.14,.078,.054),(.26,.17,.115))),
 led=mat('led',emit=WARM,es=7), cove=mat('cove',emit=WARM,es=15), spot=mat('spot',emit=(1,.78,.52),es=25), tv=mat('tv',(.006,.006,.007),.12),
 rug=mat('rug',rough=1,build=b_rug,bump=.9,bscale=260), curt=mat('curt',(.42,.33,.25),.95,sheen=.3,bump=.2,bscale=600), tile=mat('tile',(.5,.45,.39),.5),
 leaf=mat('leaf',(.10,.17,.035),.6), leaf2=mat('leaf2',(.22,.22,.05),.6), petal=mat('petal',(.78,.62,.48),.9), ceramic=mat('ceramic',(.62,.54,.44),.6), crystal=mat('crystal',(1,.95,.88),.05,trans=1), mirror=mat('mirror',(.8,.8,.8),.02,1), paper=mat('paper',(.55,.45,.35),.8), ext=mat('ext',(.62,.57,.5),.9))
g=bpy.data.materials.new('glass'); g.use_nodes=True; nt=g.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); t=nt.nodes.new('ShaderNodeBsdfTransparent'); gl=nt.nodes.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.01; mx=nt.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.06; nt.links.new(t.outputs[0],mx.inputs[1]); nt.links.new(gl.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0]); M['glass']=g
g=bpy.data.materials.new('sheer'); g.use_nodes=True; nt=g.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); t=nt.nodes.new('ShaderNodeBsdfTransparent'); tl=nt.nodes.new('ShaderNodeBsdfTranslucent'); tl.inputs[0].default_value=(.9,.84,.75,1); mx=nt.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.6; nt.links.new(t.outputs[0],mx.inputs[1]); nt.links.new(tl.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0]); M['sheer']=g
# ---------- geometry helpers (feet) ----------
def mesh(name,v,f,m,smooth=False):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(c*F for c in p) for p in v],[],f); me.update(); ob=bpy.data.objects.new(name,me); col.objects.link(ob); tag(ob); me.materials.append(M[m])
    if smooth: me.shade_smooth()
    return ob
EDGE={'kd','ud','dh','kc','ri','tr','st','stt','wdm','wdh','frh','hd','lfr','cop','vn','cbs','cbh','lft','stop','uf'}
def box(name,x0,x1,y0,y1,z0,z1,m,bev=0,seg=3):
    cx,cy,cz=(x0+x1)/2,(y0+y1)/2,(z0+z1)/2; a,b,c=abs(x1-x0)/2,abs(y1-y0)/2,abs(z1-z0)/2
    v=[(sx*a,sy*b,sz*c) for sx in(-1,1) for sy in(-1,1) for sz in(-1,1)]
    ob=mesh(name,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m); ob.location=(cx*F,cy*F,cz*F)
    if not bev and name in EDGE and min(a,b,c)>.018: bev=.008
    if bev: 
        md=ob.modifiers.new('b','BEVEL'); md.width=bev*F; md.segments=seg; md.limit_method='NONE'
        if bev>.04: ob.data.shade_smooth()
    return ob
def lathe(name,x,y,prof,m,n=40):
    v=[];f=[]; n=max(n,28); prof=[(prof[0][0]*.96,prof[0][1])]+list(prof)+[(prof[-1][0]*.96,prof[-1][1])]
    for r,z in prof:
        for i in range(n): a=2*math.pi*i/n; v.append((r*math.cos(a),r*math.sin(a),z))
    for j in range(len(prof)-1):
        for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    f.append(tuple(range(n))[::-1]); f.append(tuple((len(prof)-1)*n+i for i in range(n)))
    ob=mesh(name,v,f,m,True); ob.location=(x*F,y*F,0); return ob
def rod(a,b,r,m,n=10,name='rod'):
    n=max(n,12)
    a,b=Vector(a),Vector(b); d=b-a; L=d.length; v=[];f=[]
    for k in(0,L):
        for i in range(n): t=2*math.pi*i/n; v.append((r*math.cos(t),r*math.sin(t),k))
    for i in range(n): f.append((i,(i+1)%n,n+(i+1)%n,n+i))
    f+= [tuple(range(n))[::-1],tuple(range(n,2*n))]
    ob=mesh(name,v,f,m,True); ob.rotation_mode='QUATERNION'; ob.rotation_quaternion=d.to_track_quat('Z','Y'); ob.location=a*F; return ob
def pillow(name,w,h,t,m,loc,rot,n=28):
    v=[];f=[]
    for s in(1,-1):
        for i in range(n+1):
            for j in range(n+1):
                u=2*i/n-1; q=2*j/n-1
                z=s*t/2*((1-abs(u)**2.6)*(1-abs(q)**2.6))**.5
                x=w/2*u*(1-.07*(1-q*q)*u*u); y=h/2*q*(1-.07*(1-u*u)*q*q)
                z+=.05*noise.noise(Vector((u*2.2+loc[0],q*2.2+loc[1],s)))*(1-u*u)*(1-q*q)
                v.append((x,y,z))
    N=(n+1)**2
    for s in(0,1):
        for i in range(n):
            for j in range(n):
                a=s*N+i*(n+1)+j; q=(a,a+n+1,a+n+2,a+1); f.append(q if s==0 else q[::-1])
    ob=mesh(name,v,f,m,True); ob.rotation_euler=rot; ob.location=Vector(loc)*F
    ob.modifiers.new('w','WELD').merge_threshold=.002; return ob
def curtain(name,x0,x1,y,z0,z1,m,amp,wl):
    n=int((x1-x0)*40); v=[];f=[]
    for i in range(n+1):
        x=x0+(x1-x0)*i/n
        for k in range(9):
            t=k/8; ph=2*math.pi*(x/wl)+.5*noise.noise(Vector((x*1.3,t*1.2,1)))
            v.append((x+.04*math.sin(ph*.5),y+amp*(.75+.25*(1-t))*math.sin(ph)+.04*noise.noise(Vector((x*3,t*2,0))),z0+(z1-z0)*t))
    for i in range(n):
        for k in range(8): a=i*9+k; f.append((a,a+9,a+10,a+1))
    return mesh(name,v,f,m,True)
def light(kind,loc,e,color=(1,.80,.58),size=.1,rot=None,**k):
    l=bpy.data.lights.new('l',kind); l.energy=e; l.color=color
    if kind=='AREA': l.size=size*F
    elif kind in('POINT','SPOT'): l.shadow_soft_size=size*F
    for a,b in k.items(): setattr(l,a,b)
    ob=bpy.data.objects.new('l',l); col.objects.link(ob); tag(ob); ob.visible_glossy=(kind!='POINT'); ob.visible_camera=False; ob.location=Vector(loc)*F
    if rot: ob.rotation_euler=rot
    return ob

M.update(
 onyx=mat('onyx',rough=.09,build=b_marble((.62,.54,.44),(.56,.47,.37),(.46,.37,.275)),coat=.2),
 tbeige=mat('tbeige',rough=.22,build=b_marble((.60,.53,.43),(.55,.475,.375),(.44,.36,.27))),
 whitem=mat('whitem',rough=.12,build=b_marble((.74,.71,.66),(.66,.62,.56),(.27,.22,.18))),
 blackm=mat('blackm',rough=.12,build=b_marble((.018,.016,.015),(.03,.027,.025),(.36,.34,.31))),
 blush=mat('blush',(.44,.235,.195),.95,sheen=.5,bump=.5,bscale=420), clay=mat('clay',(.31,.15,.08),.95,sheen=.4,bump=.5,bscale=380),
 cab=mat('cab',(.43,.36,.28),.42), chrome=mat('chrome',(.8,.8,.8),.08,1), white=mat('white',(.8,.79,.77),.12), steel=mat('steel',(.5,.5,.5),.3,1),
 green=mat('green',(.075,.13,.07),.95,sheen=.4,bump=.5,bscale=380), red=mat('red',(.30,.06,.028),.9,sheen=.4,bump=.5,bscale=380), dgrey=mat('dgrey',(.07,.07,.075),.5),
 plant=mat('plant',(.045,.11,.025),.5), amber=mat('amber',(.8,.42,.16),.15,.3,emit=(1,.55,.2),es=1.2), bulb=mat('bulb',emit=(1,.75,.45),es=18), screen=mat('screen',(.01,.01,.012),.1),
 navy=mat('navy',(.05,.06,.10),.6), card=mat('card',(.36,.25,.15),.9), wick=mat('wick',(.40,.29,.17),.9,bump=1,bscale=90), cgl=mat('cgl',(.9,.85,.78),.06,trans=.7,emit=(1,.8,.55),es=.5), leafp=mat('leafp',(.28,.30,.10),.7))
M['crystal']=M['cgl']
def gmat(n,tint,fac,rough=.02):
    g=bpy.data.materials.new(n); g.use_nodes=True; nt=g.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); t=nt.nodes.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(*tint,1); gl=nt.nodes.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=rough; mx=nt.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value=fac; nt.links.new(t.outputs[0],mx.inputs[1]); nt.links.new(gl.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0]); M[n]=g
gmat('smoke',(.50,.40,.31),.08); gmat('frost',(.85,.88,.88),.25,.4)

M.update(walnutd=mat('walnutd',rough=.3,build=b_wood((.035,.018,.01),(.09,.045,.024))),shade=mat('shade',(.8,.66,.48),.9,emit=(1,.65,.35),es=1.6),dfab=mat('dfab',(.50,.45,.40),.95,sheen=.4,bump=.5,bscale=420),glass2=mat('glass2',(1,1,1),.02,trans=1))

def b_tw(c1,c2,c3,sc_=1.1):
    def f(nt,b,tc):
        ge=nt.nodes.new('ShaderNodeNewGeometry'); ml=nt.nodes.new('ShaderNodeMath'); ml.operation='MULTIPLY'; ml.inputs[1].default_value=37; nt.links.new(ge.outputs['Random Per Island'],ml.inputs[0])
        ad=nt.nodes.new('ShaderNodeVectorMath'); ad.operation='ADD'; nt.links.new(ge.outputs['Position'],ad.inputs[0]); nt.links.new(ml.outputs[0],ad.inputs[1])
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc_; n.inputs['Detail'].default_value=9; n.inputs['Distortion'].default_value=2; nt.links.new(ad.outputs[0],n.inputs['Vector'])
        r=ramp(nt,n.outputs[0],[(.3,c1),(.47,c2),(.5,c3),(.53,c2),(.75,c1)]); nt.links.new(r.outputs[0],b.inputs['Base Color'])
    return f
def b_woodx(a,c,s):
    def f(nt,b,tc):
        mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=s; nt.links.new(tc.outputs['Object'],mp.inputs[0])
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2; n.inputs['Detail'].default_value=8; n.inputs['Distortion'].default_value=.5; nt.links.new(mp.outputs[0],n.inputs['Vector'])
        r=ramp(nt,n.outputs[0],[(.3,a),(.7,c)]); nt.links.new(r.outputs[0],b.inputs['Base Color'])
    return f
def b_abs(c1,c2,c3,sc_):
    def f(nt,b,tc):
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc_; n.inputs['Detail'].default_value=5; n.inputs['Distortion'].default_value=1.4; 
        oi=nt.nodes.new('ShaderNodeObjectInfo'); ad=nt.nodes.new('ShaderNodeVectorMath'); ad.operation='ADD'; nt.links.new(tc.outputs['Object'],ad.inputs[0]); nt.links.new(oi.outputs['Location'],ad.inputs[1]); nt.links.new(ad.outputs[0],n.inputs['Vector'])
        r=ramp(nt,n.outputs[0],[(.40,c1),(.47,c1),(.49,c2),(.56,c2),(.58,c3)]); nt.links.new(r.outputs[0],b.inputs['Base Color'])
    return f
M.update(tw=mat('tw',rough=.16,build=b_tw((.62,.555,.46),(.575,.50,.405),(.46,.38,.29))), leaft=mat('leaft',(.50,.40,.29),.25), wgrey=mat('wgrey',rough=.3,build=b_tw((.60,.57,.52),(.56,.53,.48),(.50,.46,.41),.8)),
 walnuty=mat('walnuty',rough=.28,build=b_woodx((.05,.024,.013),(.13,.065,.033),(14,1,14))), walnutx=mat('walnutx',rough=.4,build=b_woodx((.14,.07,.035),(.27,.15,.075),(1,14,14))),
 artbw=mat('artbw',rough=.7,build=b_abs((.80,.76,.69),(.045,.04,.036),(.62,.54,.44),1.6)), artbl=mat('artbl',rough=.7,build=b_abs((.74,.66,.56),(.45,.24,.18),(.30,.17,.11),1.3)), wpap=mat('wpap',(.68,.585,.47),.9), twig=mat('twig',(.24,.13,.07),.8), bloss=mat('bloss',(.72,.45,.36),.9),
 ivory=mat('ivory',(.74,.66,.55),.95,sheen=.3,bump=.5,bscale=380), soil=mat('soil',(.05,.03,.02),1), cotton=mat('cotton',(.78,.75,.70),.95,bump=.4,bscale=300))
gmat('smokel',(.80,.73,.65),.07)

M.update(lawn=mat('lawn',(.13,.17,.055),.95,bump=.5,bscale=8),road=mat('road',(.17,.155,.14),.9),bglass=mat('bglass',(.05,.07,.09),.08),bcream=mat('bcream',(.62,.53,.41),.9),bterra=mat('bterra',(.43,.25,.16),.9),bwhite=mat('bwhite',(.70,.68,.64),.9),cap=mat('cap',(.16,.14,.125),.8),plate=mat('plate',(.93,.90,.85),.9,emit=(1,.96,.9),es=.35),ink=mat('ink',(.03,.025,.02),.9),base=mat('base',(.72,.67,.60),.95))

M['walnutyl']=mat('walnutyl',rough=.35,build=b_woodx((.14,.07,.035),(.27,.15,.075),(14,1,14))); M['pave']=mat('pave',rough=.6,build=b_tw((.42,.38,.33),(.38,.34,.30),(.33,.29,.25),.8)); M['hedge']=mat('hedge',(.06,.12,.03),.7)

M['lpanel']=mat('lpanel',(.56,.455,.345),.8,sheen=.2,bump=.5,bscale=260)
