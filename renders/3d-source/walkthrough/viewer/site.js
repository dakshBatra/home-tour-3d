// ============================ the building from outside, the opening shot, the floor picker, the ground floor ============================
const OWN=['Stilt parking','Daksh Batra','Jai Batra','Yuvi Batra','Deepika Chachi'],CARS=['Mahindra XEV 9e','Mahindra XUV700','Toyota Innova Hycross','Toyota Innova Crysta'];
const FDET=['Ground floor. 3 cars inside, drawing room, bedroom, Crysta parked outside','First floor','Second floor','Third floor','Fourth floor, open plan with a living room for 20 and the home theatre'];
const SITE={},WEST=['ext','fbal','bed1','kitchen','living','dress1'],EAST=['ext','rbal','bed2','theatre','wash','toilet2'],NEARG=['gpark','gl','cars','gyard','gdrg','groom','gbath','gwc','grear'],GIN=['gdrg','groom','gbath','gwc'];
const FOG=.00052,TAU=Math.PI*2,ez=t=>{t=clamp(t,0,1);return t*t*t*(t*(t*6-15)+10)},eo=t=>1-Math.pow(1-clamp(t,0,1),3);
const RM=r=>ROOM[r]||SITE[r];
async function loadSite(step){
  const lA=smoothMap(await bmp('d-s_lmA'),2048);await nextFrame();const lB=smoothMap(await bmp('d-s_lmB'),1024);step(.83,'Parking the cars');await nextFrame();
  const V3=(...a)=>({value:new THREE.Vector3(...a)}),F1=v=>({value:v}),PR={gpark:[4.4,18,5],gyard:[4.4,-5,5],gdrg:[-5.2,43.7,5],groom:[6.9,43.7,5],gbath:[16.6,42,5],gwc:[16.6,49.4,5],grear:[4.4,55,5]},BXS={gdrg:[-11.23,35.74,0,.77,51.74,9.4],groom:[1.14,35.74,0,12.76,51.74,9.4],gbath:[13.13,37.74,0,20.13,46.74,9.4],gwc:[13.13,47.11,0,20.13,51.74,9.4]};
  for(const r of HS.rooms){const q=HS.rect[r],m=HS.mean[r],inn=r=='gpark'||r=='cars'||r=='gl',g=new THREE.Group();g.name='site '+r;scene.add(g);
    const u={uFade:F1(0),uLamp:F1(1),uSunR:F1(r=='gl'||BXS[r]?0:1),uOut:F1(.4),tEnv:F1(null),uCT:V3(1/768,1/1024,8),uMean:V3(...m.lamp),uSkyT:V3(...(L3(m.sky)>.004?m.sky.map(v=>v/L3(m.sky)):[1,1,1])),uBox0:BXS[r]?V3(...BXS[r].slice(0,3)):inn?V3(-12,-30,0):V3(-400,-400,-14),uBox1:BXS[r]?V3(...BXS[r].slice(3)):inn?V3(20.87,37.8,10.6):V3(400,400,400),uEnvP:V3(...(PR[r]||[7.6,20,5])),tLA:F1(lA),tLB:F1(lB)};
    const all=Object.assign({},U,u),def=Object.assign(LOW?{LOWQ:1,NBIG:8}:{NBIG:8},{CAP:1}),fs=FS.replace('MX.',H.mx+'.');
    SITE[r]={id:r,site:1,g,u,rect:q,mean:m,lampT:1,env:null,dirty:true,lm:raw(VS,fs,all,{defines:{...def,LM:1}}),vc:raw(VS,fs,all,{defines:{...def}}),vd:raw(VS,fs,all,{defines:{...def,DS:1},side:THREE.DoubleSide}),tr:raw(VS,fs,all,{defines:{...def,TR:1},transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor})}}
  const D=await inflate(b64('d-s_geo'));step(.87);await nextFrame();let n=0;U.west=[];
  for(const G of HS.groups){const[id,kind]=G,d=HS.mv[id],u=SITE[d?d.room:id],m=new THREE.Mesh(geom(D,G,HS),u[kind]);m.renderOrder=kind=='tr'?10:0;
    if(d){let M=MOV[id];if(!M){M=MOV[id]={id,...d,site:1,g:new THREE.Group(),open:0,want:0,ms:[]};M.g.matrixAutoUpdate=false;(d.kind=='cab'||d.kind=='fan'?SITE[d.room].g:scene).add(M.g)}M.ms.push(m);M.g.add(m)}else{u.g.add(m);if(G[6])U.west.push(m)}if(++n%6==0){step(.87+.05*n/HS.groups.length);await nextFrame()}}
  for(const m of Object.values(MOV))if(m.site){m.box=new THREE.Box3();for(const k of m.ms)m.box.union(k.geometry.boundingBox);m.c=m.box.getCenter(new THREE.Vector3())}
  // plain stand-in for the house above, only used to cast its shadow on the street and the yard
  const px=new THREE.Group(),bx=(a,b,c,d,e,f)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(b-a,d-c,f-e));m.position.set((a+b)/2,(c+d)/2,(e+f)/2);px.add(m)};for(let k=1;k<6;k++)bx(-11.9,20.8,-5.5,55.5,k*H.RS-.62,k*H.RS-.06);bx(-11.2,20.2,.4,51.4,H.RS,5*H.RS);px.visible=false;scene.add(px);U.proxy=px;
  // the parking shell runs through the stair hall and the lift shaft, which bring their own walls: cut it out there
  SITE.gpark.lm.defines.HOLE=1;
  for(const r of['gpark','gl','cars','fac','gyard','gdrg','groom','gbath','gwc','grear'])SITE[r].clip=r=='gyard'||r=='grear'?2:1}
const siteVis=f=>{for(const r in SITE)SITE[r].g.visible=f(r)};
function siteHide(){const a=Object.values(SITE).map(r=>r.g.visible);siteVis(()=>false);return()=>Object.values(SITE).forEach((r,i)=>r.g.visible=a[i])}
function siteShadow(){const d=U.uSunDir.value,c=new THREE.Vector3(5,2,20);SC.up.set(0,0,1);SC.position.copy(c).addScaledVector(d,190);SC.lookAt(c);SC.updateMatrixWorld();const v=new THREE.Vector3();let X0=0,Y0=0;for(const x of[-42,50])for(const y of[-58,60])for(const z of[-1.2,66]){v.set(x,y,z).applyMatrix4(SC.matrixWorldInverse);X0=Math.max(X0,Math.abs(v.x));Y0=Math.max(Y0,Math.abs(v.y))}
  SC.left=-X0;SC.right=X0;SC.top=Y0;SC.bottom=-Y0;SC.near=40;SC.far=380;SC.updateProjectionMatrix();const sv=Object.values(SITE).map(r=>r.g.visible),rv=Object.values(ROOM).map(r=>r.g.visible),mv=Object.values(MOV).map(m=>m.g.visible),cv=U.caps.visible,pw=U.pano.w.visible,pe=U.pano.e.visible,sk=U.sky.visible,tz=SITE.terr.g.position.z;
  SITE.terr.g.position.z=0;siteVis(r=>['gpark','gyard','cars','terr','near','street','grear'].includes(r));for(const r in ROOM)ROOM[r].g.visible=false;for(const m of Object.values(MOV))m.g.visible=!!m.site;U.caps.visible=U.pano.w.visible=U.pano.e.visible=U.sky.visible=false;U.proxy.visible=true;
  scene.overrideMaterial=U.depthMat;R.setRenderTarget(U.srt);R.clear();R.render(scene,SC);R.setRenderTarget(null);scene.overrideMaterial=null;U.proxy.visible=false;SITE.terr.g.position.z=tz;Object.values(SITE).forEach((r,i)=>r.g.visible=sv[i]);Object.values(ROOM).forEach((r,i)=>r.g.visible=rv[i]);Object.values(MOV).forEach((m,i)=>m.g.visible=mv[i]);U.caps.visible=cv;U.pano.w.visible=pw;U.pano.e.visible=pe;U.sky.visible=sk;
  U.uSM.value.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(SC.projectionMatrix).multiply(SC.matrixWorldInverse)}
const ENVOF={cars:'gpark',gl:'gpark',fac:'gyard',terr:'gyard',street:'gyard',park:'gyard',near:'gyard',row:'gyard',far:'gyard'};
function captureSite(r){captureEnv(SITE[r],()=>{for(const k in ROOM)ROOM[k].g.visible=false;siteVis(k=>k!='fac');for(const m of Object.values(MOV))if(m.kind=='door'||m.kind=='lift')m.g.visible=!!m.site;U.pano.w.visible=U.pano.e.visible=false;U.sky.visible=true});for(const k in ENVOF)if(ENVOF[k]==r){SITE[k].u.tEnv.value=SITE[r].u.tEnv.value;SITE[k].u.uCT.value.copy(SITE[r].u.uCT.value)}for(const k of Object.keys(SITE))SITE[k].g.visible=false}
const clipOn=(v,k)=>{for(const r in ROOM)for(const M of[ROOM[r],ROOM[r].x4])if(M)for(const q of['lm','vc','tr','ta']){const m=M[q];if(!!m.defines.CLIP!=v){v?m.defines.CLIP=1:delete m.defines.CLIP;if(r=='theatre'&&(q=='lm'||q=='vc'))m.side=v?THREE.DoubleSide:THREE.FrontSide;m.needsUpdate=true}}for(const r in SITE)if(SITE[r].clip)for(const q of['lm','vc','vd','tr']){const m=SITE[r][q];if(!!m.defines.CLIP!=v){v?m.defines.CLIP=1:delete m.defines.CLIP;if((q=='lm'||q=='vc')&&SITE[r].clip==1)m.side=v?THREE.DoubleSide:THREE.FrontSide;m.needsUpdate=true}}};
const copies=()=>{for(const r of['stairs','stairs_cp'])for(const c of ROOM[r].g.children)if(c.userData.copy)c.visible=S.mode!='doll'&&S.mode!='ext'&&S.mode!='dive'&&(S.floor>0||c.position.z>0)};
// ---------------------------------------------------------------- drawing floor after floor, the camera is moved down instead of the rooms moved up
const _sm=new THREE.Matrix4(),_tm=new THREE.Matrix4(),_bp=new THREE.Vector3();
const LIGHTK=['lm','tr'];
function floorPass(f,dz,o){const all=o.all,set=o.set;use4(f);for(const r in ROOM){const q=ROOM[r],v=onF(r,f)&&(all?r!='stairs_cp':set.includes(r));q.g.visible=v;if(!v)continue;q._l=q.u.uLamp.value;q.u.uLamp.value=o.lamp*(r=='fbal'||r=='rbal'||r=='ext'?Math.max(q.lampT,.0):q.lampT);q.u.uFade.value=o.fade;
    for(const c of q.g.children)if(c.isMesh&&c.userData.vc&&!c.userData.copy)c.visible=(all||(r!='living'&&r!='dress1'&&!(LOW&&r!='fbal')))&&f4ok(c,f)}
  for(const m of Object.values(MOV))if(m.kind=='door'||m.kind=='lift')m.g.visible=!m.site&&!gone4(m,f)&&(all||m.adj.some(a=>set.includes(a))&&m.label=='Balcony door');
  siteVis(r=>r=='fac');SITE.fac.u.uFade.value=o.fade;SITE.fac._l=SITE.fac.u.uLamp.value;SITE.fac.u.uLamp.value=SITE.fac.lampT*Math.max(o.lamp,.25);U.sky.visible=U.pano.w.visible=U.pano.e.visible=false;U.uClip.value=o.clip;U.caps.visible=o.clip<8.02&&o.fade<.5;capsF(f);
  cam.position.set(_bp.x,_bp.y,_bp.z-dz);cam.updateMatrixWorld();U.uCam.value.copy(cam.position);U.uSM.value.copy(_sm).multiply(_tm.makeTranslation(0,0,dz));R.render(scene,cam);
  for(const r in ROOM){const q=ROOM[r];if(q.g.visible){q.u.uLamp.value=q._l;q.u.uFade.value=0}for(const c of q.g.children)if(c.userData.vc&&!c.userData.copy)c.visible=f4ok(c)}ROOM.stairs_cp.g.children.forEach(c=>{if(!c.userData.copy)c.visible=false});SITE.fac.u.uLamp.value=SITE.fac._l;SITE.fac.u.uFade.value=0}
function endPasses(){use4(S.floor);cam.position.copy(_bp);cam.updateMatrixWorld();U.uCam.value.copy(_bp);U.uSM.value.copy(_sm);U.uClip.value=99;U.caps.visible=false;capsF(S.floor);R.autoClear=true;showKey=''}
// the house above you, seen from the yard or the street
function upperFloors(){const w=cam.position.y<-5.2,e=cam.position.y>51.9;if(!w&&!e)return;_bp.copy(cam.position);_sm.copy(U.uSM.value);R.autoClear=false;const ev=1-smooth(3,10,S.alt??20);for(let f=1;f<5;f++)floorPass(f,f*H.RS,{set:w?WEST:EAST,lamp:.4+.45*ev,fade:0,clip:99});endPasses()}
// ---------------------------------------------------------------- camera for the outside shots: a target, two angles and a distance
const X={ph:'',t:0,f:-1,hov:-1,lamp:[0,.5,.5,.5,.5],s:0,fade:0,clip:99,mx:0,my:0,sx:0,sy:0};
const fit=(w,h,fov)=>{const a=innerWidth/innerHeight,v=Math.tan(fov*Math.PI/360);return Math.max(h/2/v,w/2/(v*a))},POR=()=>innerWidth<innerHeight;
const C={far:()=>({x:-6,y:0,z:52,az:-Math.PI/2-.42,el:.17,r:POR()?430:372,fov:POR()?56:38}),
  hero:()=>{const p=POR(),fov=p?60:46;return{x:4.4+(p?0:5.5),y:0,z:p?16:31,az:-Math.PI/2,el:.045,r:p?fit(42,133,fov):fit(64,85,fov)+5,fov}},
  close:f=>{const p=POR(),fov=p?60:46;return{x:4.4,y:4,z:f*H.RS+5.2,az:-Math.PI/2,el:f?.02:.21,r:fit(40,17,fov)+9.6,fov}},
  doll:f=>{const D=dollCam(f);return{x:D.x,y:D.y,z:f*H.RS+2,az:D.az,el:D.el,r:D.r,fov:POR()?58:42}}};
const _dc={};
function dollCam(f,top){const k=[innerWidth,innerHeight,f,top?1:0,document.body.classList.contains('clean')?1:0].join();if(!_dc[k])_dc[k]=dollFit(dollCam0(f,top),f);const D=_dc[k];return{x:D.x,y:D.y,r:D.r,az:D.az,el:D.el}}
// the screen area the model can use: clear of the notch, the menu bar and the info panel (measured from the page's own CSS)
function dollFree(f){const W=innerWidth,H=innerHeight;let e=$('sabox');if(!e){e=document.createElement('div');e.id='sabox';e.style.cssText='position:fixed;left:0;top:0;width:0;height:0;visibility:hidden;pointer-events:none;padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left)';document.body.appendChild(e)}
  const cs=getComputedStyle(e),F={l:14+(parseFloat(cs.paddingLeft)||0),t:12+(parseFloat(cs.paddingTop)||0),r:W-14-(parseFloat(cs.paddingRight)||0),b:H-12},br=$('bar').getBoundingClientRect();if(br.height)F.b=Math.min(F.b,br.top-10);
  const w=$('whobox'),bc=document.body.classList,pn=bc.contains('pan');if(typeof whoFill=='function')whoFill(f);bc.remove('pan');const o=w.style.cssText;w.style.cssText=o+';display:block;visibility:hidden;animation:none';const q=w.getBoundingClientRect();w.style.cssText=o;if(pn)bc.add('pan');
  if(q.width&&q.height){let best=F,ba=-1;for(const c of[{...F,r:Math.min(F.r,q.left-12)},{...F,t:Math.max(F.t,q.bottom+10)},{...F,l:Math.max(F.l,q.right+12)},{...F,b:Math.min(F.b,q.top-10)}]){const a=Math.max(0,c.r-c.l)*Math.max(0,c.b-c.t);if(a>ba){ba=a;best=c}}return best}return F}
// pull the camera back and slide it until the whole floor (and, at ground level, the car parked outside) sits inside that area
function dollFit(D,f,nt){const D0={...D},F=dollFree(f),W=innerWidth,H=innerHeight,fw=F.r-F.l,fh=F.b-F.t;if(fw<80||fh<80)return D;const tv=Math.tan((POR()?58:42)*Math.PI/360),a=W/H,P=[],box=(x0,x1,y0,y1,z1)=>{for(const x of[x0,x1])for(const y of[y0,y1])for(const z of[0,z1])P.push([x,y,z])};
  if(f===0){box(-12.6,21.4,-16,58.6,8);box(-6,-3.6,-28.5,-22,2)}else box(-12.2,21,-5.8,55.8,8);
  // room labels too, at their real size, so a wide label near the edge is not tucked under the panel
  const T=$('tags'),og=T.dataset.g,TG=[];T.dataset.g=f?1:0;if(!nt)for(const e of T.children){if(!!e.dataset.g!=!f)continue;const t=(f?TAGP:GTAG)[e.dataset.r];if(!t)continue;const o=e.style.cssText;e.style.cssText=o+';display:block;visibility:hidden';const tw=e.offsetWidth,th=e.offsetHeight;e.style.cssText=o;if(tw)TG.push([t[0],t[1],f?(e.dataset.r=='stairs'?3:.5):(t[1]>50||t[1]<-6?1:5.4),tw+6,th+4])}T.dataset.g=og;
  for(let i=0;i<12;i++){const c=Math.cos(D.el),s=Math.sin(D.el),ca=Math.cos(D.az),sa=Math.sin(D.az),cx=D.x+ca*c*D.r,cy=D.y+sa*c*D.r,cz=2+s*D.r;let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;
    const pr=(px,py,pz)=>{const vx=px-cx,vy=py-cy,vz=pz-cz,X=-sa*vx+ca*vy,Y=-s*ca*vx-s*sa*vy+c*vz,Z=Math.max(1,-(ca*c*vx+sa*c*vy+s*vz));return[(X/(Z*tv*a)+1)*W/2,(1-Y/(Z*tv))*H/2]};
    for(const[px,py,pz]of P){const[u,v]=pr(px,py,pz);x0=Math.min(x0,u);x1=Math.max(x1,u);y0=Math.min(y0,v);y1=Math.max(y1,v)}
    // labels are pushed apart where they crowd (as dollTags does), so fit them where they will really end up
    for(const t of spreadTags(TG.map(([px,py,pz,w,h])=>{const[x,y]=pr(px,py,pz);return{x,y,w,h}}))){x0=Math.min(x0,t.x-t.w/2);x1=Math.max(x1,t.x+t.w/2);y0=Math.min(y0,t.y-t.h/2);y1=Math.max(y1,t.y+t.h/2)}
    const k=Math.max((x1-x0)/fw,(y1-y0)/fh),m=2*D.r*tv/H;let dx,dy;
    if(k>1.004){dx=(F.l+F.r-x0-x1)/2;dy=(F.t+F.b-y0-y1)/2;D.r*=Math.min(k,1.8)}else{dx=x0<F.l?F.l-x0:x1>F.r?F.r-x1:0;dy=y0<F.t?F.t-y0:y1>F.b?F.b-y1:0;if(Math.abs(dx)<.5&&Math.abs(dy)<.5)break}
    D.x+=(sa*dx-ca*dy/s)*m;D.y+=(-ca*dx-sa*dy/s)*m}
  // on a very short screen the names alone can need more height than there is: pulling back then only crowds them more, and the model
  // shrinks to a speck. If that happens, fit the model without its names
  if(!nt&&D.r>D0.r*2.2)return dollFit(D0,f,true);
  return D}
function dollCam0(f,top){const p=POR(),tv=Math.tan((p?58:42)*Math.PI/360),th=tv*innerWidth/innerHeight,g=f===0,L=g?80:62,yc=g?18:24.8;if(top)return{x:4.4,y:24.8,r:Math.max((p?33:62)/2/th,(p?62:33)*Math.sin(1.27)/2/tv)*1.09+(p?13:11),az:p?-Math.PI/2:0,el:p?1.2:1.27};
  const el=p?1.12:.98,az=p?-Math.PI/2:-Math.PI/2+.72,W=innerWidth,tp=p?th:tv*Math.max(W-330,W*.55)/innerHeight,r=Math.max((p?37:g?73:66)/2/tp,(p?L*1.05:L*.98)*Math.sin(el)/2/tv)*(p?1.06:1.13)+(p?12:9),d=p?0:(165-.05*W)*2*r*tv/innerHeight;return{x:(p?4.4:10.5)-Math.sin(az)*d,y:yc-(p?g?-1.5:4:5.5)+Math.cos(az)*d,r,az,el}}
const mixC=(a,b,t)=>{const o={};for(const k in a)o[k]=k=='r'?Math.exp(lerp(Math.log(a.r),Math.log(b.r),t)):lerp(a[k],b[k],t);return o};
function aim(c){cam.fov=c.fov;cam.aspect=innerWidth/innerHeight;cam.near=c.r>40?1.5:.6;cam.far=3600;const q=Math.cos(c.el);cam.up.set(0,0,1);cam.position.set(c.x+Math.cos(c.az)*q*c.r,c.y+Math.sin(c.az)*q*c.r,c.z+Math.sin(c.el)*c.r);cam.lookAt(c.x,c.y,c.z);cam.updateProjectionMatrix();cam.updateMatrixWorld();cam.matrixWorldInverse.copy(cam.matrixWorld).invert();U.uCam.value.copy(cam.position)}
const TIN=7.2,TEN=6.6,CALM=matchMedia('(prefers-reduced-motion:reduce)').matches;
function extCam(dt){X.sx=lerp(X.sx,X.mx,1-Math.exp(-dt*2.5));X.sy=lerp(X.sy,X.my,1-Math.exp(-dt*2.5));let c;X.s=X.fade=0;X.clip=99;X.ob=0;
  if(X.ph=='intro'){X.t+=dt;const u=X.t/TIN,t=ez(Math.min(1,.02+u*.98)),a=C.far(),b=C.hero();c=mixC(a,b,t);c.el=lerp(a.el,b.el,Math.pow(t,.8));c.x+=Math.sin(t*Math.PI)*-4;if(u>=1)picking()}
  else if(X.ph=='pick'){c=C.hero();X.t+=dt;const k=POR()?0:1,q=eo(X.t/1.2);c.az+=(X.sx*.05+Math.sin(X.t*.21)*.012)*k*q;c.el=Math.max(.012,c.el+(X.sy*.02+Math.sin(X.t*.17)*.006)*k*q)}
  else{X.t+=dt*(X.ph=='exit'?-1.55:1);const t=X.t,f=X.f,a=ez(t/1.9),s=ez((t-1.75)/2.0);X.s=s;X.fade=smooth(2.1,3.7,t);X.clip=t<1.75?99:lerp(12.2,8,smooth(1.8,3.0,t));X.ob=ez((t-2.9)/(TEN-2.9));c=mixC(mixC(X.from||C.hero(),C.close(f),a),C.doll(f),X.ob);
    if(X.ph=='enter'&&t>=TEN){arrive(f);return false}if(X.ph=='exit'&&t<=0){picking();c=C.hero()}}
  aim(c);return true}
function drawExt(dt){if(!extCam(dt)){draw(dt);return}
  if(U.shadowDirty){sunT=S.t;renderShadow()}
  if(X.ph=='pick'&&X.t>1.5&&S.t-(X.et||0)>.6){const k=['gyard','gpark'].find(q=>SITE[q].dirty);if(k){X.et=S.t;captureSite(k)}else{const r=WEST.find(q=>ROOM[q].dirty);if(r){X.et=S.t;captureEnv(ROOM[r],q=>showFloor(q,false))}}aim(C.hero());extCam(0)}
  const ev=1-smooth(3,10,S.alt??20),day=smooth(-5,14,S.alt??20),ex=Math.pow(2,lerp(1.15,-.62,day)),dl=Math.pow(2,.45)*clamp(Math.pow(.42/(bright('bed1')+.12),.6),.8,2.6),tE=Math.exp(lerp(Math.log(ex),Math.log(dl),X.ob)),k=S.exp?1-Math.exp(-dt*5):1;S.exp=Math.exp(lerp(Math.log(S.exp||tE),Math.log(tE),k));
  const wa=H.wb.front.flat(),wl=H.wb.living.flat(),wd=dayWB('street'),wt=wa.map((v,i)=>lerp(lerp(lerp(v,[1,0,0,0,1,0,0,0,1][i],.45),wd[i],day),wl[i],X.ob*.8));wbT=S.wb?wbT.map((v,i)=>lerp(v,wt[i],k)):wt;S.wb=1;U.uExp.value=S.exp;U.uWB.value.set(...wbT);
  for(let f=1;f<5;f++){const on=X.ph=='enter'||X.ph=='exit'&&X.t>.8?(X.f==f?1:.10):X.hov<0?.9:X.hov==f?1.25:.6;X.lamp[f]=lerp(X.lamp[f],on*(X.f==f&&X.ph=='enter'?1:lerp(.5,1,ev)),1-Math.exp(-dt*4))}
  R.info.reset();U.room='fbal';renderMirror(cam,true);for(const m in MOV)if(MOV[m].blk)MOV[m].blk.visible=false;_bp.copy(cam.position);_sm.copy(U.uSM.value);R.setRenderTarget(null);R.autoClear=false;R.clear();
  // 1. street, yard, parking, terrace
  const f=X.f,g0=f===0&&X.ph!='pick'&&X.ph!='intro',DZ=58,sink=f>0?-X.s*DZ:0;U.uDoll.value=X.fade;U.uFog.value=FOG*(1-X.fade)*lerp(1,.28,day);U.sky.visible=true;U.pano.w.visible=U.pano.e.visible=false;
  siteVis(r=>r!='fac'&&(X.fade<.999&&!GIN.includes(r)||g0&&NEARG.includes(r)));for(const r in SITE){const q=SITE[r];q.u.uFade.value=g0&&NEARG.includes(r)?0:X.fade;q.g.position.z=r=='terr'?X.s*DZ:r=='gpark'||r=='gl'||r=='cars'||r=='grear'||GIN.includes(r)?sink:0}
  for(const r in ROOM){const v=(r=='stairs'||r=='lift')&&(g0||X.fade<.999);ROOM[r].g.visible=v;if(v){ROOM[r].g.position.z=sink;ROOM[r].u.uFade.value=g0?0:X.fade}}for(const m of Object.values(MOV))if(m.kind=='door'||m.kind=='lift'){m.g.visible=m.site?(X.fade<.999||g0):(X.s<.001||g0)&&(m.label=='Main door'||m.kind=='lift')}
  U.uClip.value=g0?X.clip:99;U.caps.visible=false;for(const m of U.west)m.visible=false;R.render(scene,cam);for(const m of U.west)m.visible=true;for(const r of['stairs','lift']){ROOM[r].g.position.z=0;ROOM[r].u.uFade.value=0}
  // 2. the four homes
  for(let i=1;i<5;i++){const me=i==f&&!g0&&X.s>0,fd=me?0:X.fade;if(fd>.999)continue;floorPass(i,i*H.RS+(f<0||i==f?0:i>f?X.s*DZ:-X.s*DZ),{set:WEST,all:me,lamp:X.lamp[i],fade:fd,clip:me?X.clip:99})}
  endPasses();U.uDoll.value=0;U.uFog.value=0;for(const r in SITE){SITE[r].u.uFade.value=0;SITE[r].g.position.z=0}S.calls=R.info.render.calls;S.tris=R.info.render.triangles;if(X.ph=='pick')outline()}
// ---------------------------------------------------------------- floor picker
const FB=f=>[-12.2,21.1,-5.8,56,f?f*H.RS-.75:-.6,f?f*H.RS+H.RS-.8:H.RS-.8];
function floorAt(nx,ny){RC.setFromCamera({x:nx,y:ny},cam);const o=RC.ray.origin,d=RC.ray.direction;let b=-1,bt=1e9;for(let f=0;f<5;f++){const q=FB(f);let a=-1e9,z=1e9;for(let i=0;i<3;i++){const p=[o.x,o.y,o.z][i],v=[d.x,d.y,d.z][i]||1e-9,t1=(q[i*2]-p)/v,t2=(q[i*2+1]-p)/v;a=Math.max(a,Math.min(t1,t2));z=Math.min(z,Math.max(t1,t2))}if(z>=a&&a>0&&a<bt){bt=a;b=f}}return b}
function hover(f){if(X.hov==f)return;X.hov=f;document.querySelectorAll('#floors button').forEach(b=>b.classList.toggle('on',+b.dataset.f==f));$('view').style.cursor=f>=0?'pointer':'';if(f>=0){$('fnum').textContent=f||'G';$('fname').textContent=OWN[f];$('fdet').textContent=FDET[f]}}
function outline(){const f=X.hov,on=f>=0;$('ov').style.display=on?'block':'none';$('ftag').style.display=on?'flex':'none';if(!on)return;const q=FB(f),P=[],w=innerWidth,h=innerHeight;for(const x of[0,1])for(const y of[q[2],q[2]+8])for(const z of[4,5]){_v.set(q[x],y,q[z]).project(cam);P.push([(_v.x*.5+.5)*w,(-_v.y*.5+.5)*h])}
  P.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);const cr=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]),hf=L=>{const r=[];for(const p of L){while(r.length>1&&cr(r[r.length-2],r[r.length-1],p)<=0)r.pop();r.push(p)}r.pop();return r},hu=hf(P).concat(hf([...P].reverse()));
  $('ovp').setAttribute('points',hu.map(p=>p.map(v=>v.toFixed(1)).join()).join(' '));const l=Math.min(...hu.map(p=>p[0])),m=hu.filter(p=>p[0]<l+30),y=m.reduce((a,p)=>a+p[1],0)/m.length,t=$('ftag'),tw=t.offsetWidth,th=t.offsetHeight,tx=Math.max(10,l-tw-46),ty=clamp(y-th/2-26,70,h-th-20);if(POR()){t.style.display='none';$('ovl').setAttribute('points','');return}t.style.transform=`translate(${tx}px,${ty}px)`;$('ovl').setAttribute('points',`${l},${y.toFixed(1)} ${l-22},${y.toFixed(1)} ${tx+tw},${(ty+th/2).toFixed(1)}`)}
function dusk(){let a=14,b=20;for(let i=0;i<24;i++){const m=(a+b)/2;sunAt(S.doy,m).alt>-4.4?a=m:b=m}return Math.round(a*20)/20}
function setX(ph){X.ph=ph;document.body.dataset.ext=ph;if(ph!='pick'){hover(-1);$('ov').style.display=$('ftag').style.display='none'}}
function extOn(){S.mode='ext';S.lift=null;S.keys={};S.hold=false;padOff();document.exitPointerLock?.();panel(null);$('label').classList.remove('show');$('toast').classList.remove('show');U.shadowDirty=true;showKey='';copies();hud()}
function startIntro(){extOn();X.t=0;X.f=-1;setX('intro');if(CALM)picking()}
function picking(){X.t=0;X.f=-1;X.from=null;clipOn(false);setX('pick');if(S.q<1&&!S.up){S.q=1;size()}}
function chooseFloor(f){if(S.mode!='ext'||X.ph=='enter'||X.ph=='exit')return;tick(640);if(X.ph=='intro'){const a=C.far(),b=C.hero();X.from=mixC(a,b,ez(X.t/TIN))}else X.from=null;X.f=f;X.t=0;if(f)setPano(f);clipOn(true);setX('enter');S.room='';if(CALM)X.t=TEN}
function arrive(f){S.mode='walk';setFloor(f,true);doll(true);setX('')}
function toBuilding(){if(S.mode=='ext')return;if(S.mode=='doll'&&Math.abs(S.doll.az-dollCam(S.floor).az)<9){const D=S.doll,f=S.floor;undoll(true);extOn();X.f=f;X.t=TEN;clipOn(true);setX('exit');X.lamp=X.lamp.map((v,i)=>i==f?1:.1);D.az=((D.az+Math.PI*1.5)%TAU+TAU)%TAU-Math.PI*1.5;C._d=D;return}
  fade(()=>{leaveView();endTour();undoll(true);extOn();picking();S.exp=0})}
// ---------------------------------------------------------------- from the dollhouse down into a room, without a cut
let V=null;
function dive(k){const j=(S.floor?JUMP:GJ)[k];if(!j){jump(k);return}for(const m of Object.values(MOV))if(m.kind=='door'&&m.label!='Shower door')m.want=0;const p=[j[0],j[1]],gz=S.floor?0:ground(j[0],j[1],0),e=new THREE.Vector3(p[0],p[1],gz+EYE),yaw=Math.atan2(j[3]-j[1],j[2]-j[0]),pit=j[4]??-.05;
  const P0=cam.position.clone();V={k,t:0,T:CALM?.01:3.1,p0:P0,p1:new THREE.Vector3(lerp(e.x,P0.x,.12)-Math.cos(yaw)*3,lerp(e.y,P0.y,.12)-Math.sin(yaw)*3,e.z+19),p2:e,l0:S.doll?new THREE.Vector3(S.doll.x,S.doll.y,2):e,l1:new THREE.Vector3(e.x+Math.cos(yaw)*9*Math.cos(pit),e.y+Math.sin(yaw)*9*Math.cos(pit),e.z+Math.sin(pit)*9),f0:cam.fov,yaw,pit,z:gz};S.mode='dive';$('toast').classList.remove('show');hud()}
function diveCam(dt){V.t+=dt;const t=ez(V.t/V.T),a=(1-t)*(1-t),b=2*t*(1-t),c=t*t;cam.position.set(a*V.p0.x+b*V.p1.x+c*V.p2.x,a*V.p0.y+b*V.p1.y+c*V.p2.y,a*V.p0.z+b*V.p1.z+c*V.p2.z);{const q=ez(t*1.25);_v.lerpVectors(V.l0,V.l1,q);cam.up.set(0,0,1);cam.lookAt(_v)}cam.aspect=innerWidth/innerHeight;cam.fov=lerp(V.f0,FOV(),t);cam.near=clamp((cam.position.z-9)*.3,.08,2);cam.updateProjectionMatrix();const z=cam.position.z;U.uClip.value=z>9.6?8:8+(9.6-z)*1.3;U.caps.visible=S.floor>0&&U.uClip.value<8.02;U.uDoll.value=1-smooth(.72,.98,V.t/V.T);
  if(V.t>=V.T){const v=V;V=null;S.x=v.p2.x;S.y=v.p2.y;S.z=S.sz=v.z;S.yaw=v.yaw;S.pitch=v.pit;S.vx=S.vy=0;S.mode='doll';undoll(true);const p={x:S.x,y:S.y};push(p,RAD);S.x=p.x;S.y=p.y;S.room='';roomLabel();return true}}
// ---------------------------------------------------------------- ground floor: spots, names, what is visible
const GJ={gate:[9.4,-31,9.4,0,.14],street:[6,-40,4.6,0,.42],crysta:[11.5,-31.8,-4.8,-25.3,-.1],gyard:[9.4,-7.4,5.5,10,-.03],xuv:[2.6,3.6,-7.2,9.5,-.12],xev:[-2.4,11,-6.8,26.5,-.1],hycross:[7.8,12.0,.6,22,-.12],util:[9.0,6.0,17.6,14.4,-.1],lobby:[6.4,22.2,14,24.4,-.02],gdrg:[-1.6,37.3,-8.5,47,-.06],groom:[3.0,37.4,10,46,-.07],gbath:[14.4,39.2,18.6,44.5,-.15],gwc:[14.4,49.6,19.8,48.9,-.18],grear:[-7.5,54.6,10,54.2,-.03],stairs:[15.0,24.6,17.5,33,-.04]};
const GN={gyard:['Front setback','Gates and the name wall'],gpark:['Stilt parking','3 cars inside'],xev:['Mahindra XEV 9e','Bay 1, rear left, by the EV charger'],xuv:['Mahindra XUV700','Bay 3, front left'],hycross:['Toyota Innova Hycross','Bay 2, middle'],util:['Inverter & meters','Batteries, inverter, meter board'],crysta:['Toyota Innova Crysta','Parked outside the gate'],lobby:['Lift lobby door','Name board'],gdrg:['Drawing room','12′0″ × 16′0″'],groom:['Bedroom','11′7½″ × 16′0″'],gbath:['Toilet','7′0″ × 9′0″, attached to the bedroom'],gwc:['Outer toilet','7′0″ × 4′7½″, door from the rear setback'],grear:['Rear setback','Open court behind the rooms'],stairs:['Stairs & lift lobby','Ground floor'],gate:['Main gate','from the street'],street:['Street','look back at the house'],lift:['Lift','']};
const GSH={util:'Inverter',xev:'XEV 9e',xuv:'XUV700',hycross:'Innova Hycross',crysta:'Innova Crysta',stairs:'Stairs',lobby:'Lobby door',gdrg:'Drawing room',groom:'Bedroom',gbath:'Toilet',gwc:'Outer toilet',grear:'Rear setback',gyard:'Setback'};
const GTAG={util:[16.4,13.2],xev:[-7.2,25.6],xuv:[-7.2,9],hycross:[.6,23],crysta:[-4.8,-25.3],stairs:[17.4,33],lift:[17.6,17.6],lobby:[5.5,21.5],gdrg:[-5.2,43.7],groom:[6.9,44.5],gbath:[16.6,42.2],gwc:[16.6,49.4],grear:[4.4,55.3],gyard:[9.4,-5]};
const GTOUR=['gate','crysta','gyard','xuv','xev','hycross','util','lobby','gdrg','groom','gbath','grear','gwc','stairs'];
const GZ=y=>y>-.37?0:y>-9.62?(y+.37)*.6/9.25:y>-10.37?-.6:y>-16?-.6+(y+10.37)*.72/5.63:HS.street?(y>-17.2?-1.32-(-16-y)*.38/1.2:y>-36.4?-1.7:-1.55):(y>-21.4?-1.32:y>-47.6?-1.7:-1.34);   // real street (OpenStreetMap) or the made-up one
function zoneG(x,y){return x>11.75&&x<20.6&&y>22&&y<37.15?'stairs':x>13.5&&x<20.5&&y>15.6&&y<=22?'lift':y<-16?'street':y<-.37?'gyard':y>51.93?'grear':y>35.56&&x<.86?'gdrg':y>35.56&&x<12.95&&!(x>11.13&&y<37.74)?'groom':x>=12.95&&y>37.74?(y<46.92?'gbath':'gwc'):'gpark'}
// the rooms behind the parking have their own walls: drawn when you are in them, look in through an open door, or through the glass sliders from the rear setback
function showGround(r,dl){const op1=k=>(k||[]).some(m=>m.open>.002),o=k=>dl||op1(MV_BY[k]),md=(MV_BY['Main door']||[])[0],op=dl||md&&md.open>.002,lo=dl||MV_BY.lift.some(m=>m.open>.002),hall=r=='stairs'||r=='lift',
  dd=o('Drawing room door'),bd=o('Bedroom door'),td=dl||op1(MV_BY.gbath),wd=o('Outer toilet door'),ok=!hall||op,
  V={gdrg:ok&&(r=='gdrg'||r=='grear'||dd||r=='gwc'&&wd),groom:ok&&(r=='groom'||r=='grear'||bd||r=='gbath'&&td||r=='gwc'&&wd),gbath:ok&&(r=='gbath'||td&&(r=='groom'||bd||r=='grear')),gwc:ok&&(r=='gwc'||wd&&(r=='grear'||r=='gdrg'||r=='groom')),grear:ok&&(r=='grear'||r=='gdrg'||r=='groom'||r=='gwc'&&wd||r=='gbath'&&td||!hall&&(dd||bd)||hall&&op&&(dd||bd))},
  front=dl||(hall?op:!GIN.includes(r)&&r!='grear'||r=='gdrg'&&dd||(r=='groom'||r=='gbath')&&bd),far=front||V.grear;
  for(const k in ROOM)ROOM[k].g.visible=k=='stairs'?hall||op||S.z>1:k=='lift'?r=='lift'||lo:k=='stairs_cp'?(hall||op)&&!dl:false;
  siteVis(k=>dl?NEARG.includes(k):k=='fac'?false:k=='gl'?hall||op:k in V?V[k]:k=='gpark'||k=='cars'||k=='gyard'||k=='street'?front:k=='terr'?far&&!hall:far);
  for(const m of Object.values(MOV))if(m.kind=='door'||m.kind=='lift')m.g.visible=m.site?m.adj.some(q=>SITE[q]?.g.visible):m.label=='Main door'||m.kind=='lift';U.pano.w.visible=U.pano.e.visible=false;U.sky.visible=dl||far}
let GRID=[];function useGrid(i){const g=GRID[i];if(GR===g)return;GR=g;DF=g.DF;TALL=g.TALL;FURN=g.FURN}
