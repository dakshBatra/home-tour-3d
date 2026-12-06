exec(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/sgeo.py').read())
DAY={}; V={}; WB={}
import pickle
SL,SV=int(A[1]),int(A[2]); LAY=A[3].split(',') if len(A)>3 else ['lamp','sky','west','east']
pickle.dump(dict(FIN=FIN,PAL=PAL,MATS=MATS,ROOMS=ROOMS,RECT=RECT,MV=MV,MIR=MIR,V=V,WB=WB,RES=RES,RS=RS),open(OUT+'/geo.pkl','wb'))
pickle.dump([(c['r'],c['mv'],c['ins'],c['rm']) for c in LMF],open(OUT+'/charts.pkl','wb'))
white=bpy.data.materials.new('bk'); white.use_nodes=True; nt=white.node_tree; pb=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); pb.inputs['Base Color'].default_value=(.5,.5,.5,1); pb.inputs['Roughness'].default_value=1; pb.inputs['Specular IOR Level'].default_value=0
im=bpy.data.images.new('lm',RES,RES,float_buffer=True,alpha=True); tn=nt.nodes.new('ShaderNodeTexImage'); tn.image=im; nt.nodes.active=tn; tn.select=True
def target(kind,insf):
    P=[];N=[];U=[];I=[];k=0; ref=[]
    for kk,g in FIN.items():
        if kk[1]!=kind: continue
        s=g['ins'].astype(bool)==insf
        if not s.any(): continue
        mp=-np.ones(len(s),'i8'); mp[s]=np.arange(s.sum())+k; t=g['idx'][s[g['idx'][:,0]]]
        P.append(g['tp'][s]);N.append(g['nrm'][s]);U.append(g['uv'][s]);I.append(mp[t]);ref.append((kk,np.nonzero(s)[0],k)); k+=s.sum()
    P,N,U,I=map(np.concatenate,(P,N,U,I)); me=bpy.data.meshes.new('T'); me.vertices.add(len(P)); me.vertices.foreach_set('co',(P*F).astype('f4').ravel()); me.loops.add(len(I)*3); me.loops.foreach_set('vertex_index',I.astype('i4').ravel()); me.polygons.add(len(I)); me.polygons.foreach_set('loop_start',np.arange(0,len(I)*3,3,dtype='i4')); me.update()
    uv=me.uv_layers.new(name='u'); uv.data.foreach_set('uv',U[I.ravel()].astype('f4').ravel()); me.shade_smooth(); me.normals_split_custom_set_from_vertices(N.tolist())
    if kind!='lm': a=me.color_attributes.new('c','FLOAT_COLOR','POINT'); me.color_attributes.active_color=a
    ob=bpy.data.objects.new('T_%s%d'%(kind,insf),me); col.objects.link(ob); me.materials.append(white)
    for q in('visible_camera','visible_diffuse','visible_glossy','visible_transmission','visible_shadow','visible_volume_scatter'): setattr(ob,q,False)
    ob['ref']=1; return ob,ref,len(P)
TG={(k,i):target(k,i) for k,i in(('lm',False),('vc',False),('vd',False),('vc',True))}
print('targets',{k:v[2] for k,v in TG.items()})
LIGHTS=[o for t,obs in TAGS.items() if t not in('sun','day') for o in obs if o.type=='LIGHT']
ESM=[(next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),PAL[m.name]['es']) for m in M.values() if PAL[m.name] and PAL[m.name]['es']>0]
ALL=[o for t,obs in TAGS.items() if t not in('sun','day','stairs_cp','stairs_cap') for o in obs if o.type=='MESH']
for o in TAGS['stairs_cp']+TAGS['stairs_cap']: o.hide_render=True
bk=sc.render.bake; bk.use_pass_color=False; bk.margin=6; bk.use_clear=True; bk.use_selected_to_active=False
try: bk.margin_type='EXTEND'
except Exception: pass
cy.use_adaptive_sampling=False; cy.use_denoising=False; cy.sample_clamp_indirect=4; cy.max_bounces=8
def run(layer):
    lamp=layer=='lamp'
    for l in LIGHTS: l.hide_render=not lamp
    for b,e_ in ESM: b.inputs['Emission Strength'].default_value=e_ if lamp else 0
    sc.world=WORLD if layer=='sky' else None
    for ls in DAY.values():
        for l in ls: l.hide_render=layer!='sky'
    sun.hide_render=layer not in('west','east'); d=Vector((-.38,1,-.46)) if layer!='east' else Vector((-.30,-1,-.42)); sun.rotation_quaternion=d.to_track_quat('-Z','Y')
    bk.use_pass_indirect=True; bk.use_pass_direct=layer in('lamp','sky')
    for (kind,insf),(ob,ref,n) in TG.items():
        for o in ALL: o.hide_render=(bool(o.get('ins'))) if not insf else (bool(o.get('mv')) and MV[o['mv']]['kind'] in('cab',) and not o.get('ins'))
        for q in TG.values(): q[0].hide_render=q[0] is not ob
        bpy.ops.object.select_all(action='DESELECT'); ob.select_set(True); bpy.context.view_layer.objects.active=ob
        cy.samples=(SL if kind=='lm' else SV)//(2 if insf else 1); t=time.time()
        if kind=='lm':
            bk.target='IMAGE_TEXTURES'; bpy.ops.object.bake(type='DIFFUSE'); a=np.empty(RES*RES*4,'f4'); im.pixels.foreach_get(a); np.save(f'{OUT}/{layer}_lm{int(insf)}.npy',a.reshape(RES,RES,4).astype('f2'))
        else:
            bk.target='VERTEX_COLORS'; bpy.ops.object.bake(type='DIFFUSE'); a=np.empty(n*4,'f4'); ob.data.color_attributes['c'].data.foreach_get('color',a); pickle.dump((ref,a.reshape(-1,4)[:,:3]),open(f'{OUT}/{layer}_{kind}{int(insf)}.pkl','wb'))
        print('BAKED',layer,kind,insf,round(time.time()-t),'s mean',float(np.nanmean(a)),flush=True)
for l in LAY: run(l)
