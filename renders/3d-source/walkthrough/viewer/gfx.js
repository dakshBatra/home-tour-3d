// ============================ graphics: data decode, shaders, light ============================
const $=id=>document.getElementById(id), clamp=(v,a,b)=>v<a?a:v>b?b:v, lerp=(a,b,t)=>a+(b-a)*t, smooth=(a,b,x)=>{x=clamp((x-a)/(b-a),0,1);return x*x*(3-2*x)};
const Q=new URLSearchParams(location.search), TOUCH=matchMedia('(pointer:coarse)').matches||Q.has('phone'), CRASHED=(()=>{try{const s=sessionStorage,k='hodb-open',was=s.getItem(k)=='1';s.setItem(k,'1');const off=()=>s.setItem(k,'0'),on=()=>s.setItem(k,document.hidden?'0':'1');addEventListener('pagehide',off);document.addEventListener('visibilitychange',on);return was&&TOUCH&&!Q.has('hq')}catch(_){return false}})(), LOW=Q.has('low')||CRASHED;
const HALF=THREE.HalfFloatType;
let H, HS, HT, R, scene, GL, mats={}, ROOM={}, MOV={}, U={};
const nextFrame=()=>new Promise(r=>{let d=0;const f=()=>{if(!d){d=1;r()}};requestAnimationFrame(f);setTimeout(f,60)});
function b64(id){const e=$(id),s=atob(e.textContent.trim());e.remove();const n=s.length,a=new Uint8Array(n);for(let i=0;i<n;i++)a[i]=s.charCodeAt(i);return a}
async function inflate(a){return new Uint8Array(await new Response(new Blob([a]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer())}
async function bmp(id){const a=b64(id);return await createImageBitmap(new Blob([a],{type:'image/webp'}),{colorSpaceConversion:'none',premultiplyAlpha:'none'})}
function shrink(b,w,h){if(b.width<=w)return b;const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(b,0,0,w,h);b.close();return c}
function tex2(img,o={}){const t=new THREE.Texture(img);t.flipY=false;t.premultiplyAlpha=false;t.generateMipmaps=!!o.mip;t.minFilter=o.mip?THREE.LinearMipmapLinearFilter:THREE.LinearFilter;t.magFilter=THREE.LinearFilter;t.anisotropy=o.an||1;if(o.srgb)t.colorSpace=THREE.SRGBColorSpace;t.needsUpdate=true;return t}
async function layers(ids,size,per,total,srgb,rep){ // image strips -> texture array
  const data=new Uint8Array(size*size*4*total),c=document.createElement('canvas');c.width=c.height=size;const x=c.getContext('2d',{willReadFrequently:true});x.imageSmoothingQuality='high';
  for(let s=0;s<ids.length;s++){const b=await bmp(ids[s]),n=Math.min(per,total-s*per),w=b.width;for(let i=0;i<n;i++){x.drawImage(b,0,(n-1-i)*w,w,w,0,0,size,size);data.set(x.getImageData(0,0,size,size).data,(s*per+i)*size*size*4)}b.close();await nextFrame()}
  const t=new THREE.DataArrayTexture(data,size,size,total);t.format=THREE.RGBAFormat;t.type=THREE.UnsignedByteType;t.colorSpace=srgb?THREE.SRGBColorSpace:THREE.NoColorSpace;t.wrapS=t.wrapT=rep?THREE.RepeatWrapping:THREE.MirroredRepeatWrapping;t.minFilter=THREE.LinearMipmapLinearFilter;t.magFilter=THREE.LinearFilter;t.generateMipmaps=true;t.anisotropy=LOW?2:8;t.needsUpdate=true;t.onUpdate=()=>{t.image.data=null;t.onUpdate=null};return t}

// light pictures are 8 bit: smooth away the steps once on the graphics card and keep 10 bits
function smoothMap(img,size){const g=R.getContext(),n=img.width,mk=(t,src)=>{const s=g.createShader(t);g.shaderSource(s,src);g.compileShader(s);if(!g.getShaderParameter(s,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(s));return s};
  const p=g.createProgram();g.attachShader(p,mk(g.VERTEX_SHADER,`#version 300 es
  void main(){vec2 p=vec2(float((gl_VertexID<<1)&2),float(gl_VertexID&2));gl_Position=vec4(p*2.-1.,0.,1.);}`));g.attachShader(p,mk(g.FRAGMENT_SHADER,`#version 300 es
  precision highp float;uniform sampler2D t;uniform int k;out vec4 o;
  vec3 q(ivec2 p){return texelFetch(t,clamp(p,ivec2(0),textureSize(t,0)-1),0).rgb;}
  void main(){ivec2 p=ivec2(gl_FragCoord.xy)*k;vec3 c=vec3(0.);for(int y=0;y<k;y++)for(int x=0;x<k;x++)c+=q(p+ivec2(x,y));c/=float(k*k);vec3 s=c,w=vec3(1.);
   for(int i=0;i<20;i++){float a=float(i)*2.39996,r=1.2+float(i)*.36;vec3 v=q(p+ivec2(round(vec2(cos(a),sin(a))*r*float(k))));vec3 m=step(abs(v-c),vec3(2.2/255.));s+=v*m;w+=m;}
   o=vec4(s/w,1.);}`));g.linkProgram(p);if(!g.getProgramParameter(p,g.LINK_STATUS))throw Error(g.getProgramInfoLog(p));
  const P=[g.TEXTURE_MIN_FILTER,g.TEXTURE_MAG_FILTER,g.TEXTURE_WRAP_S,g.TEXTURE_WRAP_T],set=f=>P.forEach((q,i)=>g.texParameteri(g.TEXTURE_2D,q,i<2?f:g.CLAMP_TO_EDGE));
  const src=g.createTexture();g.activeTexture(g.TEXTURE0);g.bindTexture(g.TEXTURE_2D,src);g.pixelStorei(g.UNPACK_FLIP_Y_WEBGL,false);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);g.pixelStorei(g.UNPACK_COLORSPACE_CONVERSION_WEBGL,g.NONE);g.texImage2D(g.TEXTURE_2D,0,g.RGBA8,g.RGBA,g.UNSIGNED_BYTE,img);set(g.NEAREST);
  const dst=g.createTexture();g.bindTexture(g.TEXTURE_2D,dst);g.texStorage2D(g.TEXTURE_2D,1,g.RGB10_A2,size,size);set(g.LINEAR);
  const fb=g.createFramebuffer();g.bindFramebuffer(g.FRAMEBUFFER,fb);g.framebufferTexture2D(g.FRAMEBUFFER,g.COLOR_ATTACHMENT0,g.TEXTURE_2D,dst,0);g.disable(g.DEPTH_TEST);g.disable(g.BLEND);g.disable(g.CULL_FACE);g.disable(g.SCISSOR_TEST);g.viewport(0,0,size,size);g.bindTexture(g.TEXTURE_2D,src);g.useProgram(p);g.uniform1i(g.getUniformLocation(p,'t'),0);g.uniform1i(g.getUniformLocation(p,'k'),Math.max(1,n/size|0));const va=g.createVertexArray();g.bindVertexArray(va);g.drawArrays(g.TRIANGLES,0,3);
  g.bindVertexArray(null);g.deleteVertexArray(va);g.bindFramebuffer(g.FRAMEBUFFER,null);g.deleteFramebuffer(fb);g.deleteTexture(src);g.deleteProgram(p);img.close&&img.close();R.resetState();const T=new THREE.Texture();T.flipY=false;T.generateMipmaps=false;const q=R.properties.get(T);q.__webglTexture=dst;q.__webglInit=true;q.__version=0;return T}
// ---------------------------------------------------------------- shaders
const COMMON=`precision highp float;precision highp int;precision highp sampler2D;precision highp sampler2DArray;precision mediump sampler3D;precision highp sampler2DShadow;
#define texture2D texture
#define varying in
#define saturate(a) clamp(a,0.,1.)
#define PI 3.14159265
`;
const TM=`uniform float uExp,uTM;uniform mat3 uWB;uniform sampler3D tLUT;
vec3 show0(vec3 c){c=max(uWB*(c*uExp),vec3(0.));vec3 x=clamp((log2(max(c,vec3(1e-7))/.18)+10.)/16.5,0.,1.);return texture(tLUT,(x*39.+.5)/40.).rgb;}
vec3 show(vec3 c){ if(uTM<.5) return min(c,vec3(60.));
 c=max(uWB*(c*uExp),vec3(0.)); vec3 x=clamp((log2(max(c,vec3(1e-7))/.18)+10.)/16.5,0.,1.); c=texture(tLUT,(x*39.+.5)/40.).rgb;
 float n=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5; return c+n/255.;}
`;
const VS=COMMON+`in vec3 position;in vec4 normal;in vec4 aux;
uniform mat4 modelMatrix,viewMatrix,projectionMatrix;uniform sampler2D tPal;
#ifdef LM
in vec2 uv; out vec2 vLm;
#else
in vec4 colA,colB; out vec3 vA,vB;
#endif
out vec3 vP,vW,vN,vNl; flat out vec4 m0,m1,m2,m3,m4,m5; flat out vec2 vOff;
void main(){int i=int(aux.x+.5);m0=texelFetch(tPal,ivec2(0,i),0);m1=texelFetch(tPal,ivec2(1,i),0);m2=texelFetch(tPal,ivec2(2,i),0);m3=texelFetch(tPal,ivec2(3,i),0);m4=texelFetch(tPal,ivec2(4,i),0);m5=texelFetch(tPal,ivec2(5,i),0);
 vOff=aux.yz/255.; vP=position; vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; vNl=normal.xyz; vN=mat3(modelMatrix)*normal.xyz;
#ifdef LM
 vLm=uv;
#else
 vA=colA.rgb;vB=colB.rgb;
#endif
 gl_Position=projectionMatrix*viewMatrix*w;}`;
const FS=COMMON+`#define ENVMAP_TYPE_CUBE_UV
#define CUBEUV_TEXEL_WIDTH uCT.x
#define CUBEUV_TEXEL_HEIGHT uCT.y
#define CUBEUV_MAX_MIP uCT.z
uniform float uDoll;uniform vec3 uCT;
#include <cube_uv_reflection_fragment>
`+TM+`in vec3 vP,vW,vN,vNl; flat in vec4 m0,m1,m2,m3,m4,m5; flat in vec2 vOff;
#ifdef LM
in vec2 vLm; uniform sampler2D tLA,tLB;
#else
in vec3 vA,vB;
#endif
uniform sampler2DArray tTile,tBig,tPic;uniform sampler2D tEnv,tNoise;uniform sampler2DShadow tShadow;uniform mat4 uSM;
uniform vec3 uSkyT,uCam,uSunDir,uSunCol,uSkyCol,uBox0,uBox1,uEnvP,uMean;uniform float uLamp,uWest,uEast,uEnvOn,uClip,uSunOn,uSunR,uOut,uFade,uFog;uniform vec3 uHor,uAnti;
vec3 back(vec3 d){return mix(vec3(.047,.043,.075),vec3(.125,.112,.178),.5+.5*d.z);}
uniform vec2 uSh;uniform mat4 modelMatrix;
out vec4 outC;
vec3 dec(vec3 c){return c*c*c*${'MX'}.;}
vec3 tile(vec3 p,vec3 px,vec3 py,int ax){int g=int(m2.z+.5);ivec2 q=ax==0?ivec2(1,2):ax==1?ivec2(0,2):ivec2(0,1);
 if(g>0&&g-1!=ax) q=ivec2(3-ax-(g-1),g-1);
 if(m2.x>2.5){vec2 u=(vec2(p[q.x],p[q.y])-m3.yz)*m4.xy; return textureGrad(tPic,vec3(u.x,1.-u.y,m2.y),vec2(px[q.x],px[q.y])*m4.xy,vec2(py[q.x],py[q.y])*m4.xy).rgb;}
 vec2 u=vec2(p[q.x],p[q.y])*m2.w,dx=vec2(px[q.x],px[q.y])*m2.w,dy=vec2(py[q.x],py[q.y])*m2.w; float L=m2.y;
 if(m2.x>1.5){vec2 w=mod(u+1.,4.);w=mix(w,4.-w,step(2.,w));w=clamp(w,0.,1.9999);vec2 c=floor(w);L+=c.x+2.*c.y;u=w-c;return textureGrad(tBig,vec3(u.x,1.-u.y,L),dx,dy).rgb;}
 u+=vOff*8.; return textureGrad(tTile,vec3(u.x,1.-u.y,L-float(NBIG)),dx,dy).rgb;}
float sh(vec3 w,vec3 n){vec4 s=uSM*vec4(w+n*.07,1.);vec3 c=s.xyz;if(c.x<0.||c.y<0.||c.x>1.||c.y>1.)return 1.;float t=1./float(textureSize(tShadow,0).x),r=0.;
 #ifdef LOWQ
 r=texture(tShadow,c+vec3(-.7*t,-.7*t,0.))+texture(tShadow,c+vec3(.7*t,-.7*t,0.))+texture(tShadow,c+vec3(-.7*t,.7*t,0.))+texture(tShadow,c+vec3(.7*t,.7*t,0.));return r*.25;
 #else
 for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)r+=texture(tShadow,c+vec3(float(i)*1.3*t,float(j)*1.3*t,0.));return r/9.;
 #endif
}
void main(){
 #ifdef CLIP
 if(vW.z>uClip)discard;
 #elif defined(HOLE)
 if(vW.x<20.45&&vW.y<37.1&&(vW.x>12.1&&vW.y>22.||vW.x>13.85&&vW.y>15.95))discard;
 #endif
 vec3 N=normalize(vN),Nl=normalize(vNl),V=normalize(uCam-vW),vd=-V,px=dFdx(vP),py=dFdy(vP),an=abs(Nl);int ax=an.x>an.y?(an.x>an.z?0:2):(an.y>an.z?1:2);
 #if defined(CAP)&&defined(CLIP)&&!defined(DS)
 if(!gl_FrontFacing){outC=vec4(mix(vec3(.17,.14,.12),back(vd),uFade),1.);return;}
 #endif
 #ifdef DS
 if(dot(N,V)<-.12)N=-N;
 #endif
 vec3 alb=m0.rgb; if(m2.x>.5) alb=tile(vP,px,py,ax);
 float rough=m0.a,metal=m1.a;
 if(m5.x>0.){ivec2 q=ax==0?ivec2(1,2):ax==1?ivec2(0,2):ivec2(0,1);float f=m5.y*.3048/64.;vec2 u=vec2(vP[q.x],vP[q.y])*f;vec2 n=textureGrad(tNoise,u,vec2(px[q.x],px[q.y])*f,vec2(py[q.x],py[q.y])*f).rg-.5;vec3 d=vec3(0.);d[q.x]=n.x;d[q.y]=n.y;N=normalize(N-mat3(modelMatrix)*d*m5.x*1.1);alb*=1.+(n.x+n.y)*m5.x*.35;}
 #ifdef LM
 vec2 l=vec2(vLm.x,1.-vLm.y);vec3 A=dec(texture(tLA,l).rgb),B=dec(texture(tLB,l).rgb);
 #else
 vec3 A=dec(vA),B=dec(vB);
 #endif
 vec3 irr=A*uLamp+uSkyCol*uSkyT*B.r+uSunCol*(uWest*B.g+uEast*B.b);
 #if defined(CAP)&&defined(CLIP)
 irr=max(irr,vec3(.15,.13,.115)*uDoll);
 #endif
 float NoV=max(dot(N,V),.001);vec3 F0=mix(vec3(.04),alb,metal);
 vec3 col=alb*(1.-metal)*irr;
 if(m4.z>0.){float q=m4.z*(uSh.x+uSh.y*pow(1.-NoV,2.5)); col=col*(1.-q*.6)+irr*q;}
 float nl=dot(N,uSunDir);
 if(uSunOn*uSunR>.5&&nl>0.){float s=sh(vW,normalize(vN)); if(s>0.){vec3 hv=normalize(V+uSunDir);float r4=max(rough*rough,.03);r4*=r4;float nh=max(dot(N,hv),0.),dn=nh*nh*(r4-1.)+1.;float D=min(r4/(PI*dn*dn),8.);col+=s*nl*uSunCol*7.*(alb*(1.-metal)/PI+F0*D*.22);}}
 vec3 e=uMean*uLamp*.4+uSkyCol*.06;
 if(uEnvOn>.5){vec3 rd=reflect(-V,N);vec3 ir=1./(rd+vec3(1e-5));vec3 t1=(uBox0-vW)*ir,t2=(uBox1-vW)*ir,tm=max(t1,t2);float t=max(min(min(tm.x,tm.y),tm.z),0.);vec3 d=(vW+rd*t)-uEnvP;
  e=textureCubeUV(tEnv,d,rough).rgb;vec4 k0=vec4(-1.,-.0275,-.572,.022),k1=vec4(1.,.0425,1.04,-.04),r=rough*k0+k1;float a4=min(r.x*r.x,exp2(-9.28*NoV))*r.x+r.y;vec2 ab=vec2(-1.04,1.04)*a4+r.zw;
  float oc=1.;
  #ifndef TR
  oc=saturate(dot(irr,vec3(.3,.6,.1))/max(dot(uMean*uLamp+uSkyCol*.3,vec3(.3,.6,.1))*.55,.004));oc=mix(oc,1.,metal*.6);
  #endif
  vec3 sp=e*(F0*ab.x+ab.y)*oc; if(m4.w>0.) sp+=e*(.04+.96*pow(1.-NoV,5.))*m4.w*oc*.6; col+=sp;
 } else if(metal>.5) col+=alb*irr*.8;
 col+=m1.rgb*uLamp;
 #ifndef TR
 if(uFog>0.)col=mix(col,mix(uHor,uAnti,smoothstep(.35,-.5,dot(vd,uSunDir)))*.7,1.-exp(-length(uCam-vW)*uFog));
 #endif
 #ifdef TR
 // glass is drawn twice: first it filters what is behind it, then its reflection is added. Both are worked out in display light.
 float kd=m5.w,cov=0.; vec3 tint=m0.rgb,T=vec3(1.),C=vec3(0.),K=vec3(0.); float uo=vW.x>12.95&&vW.y>54.9?.5:uOut; vec3 bg=uMean*uLamp*.3+uSkyCol*uo; e=mix(vec3(dot(e,vec3(.3,.6,.1))),e,.7);
 if(kd<.5){T=tint*(1.-m5.z);C=e*m5.z*.75;}
 else if(kd<1.5){cov=.5;K=tint*(uMean*uLamp*1.1+uSkyCol*uOut*.4)+m1.rgb*uLamp*1.6+e*.1;}
 else if(kd<2.5){float od=0.;
 #ifndef CAP
 od=step(uCam.y,-.25)+step(51.95,uCam.y);
 #endif
 float nv=abs(dot(N,V));cov=1.-pow(mix(.34,.56,od),1./max(nv,mix(.45,.16,od)));K=mix(1.,.62+.5*nv,od)*tint*(uMean*uLamp*.45+(uSkyCol*.9+uSunCol*max(uWest,uEast)*.9)*uOut*2.);}
 else{float f=m5.z+.6*pow(1.-NoV,4.);T=tint*(1.-f*.9);C=e*f*.55;}
 #ifdef MUL
 if(cov>0.){outC=vec4(1.);return;}
 outC=vec4(mix(uTM>.5?pow(T,vec3(.43)):T,vec3(1.),uFade),1.);
 #else
 if(cov>0.){K*=.72+.28*NoV;outC=vec4(mix(uTM>.5?show0(K):K,back(vd),uFade)*cov,cov);return;}
 if(uTM>.5){vec3 b0=show0(bg*T);outC=vec4(max(show0(bg*T+C)-b0,0.)*(1.-uFade),0.);}else outC=vec4(C,0.);
 #endif
 #else
 outC=vec4(uFade>0.?mix(show(col),back(vd),uFade):show(col),1.);
 #endif
}`;
const DVS=COMMON+`in vec3 position;uniform mat4 modelMatrix,viewMatrix,projectionMatrix;void main(){gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(position,1.);}`;
const DFS=COMMON+`out vec4 o;void main(){o=vec4(1.);}`;
// sky + street
const SVS=COMMON+`in vec3 position;out vec3 vD;uniform mat4 viewMatrix,projectionMatrix;uniform vec3 uCam;void main(){vD=position;vec4 p=projectionMatrix*viewMatrix*vec4(uCam+position*900.,1.);gl_Position=p.xyww;}`;
const SFS=COMMON+TM+`in vec3 vD;out vec4 o;uniform vec3 uSunDir,uZen,uHor,uAnti,uGlow,uSunCol;uniform float uStar,uDoll;
float hs(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+vec2(1,1)),f.x),f.y);}
void main(){vec3 d=normalize(vD);vec3 bk=mix(vec3(.047,.043,.075),vec3(.125,.112,.178),.5+.5*d.z);if(uDoll>.995){o=vec4(bk,1.);return;}
 float h=max(d.z,0.);vec3 hr=mix(uHor,uAnti,smoothstep(.35,-.5,dot(d,uSunDir)));vec3 c=mix(hr,uZen,pow(h,.45));float s=max(dot(d,uSunDir),0.);c+=uGlow*(pow(s,6.)*.35+pow(s,60.)*.8)*(1.-h*.6);if(uStar>-.5)c+=uSunCol*smoothstep(.9996,.99985,s)*90.;
 if(d.z>.015){vec2 q=d.xy/(d.z+.12)*1.1;float f=0.,a=.5;mat2 m=mat2(1.6,1.2,-1.2,1.6);q*=vec2(.55,1.25);for(int i=0;i<5;i++){f+=a*vn(q);q=m*q;a*=.5;}float k=smoothstep(.46,.78,f)*smoothstep(.015,.16,d.z)*.62;c=mix(c,hr*1.18+uGlow*.25*pow(s,3.),k);}
 if(uStar>0.){vec3 q=floor(d*190.);float r=fract(sin(dot(q,vec3(12.1,78.2,37.7)))*43758.5);c+=vec3(.9,.95,1.)*step(.9982,r)*uStar*.06*smoothstep(.02,.25,d.z);}
 o=vec4(mix(show(c),bk,uDoll),1.);}`;
const PVS=COMMON+`in vec3 position;in vec2 uv;out vec2 vU;uniform mat4 modelMatrix,viewMatrix,projectionMatrix;void main(){vU=uv;gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(position,1.);}`;
const PFS=COMMON+TM+`in vec2 vU;out vec4 o;uniform sampler2D tP,tN;uniform vec3 uTint;uniform float uNight;void main(){vec4 c=texture(tP,vU);vec3 k=c.rgb*1.866*uTint+vec3(1.,.66,.34)*pow(texture(tN,vU).r,1.6)*uNight*1.6;o=vec4(show(k),c.a);}`;
const MVS=COMMON+`in vec3 position;uniform mat4 modelMatrix,viewMatrix,projectionMatrix,uTMx;out vec4 vU;void main(){vU=uTMx*vec4(position,1.);gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(position,1.);}`;
const MFS=COMMON+TM+`in vec4 vU;out vec4 o;uniform sampler2D tR;uniform float uHas;uniform vec3 uFlat;void main(){vec3 c=uHas>.5?textureProj(tR,vU).rgb*vec3(.86,.87,.86):uFlat;o=vec4(show(c),1.);}`;
const CVS=COMMON+`in vec3 position;in vec3 color;uniform mat4 modelMatrix,viewMatrix,projectionMatrix;out vec3 vC;void main(){vC=color;gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(position,1.);}`;
const CFS=COMMON+`in vec3 vC;out vec4 o;void main(){o=vec4(vC,1.);}`;
// the picture on the theatre screen, shown as it is, like a lit display
const QVS=COMMON+`in vec3 position;in vec2 uv;uniform mat4 modelMatrix,viewMatrix,projectionMatrix;out vec2 vU;void main(){vU=uv;gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(position,1.);}`;
const QFS=COMMON+`in vec2 vU;uniform sampler2D tS;uniform float uK;out vec4 o;void main(){o=vec4(texture(tS,vU).rgb*uK,1.);}`;

const L3=c=>c[0]*.2126+c[1]*.7152+c[2]*.0722;
function raw(vs,fs,u,o={}){return new THREE.RawShaderMaterial(Object.assign({glslVersion:THREE.GLSL3,vertexShader:vs,fragmentShader:fs,uniforms:u},o))}
// see-through materials: [mirror share, kind, tint, roughness]  kinds: 0 pane, 1 milky, 2 sheer curtain, 3 drinking glass
const TRK={glass:[.06,0,[1,1,1],.02],smokel:[.07,0,[.8,.73,.65],.02],smoke:[.08,0,[.5,.4,.31],.02],frost:[.25,0,[.85,.88,.88],.4],sheer:[.6,2,[.9,.84,.75],.9],glass2:[.04,3,[.97,.98,.98],.03],cgl:[.5,1,[.9,.8,.65],.06]};

// one packed mesh -> browser geometry
function geom(D,[id,kind,nv,ni,off,ps],HH){let o=off;const pl=(n,b)=>{const a=new Uint32Array(n);for(let k=0;k<b;k++){const s=8*k;for(let i=0;i<n;i++)a[i]|=D[o+i]<<s;o+=n}return a},zz=v=>(v>>>1)^-(v&1),PS=ps||HH.PS;
    const ix=pl(ni,3),I=nv>65535?new Uint32Array(ni):new Uint16Array(ni);let p=0;for(let i=0;i<ni;i++){p+=zz(ix[i]);I[i]=p}
    const P=new Float32Array(nv*3);for(let c=0;c<3;c++){const a=pl(nv,3);let q=0;for(let i=0;i<nv;i++){q+=zz(a[i]);P[i*3+c]=HH.P0[c]+q*PS}}
    const N=new Int8Array(nv*4);for(let c=0;c<3;c++){for(let i=0;i<nv;i++)N[i*4+c]=D[o+i]-128;o+=nv}
    const X=new Uint8Array(nv*4);for(let c=0;c<3;c++){for(let i=0;i<nv;i++)X[i*4+c]=D[o+i];o+=nv}
    const g=new THREE.BufferGeometry();g.setIndex(new THREE.BufferAttribute(I,1));g.setAttribute('position',new THREE.BufferAttribute(P,3));g.setAttribute('normal',new THREE.BufferAttribute(N,4,true));g.setAttribute('aux',new THREE.BufferAttribute(X,4,false));
    if(kind=='lm'){const a=pl(nv*2,2),u=new Uint16Array(nv*2);for(let i=0;i<nv;i++){u[i*2]=a[i];u[i*2+1]=a[nv+i]}g.setAttribute('uv',new THREE.BufferAttribute(u,2,true))}
    else{const A=new Uint8Array(nv*4),B=new Uint8Array(nv*4);if(kind[0]=='v'){for(const T of[A,B])for(let c=0;c<3;c++){for(let i=0;i<nv;i++)T[i*4+c]=D[o+i];o+=nv}}g.setAttribute('colA',new THREE.BufferAttribute(A,4,true));g.setAttribute('colB',new THREE.BufferAttribute(B,4,true))}
    g.computeBoundingSphere();g.computeBoundingBox();return g}
// door openings: direction, from, to, frame depth from, to
const DOORF=[['y',15.5,19,-.38,0],['y',22.37,26.12,11.38,12.12],['x',-3.25,.25,35.38,35.75],['y',37.75,41,-3.63,-3.25],['x',13.5,16.25,6.88,7.25],['x',13.13,15.87,44.88,45.25]];
async function loadAll(step){
  H=JSON.parse($('d-head').textContent);$('d-head').remove();HS=JSON.parse($('d-s_head').textContent);$('d-s_head').remove();if(HS.street){const C=['north','north-east','east','south-east','south','south-west','west','north-west'],cd=b=>C[Math.round((b%360+360)%360/45)%8],fr=cd(270+HS.street.turn),bk=cd(90+HS.street.turn);NAMES.fbal[0]=`Front balcony (${fr})`;NAMES.rbal[0]=`Rear balcony (${bk})`;$('mapdir').textContent=bk.split('-').map(w=>w[0].toUpperCase()).join('')+' ↑';$('mapdir').title=`Plan up is ${bk}, away from the street`;$('sunnote').append(` The front looks ${fr}. The streets, parks and mapped buildings around the house are from OpenStreetMap (© OpenStreetMap contributors, ODbL).`)}HT=JSON.parse($('d-t_head').textContent);$('d-t_head').remove();for(const p of HS.pal){if(p.n=='wlit')p.e=[.46,.27,.125];if(p.n=='wlit2')p.e=[.36,.225,.115];if(p.n=='wlit3')p.e=[.20,.245,.29];if(p.n=='wnl1')p.e=[.46,.27,.125];if(p.n=='wnl2')p.e=[.36,.225,.115];if(p.n=='wnl3')p.e=[.20,.245,.29]}if(HT.base!=H.pal.length+HS.pal.length)throw Error('The theatre colours are out of step');H.pal=H.pal.concat(HS.pal,HT.pal);H.rect.theatre=HT.rect.theatre;H.mean.theatre=HT.mean.theatre;H.nt=HS.nt;
  const cv=$('view');R=new THREE.WebGLRenderer({canvas:cv,antialias:!Q.has('noaa'),powerPreference:'high-performance',preserveDrawingBuffer:false});GL=R.getContext();R.autoClear=true;R.outputColorSpace=THREE.LinearSRGBColorSpace;R.toneMapping=THREE.NoToneMapping;R.info.autoReset=false;
  scene=new THREE.Scene();scene.matrixWorldAutoUpdate=true;
  const maxT=R.capabilities.maxTextureSize, lmS=(LOW||maxT<8192)?2048:4096;
  step(.04,'Opening the plans');await nextFrame();
  // ---- palette
  const NP=H.pal.length,pd=new Float32Array(8*NP*4),G={x:1,y:2,z:3};
  H.pal.forEach((p,i)=>{const s=(k,...v)=>v.forEach((q,j)=>pd[(i*8+k)*4+j]=q);const tk=TRK[p.n],c=tk?tk[2]:(p.c||[.5,.5,.5]);
    s(0,...c,tk?Math.max(tk[3],.05):Math.max(p.r??.5,.05));s(1,...(p.e||[0,0,0]),p.m||0);
    if(p.pic!==undefined)s(2,3,p.pic,0,1);else if(p.t!==undefined)s(2,p.big?2:1,p.t,G[p.g]||0,p.s);
    if(p.pic!==undefined){s(3,p.ax,p.o[0],p.o[1],0);s(4,p.ss[0],p.ss[1],0,0)}else s(4,0,0,p.sh||0,p.co||0);
    s(5,p.b||0,p.bs||0,tk?tk[0]:1,tk?tk[1]:0)});
  const pal=new THREE.DataTexture(pd,8,NP,THREE.RGBAFormat,THREE.FloatType);pal.needsUpdate=true;
  // ---- colour look table
  const lb=await inflate(b64('d-lut')),la=new Uint8Array(64000*4);for(let i=0;i<64000;i++){la[i*4]=lb[i*3];la[i*4+1]=lb[i*3+1];la[i*4+2]=lb[i*3+2];la[i*4+3]=255}
  const lut=new THREE.Data3DTexture(la,40,40,40);lut.format=THREE.RGBAFormat;lut.minFilter=lut.magFilter=THREE.LinearFilter;lut.needsUpdate=true;
  // ---- fabric grain
  const ns=256,hgt=new Float32Array(ns*ns),nd=new Uint8Array(ns*ns*4);let sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
  for(const[f,a]of[[64,1],[128,.7],[32,.5]]){const g=new Float32Array(f*f);for(let i=0;i<f*f;i++)g[i]=rnd();for(let y=0;y<ns;y++)for(let x=0;x<ns;x++){const u=x*f/ns,v=y*f/ns,i=u|0,j=v|0,s=u-i,t=v-j,q=(a,b)=>g[(b%f)*f+a%f];hgt[y*ns+x]+=a*((q(i,j)*(1-s)+q(i+1,j)*s)*(1-t)+(q(i,j+1)*(1-s)+q(i+1,j+1)*s)*t)}}
  for(let y=0;y<ns;y++)for(let x=0;x<ns;x++){const h=(a,b)=>hgt[((b+ns)%ns)*ns+(a+ns)%ns],k=(y*ns+x)*4;nd[k]=clamp(127.5+(h(x+1,y)-h(x-1,y))*110,0,255);nd[k+1]=clamp(127.5+(h(x,y+1)-h(x,y-1))*110,0,255);nd[k+3]=255}
  const noise=new THREE.DataTexture(nd,ns,ns);noise.wrapS=noise.wrapT=THREE.RepeatWrapping;noise.generateMipmaps=true;noise.minFilter=THREE.LinearMipmapLinearFilter;noise.magFilter=THREE.LinearFilter;noise.needsUpdate=true;
  step(.08,'Unrolling rugs and wood');await nextFrame();
  const ts=LOW?512:1024,ids=[];for(let i=0;$('d-tile'+i);i++)ids.push('d-tile'+i);
  const big=await layers(ids.slice(0,2),ts,4,8,true),tile=await layers(ids.slice(2),ts,4,H.nt-8,true,true);step(.3,'Hanging the pictures');await nextFrame();
  const pic=await layers(['d-pics'],LOW?256:512,H.np,H.np,true);step(.36,'Switching on the lights');await nextFrame();
  const lA=smoothMap(await bmp('d-lmA'),lmS);step(.48);await nextFrame();
  const lB=smoothMap(await bmp('d-lmB'),Math.min(lmS,2048));step(.58,'Placing the furniture');await nextFrame();
  const tA=smoothMap(await bmp('d-t_lmA'),lmS),tB=smoothMap(await bmp('d-t_lmB'),Math.min(lmS,2048));
  // ---- shared uniforms
  const SR=LOW?2048:4096,srt=new THREE.WebGLRenderTarget(SR,SR,{depthBuffer:true,minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter});srt.depthTexture=new THREE.DepthTexture(SR,SR,THREE.UnsignedIntType);srt.depthTexture.compareFunction=THREE.LessEqualCompare;srt.depthTexture.minFilter=srt.depthTexture.magFilter=THREE.LinearFilter;
  R.setRenderTarget(srt);R.clear();R.setRenderTarget(null);
  const V3=(...a)=>({value:new THREE.Vector3(...a)}),F1=v=>({value:v});
  U={uSh:{value:new THREE.Vector2(.14,.5)},uExp:F1(1),uTM:F1(1),uWB:{value:new THREE.Matrix3()},tLUT:F1(lut),tPal:F1(pal),tLA:F1(lA),tLB:F1(lB),tTile:F1(tile),tBig:F1(big),tPic:F1(pic),tNoise:F1(noise),tShadow:F1(srt.depthTexture),uSM:{value:new THREE.Matrix4()},uCam:V3(),uSunDir:V3(0,0,1),uSunCol:V3(1,1,1),uSkyCol:V3(1,1,1),uWest:F1(0),uEast:F1(0),uEnvOn:F1(1),uClip:F1(99),uSunOn:F1(1),uZen:V3(),uHor:V3(),uGlow:V3(),uStar:F1(0),uDoll:F1(0),uTint:V3(1,1,1),uNight:F1(0),uAnti:V3(),uFog:F1(0),srt,SR};
  // ---- rooms
  const BX={};for(const r of[...H.rooms,'theatre']){const q=H.rect[r]||[-60,60,-40,100];BX[r]=q}
  const ZT={stairs:H.RS,lift:8,fbal:11,rbal:11,ext:40};
  for(const r of[...H.rooms,'stairs_cp','theatre']){const q=BX[r]||BX.stairs,g=new THREE.Group();g.name=r;scene.add(g);const out=r=='fbal'||r=='rbal'||r=='ext',zt=ZT[r]||9.4,m=H.mean[r]||H.mean.stairs;
    const u={uFade:F1(0),uLamp:F1(1),uSunR:F1(r.startsWith('stairs')||r=='lift'?0:1),uOut:F1({theatre:.12,bed1:.5,bed2:.5,kitchen:.5,dress1:.5,fbal:.16,rbal:.16,wash:.4,ext:.4}[r]||.02),tEnv:F1(null),uCT:V3(1/768,1/1024,8),uMean:V3(...m.lamp),uSkyT:V3(...(L3(m.sky)>.012?m.sky.map(v=>v/L3(m.sky)):[1,1,1])),uBox0:V3(q[0]-(out?60:0),q[2]-(out?60:0),out?-14:(r=='stairs'?-H.RS:0)),uBox1:V3(q[1]+(out?60:0),q[3]+(out?60:0),r=='stairs'?H.RS*2:out?60:zt),uEnvP:V3((q[0]+q[1])/2,(q[2]+q[3])/2,r=='lift'?4.5:5)};
    if(r=='kitchen')u.uEnvP.value.set(-6,10,5);if(r=='fbal')u.uEnvP.value.set(5,-3.2,5);if(r=='rbal')u.uEnvP.value.set(4,53.6,5);if(r=='stairs')u.uEnvP.value.set(16.2,24.6,5);if(r=='theatre'){u.tLA=F1(tA);u.tLB=F1(tB);u.uEnvP.value.set(.8,44,5)}
    const all=Object.assign({},U,u),def=LOW?{LOWQ:1,NBIG:8}:{NBIG:8};if(r=='theatre')def.CAP=1;
    const mats=all=>({lm:raw(VS,FS.replace('MX.',H.mx+'.'),all,{defines:{...def,LM:1}}),vc:raw(VS,FS.replace('MX.',H.mx+'.'),all,{defines:{...def}}),tr:raw(VS,FS.replace('MX.',H.mx+'.'),all,{defines:{...def,TR:1,MUL:1},transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.CustomBlending,blendSrc:THREE.ZeroFactor,blendDst:THREE.SrcColorFactor,blendSrcAlpha:THREE.ZeroFactor,blendDstAlpha:THREE.OneFactor}),ta:raw(VS,FS.replace('MX.',H.mx+'.'),all,{defines:{...def,TR:1},transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,blendSrcAlpha:THREE.ZeroFactor,blendDstAlpha:THREE.OneFactor})});
    ROOM[r]={id:r,g,u,rect:q,mean:m,lampT:1,env:null,dirty:true,...mats(all)};if(OPEN4.includes(r))ROOM[r].x4=mats({...all,tLA:F1(tA),tLB:F1(tB)})}
  ROOM.stairs_cp.u.tEnv=ROOM.stairs.u.tEnv;for(const k of['lm','vc','tr','ta'])Object.assign(ROOM.stairs_cp[k].uniforms,{tEnv:ROOM.stairs.u.tEnv,uLamp:ROOM.stairs.u.uLamp,uMean:ROOM.stairs.u.uMean});
  // ---- geometry
  const D=await inflate(b64('d-geo'));step(.66);await nextFrame();
  const add=(gr,kind,geo,rm)=>{const m=new THREE.Mesh(geo,rm[kind]);m.renderOrder=kind=='tr'?10:0;gr.add(m);if(kind=='tr'){const a=new THREE.Mesh(geo,rm.ta);a.renderOrder=10;m.add(a)}return m};
  let cnt=0;
  for(const G of H.groups){const[id,kind]=G,g=geom(D,G,H);
    if(ROOM[id]){const m=add(ROOM[id].g,kind,g,ROOM[id]);if(ROOM[id].x4)m.userData.f4=false;if(id=='stairs'||id=='stairs_cp')for(const s of[-1,1]){const k=add(ROOM[id].g,kind,g,ROOM[id]);k.position.z=s*H.RS;k.userData.copy=1}if(id=='stairs_cp')m.visible=false}
    else{const d=H.mv[id];let M=MOV[id];if(!M){M=MOV[id]={id,...d,g:new THREE.Group(),open:0,want:0,ms:[]};M.g.matrixAutoUpdate=false;(d.kind=='door'||d.kind=='lift'?scene:ROOM[d.room].g).add(M.g)}M.ms.push(add(M.g,kind,g,ROOM[d.room]))}
    if(++cnt%40==0){step(.66+.14*cnt/H.groups.length);await nextFrame()}}
  // ---- the 4th floor: the home theatre in place of Bedroom-2, Dressing room 2, the store and the washing area, and the open living room, kitchen and lounge
  // (shown instead of the usual ones on that floor only); the picture on the theatre's 150 inch screen
  {const DT=await inflate(b64('d-t_geo'));for(const G of HT.groups){const r=ROOM[G[0]];if(G[0]=='theatre')add(r.g,G[1],geom(DT,G,H),r);else{const m=add(r.g,G[1],geom(DT,G,H),r.x4);m.userData.f4=true;m.visible=false}}
   const x=-10.61,y0=39.85,y1=50.75,z0=2.085,z1=8.215,sg=new THREE.BufferGeometry();sg.setIndex([0,1,2,0,2,3]);sg.setAttribute('position',new THREE.Float32BufferAttribute([x,y0,z0,x,y1,z0,x,y1,z1,x,y0,z1],3));sg.setAttribute('uv',new THREE.Float32BufferAttribute([0,1,1,1,1,0,0,0],2));
   const sm=new THREE.Mesh(sg,raw(QVS,QFS,{tS:{value:tex2(await bmp('d-t_scr'),{mip:true,an:4,srgb:false})},uK:{value:.92}},{polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-4}));ROOM.theatre.g.add(sm);U.screen=sm}
  for(const m of Object.values(MOV)){m.box=new THREE.Box3();for(const k of m.ms)m.box.union(k.geometry.boundingBox);m.c=m.box.getCenter(new THREE.Vector3());
    m.gone4=m.label=='Store door'||NOK4.has(m.label)||m.room=='bed1'&&m.label!='Balcony door'||m.room=='kitchen'&&m.kind=='cab'&&m.c.x>-1.9&&m.c.z>4.5;   // not on the 4th floor: Bedroom-1 furniture, its door and Bedroom-2's, the wall cupboards over the peninsula
    if(m.kind=='door'&&m.t=='hinge'&&m.label!='Shower door'&&!m.site){const D=DOORF.map(d=>[Math.hypot((d[0]=='y'?(d[3]+d[4])/2:(d[1]+d[2])/2)-m.c.x,(d[0]=='y'?(d[1]+d[2])/2:(d[3]+d[4])/2)-m.c.y),d]).sort((a,b)=>a[0]-b[0])[0][1],[ax,a0,a1,f0,f1]=D,l=a0+.1,r=a1-.1,p=ax=='y'?m.c.x:m.c.y,u=f0+.015,v=f1-.015,t=7.07,z=-.012,P=[],Qd=(...c)=>{for(const i of[0,1,2,0,2,3]){const[s,d,h]=c[i];P.push(ax=='y'?d:s,ax=='y'?s:d,h)}};
      Qd([l,p,z],[r,p,z],[r,p,t],[l,p,t]);Qd([l,u,z],[l,v,z],[l,v,t],[l,u,t]);Qd([r,u,z],[r,v,z],[r,v,t],[r,u,t]);Qd([l,u,t],[r,u,t],[r,v,t],[l,v,t]);Qd([l,f0-.012,z],[r,f0-.012,z],[r,f1+.012,z],[l,f1+.012,z]);
      const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(P),3));g.setAttribute('color',new THREE.BufferAttribute(new Float32Array(P.length).fill(.045).map((q,i)=>i<P.length-18?q:[.2,.15,.11][i%3]),3));m.blk=new THREE.Mesh(g,raw(CVS,CFS,{},{side:THREE.DoubleSide}));m.blk.updateMatrixWorld();scene.add(m.blk)}}
  // ---- sky and street
  const sky=new THREE.Mesh(new THREE.SphereGeometry(1,32,20),raw(SVS,SFS,U,{side:THREE.BackSide,depthWrite:false}));sky.frustumCulled=false;sky.renderOrder=-5;scene.add(sky);U.sky=sky;
  U.pano={};for(const s of['w','e']){const sp=[];for(let i=0;i<=64;i++)for(let j=0;j<=24;j++){}
    const g=new THREE.BufferGeometry(),P=[],T=[],I=[],nx=64,ny=28,r=120,yc=s=='w'?-5.6:55.6;for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++){const lo=(-100+200*i/nx)*Math.PI/180,la=(-62+100*j/ny)*Math.PI/180,f=s=='w'?-1:1;P.push(4+r*Math.cos(la)*Math.sin(lo)*f,yc+r*Math.cos(la)*Math.cos(lo)*f,5.2+r*Math.sin(la));T.push(i/nx,1-j/ny)}
    for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const a=j*(nx+1)+i;I.push(a,a+1,a+nx+2,a,a+nx+2,a+nx+1)}g.setIndex(I);g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(T,2));
    const m=new THREE.Mesh(g,raw(PVS,PFS,{...U,tP:F1(null),tN:F1(null)},{side:THREE.DoubleSide,transparent:true,depthWrite:false}));m.renderOrder=-4;m.frustumCulled=false;m.material.depthTest=true;scene.add(m);U.pano[s]=m}
  await loadSite(step);step(.93,'Opening the curtains');await nextFrame();await setPano(1);
  // ---- mirrors
  U.mirrors=[];for(const q of H.mir){q.P=q.P.map(p=>p.map((v,i)=>v+q.n[i]*.065));const rr=ROOM[q.room].rect,c=q.P.reduce((a,p)=>a.map((v,i)=>v+p[i]/q.P.length),[0,0,0]),n=q.n;if((( rr[0]+rr[1])/2-c[0])*n[0]+((rr[2]+rr[3])/2-c[1])*n[1]<=0)continue;
    const g=new THREE.BufferGeometry(),I=[];for(let i=1;i<q.P.length-1;i++)I.push(0,i,i+1);g.setAttribute('position',new THREE.Float32BufferAttribute(q.P.flat(),3));g.setIndex(I);g.computeBoundingSphere();
    const m=new THREE.Mesh(g,raw(MVS,MFS,{...U,tR:F1(null),uTMx:{value:new THREE.Matrix4()},uHas:F1(0),uFlat:V3(.25,.22,.2)},{side:THREE.DoubleSide}));m.userData={n:new THREE.Vector3(...n),c:new THREE.Vector3(...c),room:q.room,r:g.boundingSphere.radius};
    if(q.mv&&MOV[q.mv])MOV[q.mv].g.add(m);else ROOM[q.room].g.add(m);U.mirrors.push(m)}
  // ---- dollhouse caps on cut walls
  {const mk=L=>{const P=[],C=[],I=[];for(const[a,b,c,d,mi,sh,mv]of L){if(mv&&H.mv[mv].kind!='cab')continue;const k=P.length/3,z=sh?8.0:7.99,p=H.pal[mi],col=sh?[.16,.13,.11]:(p.c||[.3,.25,.2]).map(v=>Math.pow(v*.5,1/2.2));P.push(a,c,z,b,c,z,b,d,z,a,d,z);for(let i=0;i<4;i++)C.push(...col);I.push(k,k+1,k+2,k,k+2,k+3)}
   const g=new THREE.BufferGeometry();g.setIndex(I);g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('color',new THREE.Float32BufferAttribute(C,3));const m=new THREE.Mesh(g,raw(CVS,CFS,{},{side:THREE.DoubleSide}));m.frustumCulled=false;return m};
   // 4th floor: no Bedroom-2, store or washing-area furniture, no walls round the store and washing area, the wall between Bedroom-2 and Dressing room 2 only from the toilet on,
   // and two new walls: the one that shuts the old washing area off the balcony, and the flat wall behind the screen
   const in2=(a,b,c,d)=>a>-3.3&&b<12.8&&c>35.7&&d<51.8||a>12.7&&b<20.2&&c>37.3&&d<44.95||a>-11.7&&b<-3.2&&c>35.7&&d<52.2,X4=[[-3.63,-3.25,35.75,37.75],[-3.63,-3.25,41.0,51.75],[-11.62,-3.63,45.75,46.12],[-3.63,-3.25,37.75,41.0]],
     inn=(q,a,b,c,d)=>q[0]>a-.01&&q[1]<b+.01&&q[2]>c-.01&&q[3]<d+.01,O4=[[-.38,0,0,19.0],[-.38,13.13,19.0,19.38],[-11.62,11.38,35.38,35.75]],F4=[[-.4,12.99,-.1,19.1],[-1.75,-.3,-.1,12.3],[-.4,10.9,19.38,19.8],[-11.1,11.4,35.2,35.4]],
     L4=H.caps.filter(q=>(q[5]||!in2(...q))&&!X4.some(w=>w.every((v,i)=>v==q[i]))&&!O4.some(w=>inn(q,...w))&&!(!q[5]&&F4.some(w=>inn(q,...w)))).map(q=>q[5]&&q[0]==12.75&&q[1]==13.13&&q[2]==40.5?[12.75,13.13,44.88,...q.slice(3)]:q).concat([[-11.25,-3.63,51.75,52.13,78,1,''],[-11.62,-11.0,35.75,51.75,78,1,'']]);
   U.caps=new THREE.Group();U.caps.add(mk(H.caps),mk(L4));U.caps.children[1].visible=false;U.caps.visible=false;scene.add(U.caps)}
  {const g=new THREE.PlaneGeometry(32.9,61);U.roof=new THREE.Mesh(g,raw(CVS,CFS,{},{side:THREE.DoubleSide}));U.roof.position.set(4.43,24.9,11.02);U.roof.visible=false;U.roof.updateMatrixWorld();scene.add(U.roof)}
  U.depthMat=raw(DVS,DFS,{},{side:THREE.DoubleSide,colorWrite:false,polygonOffset:true,polygonOffsetFactor:1.5,polygonOffsetUnits:4});
  U.pm=new THREE.PMREMGenerator(R);U.es=LOW?128:256;U.cubeRT=new THREE.WebGLCubeRenderTarget(U.es,{type:HALF,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter});U.cube=new THREE.CubeCamera(.3,400,U.cubeRT);scene.add(U.cube);
  U.mrt=new THREE.WebGLRenderTarget(LOW?512:1024,LOW?512:1024,{type:HALF,samples:LOW?0:4});U.mcam=new THREE.PerspectiveCamera();
  step(1,'Welcome home');await nextFrame()}

let panoFloor=0,panoC={};
async function setPano(f){if(panoFloor==f)return;panoFloor=f;for(const s of['w','e']){const u=U.pano[s].material.uniforms;for(const[k,q]of[['tP','pano_'],['tN','night_']]){const id=q+s+(f-1);if(!panoC[id]){let b=await createImageBitmap(new Blob([panoRaw(id)],{type:'image/webp'}),{colorSpaceConversion:'none',premultiplyAlpha:'none'});panoC[id]=tex2(LOW&&k=='tP'?b:b,{srgb:k=='tP',mip:k=='tP',an:4})}if(panoFloor==f)u[k].value=panoC[id]}}}
const panoD={};function panoRaw(id){return panoD[id]||(panoD[id]=b64('d-'+id))}

// ---------------------------------------------------------------- sun of Rohtak (28.8955 N, 76.6066 E, IST)
function sunAt(doy,hr){const r=Math.PI/180,g=2*Math.PI/365*(doy-1+(hr-12)/24),eq=229.18*(.000075+.001868*Math.cos(g)-.032077*Math.sin(g)-.014615*Math.cos(2*g)-.040849*Math.sin(2*g)),dc=.006918-.399912*Math.cos(g)+.070257*Math.sin(g)-.006758*Math.cos(2*g)+.000907*Math.sin(2*g)-.002697*Math.cos(3*g)+.00148*Math.sin(3*g);
  const ha=((hr*60+eq+4*76.6066-330)/4-180)*r,la=28.8955*r,sa=Math.sin(la)*Math.sin(dc)+Math.cos(la)*Math.cos(dc)*Math.cos(ha),al=Math.asin(sa),az=Math.atan2(-Math.sin(ha)*Math.cos(dc),Math.sin(dc)*Math.cos(la)-Math.cos(dc)*Math.sin(la)*Math.cos(ha));
  const am=az-(HS.street?HS.street.turn:0)*r;   // real street: the model's x runs along it, so its 'north' (-x) is turned by the street's bearing
  return{alt:al/r,az:((az/r)+360)%360,dir:new THREE.Vector3(-Math.cos(am)*Math.cos(al),Math.sin(am)*Math.cos(al),Math.sin(al))}}
const WARMTH=[[-8,[1,.35,.15],0],[-1,[1,.42,.18],0],[1,[1,.5,.24],.12],[5,[1,.62,.36],.45],[12,[1,.74,.5],.8],[23,[1,.82,.6],1],[40,[1,.9,.76],1.05],[90,[1,.94,.84],1.08]];
const SKYT=[[-14,[.18,.26,.6],.002],[-8,[.25,.35,.8],.01],[-4,[.45,.5,.95],.05],[0,[.85,.75,.9],.16],[5,[1,.9,.88],.38],[12,[1,.97,.95],.68],[25,[1,1,1],1],[90,[1,1,1],1.12]];
const ramp=(T,x)=>{if(x<=T[0][0])return[...T[0][1],T[0][2]];for(let i=1;i<T.length;i++)if(x<=T[i][0]){const t=(x-T[i-1][0])/(T[i][0]-T[i-1][0]);return[0,1,2].map(k=>lerp(T[i-1][1][k],T[i][1][k],t)).concat(lerp(T[i-1][2],T[i][2],t))}const l=T[T.length-1];return[...l[1],l[2]]};
const SUN={};
function setSun(alt,dir,ref){ // ref: fixed light of the still pictures
  SUN.alt=alt;SUN.dir=dir;SUN.ref=ref;const s=ramp(WARMTH,ref?23:alt),k=ramp(SKYT,ref?30:alt);const si=ref?1:s[3];
  U.uSunDir.value.copy(dir);U.uSunCol.value.set(s[0]*si,s[1]*si,s[2]*si);U.uSunOn.value=si>.01&&alt>-.5?1:0;U.uSkyCol.value.set(k[0]*k[3],k[1]*k[3],k[2]*k[3]);
  U.uWest.value=clamp(-dir.y/.858,0,1.1)/.843;U.uEast.value=clamp(dir.y/.858,0,1.1)/.843;SUN.sky=k[3];SUN.si=si;
  const d=smooth(-8,12,ref?30:alt),g=ref?.15:smooth(-9,0,alt)*(1-smooth(4,22,alt));
  U.uZen.value.set(lerp(.0015,.42,d),lerp(.003,.95,d),lerp(.011,2.1,d));U.uHor.value.set(lerp(.004,2.1,d)+g*1.1,lerp(.006,2.35,d)+g*.35,lerp(.016,2.6,d)-g*.2);const da=ref?d:smooth(-7,14,alt);U.uAnti.value.set(lerp(.004,2.1,da)+g*.075,lerp(.007,2.35,da)+g*.085,lerp(.022,2.6,da)+g*.21);U.uGlow.value.set(1.6,.75,.3).multiplyScalar((g*1.2+.12*d)*(ref?.3:1));U.uStar.value=ref?-1:1-smooth(-14,-5,alt);
  const t=Math.max(k[3]*.75+.25*si,.014);U.uTint.value.set(t*lerp(k[0],s[0],.45*g+.1),t*lerp(k[1],s[1],.45*g+.1),t*lerp(k[2],s[2],.45*g+.1));U.uNight.value=ref?0:1-smooth(-6,3,alt);U.shadowDirty=true;for(const r in ROOM)ROOM[r].dirty=true;for(const r in SITE)SITE[r].dirty=true}
const SC=new THREE.OrthographicCamera();
function renderShadow(){U.shadowDirty=false;if(U.uSunOn.value<.5)return;if(S.floor==0||S.mode=='ext')return siteShadow();const d=U.uSunDir.value,c=new THREE.Vector3(4.4,24.8,4.5);SC.up.set(0,0,1);SC.position.copy(c).addScaledVector(d,90);SC.lookAt(c);SC.updateMatrixWorld();const v=new THREE.Vector3();let X=0,Y=0;for(const x of[-12.5,21.3])for(const y of[-6.2,56])for(const z of[-.8,11.8]){v.set(x,y,z).applyMatrix4(SC.matrixWorldInverse);X=Math.max(X,Math.abs(v.x));Y=Math.max(Y,Math.abs(v.y))}
  SC.left=-X;SC.right=X;SC.top=Y;SC.bottom=-Y;SC.near=30;SC.far=150;SC.updateProjectionMatrix();
  const sv=siteHide();use4(S.floor);const hid=[];scene.traverse(o=>{if(o===U.sky||o===U.pano.w||o===U.pano.e||o===U.caps||(o.isMesh&&(o.material.transparent||o.userData.copy||o.material.vertexShader===MVS))){if(o.visible){hid.push(o);o.visible=false}}});const vs=Object.values(ROOM).map(r=>{const q=r.g.visible;r.g.visible=r.id!='stairs_cp'&&onF(r.id);return q});const mv=Object.values(MOV).map(m=>{const q=m.g.visible;m.g.visible=!m.site&&!gone4(m);return q});
  U.roof.visible=true;scene.overrideMaterial=U.depthMat;R.setRenderTarget(U.srt);R.clear();R.render(scene,SC);R.setRenderTarget(null);scene.overrideMaterial=null;U.roof.visible=false;
  hid.forEach(o=>o.visible=true);sv();Object.values(ROOM).forEach((r,i)=>r.g.visible=vs[i]);Object.values(MOV).forEach((m,i)=>m.g.visible=mv[i]);
  U.uSM.value.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(SC.projectionMatrix).multiply(SC.matrixWorldInverse)}
const BLACK=new THREE.DataTexture(new Uint8Array([0,0,0,255]),1,1);BLACK.needsUpdate=true;
function captureEnv(r,show){const fg=U.uFog.value;U.uFog.value=0; // small reflection cube of one room
  r.dirty=false;const vis=Object.values(ROOM).map(q=>q.g.visible);show(r.id);for(const m of U.mirrors){m.material.uniforms.uHas.value=0;const l=r.mean.lamp;m.material.uniforms.uFlat.value.set(l[0]*.35,l[1]*.35,l[2]*.35).multiplyScalar(r.u.uLamp.value+.15)}const e=U.uEnvOn.value,c=U.uCam.value.clone();U.uEnvOn.value=0;U.uTM.value=0;U.cube.position.copy(r.u.uEnvP.value);U.cube.updateMatrixWorld();U.uCam.value.copy(r.u.uEnvP.value);
  U.cube.update(R,scene);r.env=U.pm.fromCubemap(U.cubeRT.texture,r.env);r.u.tEnv.value=r.env.texture;const h=r.env.height,mm=Math.log2(h)-2;r.u.uCT.value.set(1/(3*Math.max(Math.pow(2,mm),112)),1/h,mm);
  U.uFog.value=fg;U.uEnvOn.value=e;U.uTM.value=1;U.uCam.value.copy(c);for(const m of U.mirrors)m.visible=true;Object.values(ROOM).forEach((q,i)=>q.g.visible=vis[i])}
// planar mirror (nearest one in view)
const _f=new THREE.Frustum(),_m=new THREE.Matrix4(),_v=new THREE.Vector3(),_p=new THREE.Plane();
function renderMirror(cam,doll){let best=null,bd=1e9;for(const m of U.mirrors){m.material.uniforms.uHas.value=0;m.material.uniforms.tR.value=null;const l=ROOM[m.userData.room].mean.lamp;m.material.uniforms.uFlat.value.set(l[0]*.35,l[1]*.35,l[2]*.35).multiplyScalar(ROOM[m.userData.room].u.uLamp.value+.15)}
  if(doll)return;_m.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);_f.setFromProjectionMatrix(_m);
  for(const m of U.mirrors){if(!ROOM[m.userData.room].g.visible||!m.visible)continue;_v.copy(cam.position).sub(m.userData.c);if(_v.dot(m.userData.n)<=.05)continue;if(!_f.intersectsSphere(m.geometry.boundingSphere))continue;const d=_v.length()/m.userData.r*(m.userData.room==U.room?1:5);if(d<bd){bd=d;best=m}}
  if(!best||cam.position.distanceTo(best.userData.c)/best.userData.r>15)return;const n=best.userData.n,c=best.userData.c,vc=U.mcam,view=c.clone().sub(cam.position).reflect(n).negate().add(c),rot=new THREE.Matrix4().extractRotation(cam.matrixWorld),look=new THREE.Vector3(0,0,-1).applyMatrix4(rot).add(cam.position),tg=c.clone().sub(look).reflect(n).negate().add(c);
  vc.position.copy(view);vc.up.set(0,1,0).applyMatrix4(rot).reflect(n);vc.lookAt(tg);vc.far=cam.far;vc.updateMatrixWorld();vc.projectionMatrix.copy(cam.projectionMatrix);
  const t=best.material.uniforms.uTMx.value;t.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(vc.projectionMatrix).multiply(vc.matrixWorldInverse).multiply(best.matrixWorld);
  _p.setFromNormalAndCoplanarPoint(n,c.clone().addScaledVector(n,.02)).applyMatrix4(vc.matrixWorldInverse);const cp=new THREE.Vector4(_p.normal.x,_p.normal.y,_p.normal.z,_p.constant),e=vc.projectionMatrix.elements,q=new THREE.Vector4((Math.sign(cp.x)+e[8])/e[0],(Math.sign(cp.y)+e[9])/e[5],-1,(1+e[10])/e[14]);cp.multiplyScalar(2/cp.dot(q));e[2]=cp.x;e[6]=cp.y;e[10]=cp.z+1;e[14]=cp.w;vc.projectionMatrixInverse.copy(vc.projectionMatrix).invert();
  const uc=U.uCam.value.clone();U.uCam.value.copy(vc.position);U.uTM.value=0;best.visible=false;R.setRenderTarget(U.mrt);R.clear();R.render(scene,vc);R.setRenderTarget(null);best.visible=true;U.uTM.value=1;U.uCam.value.copy(uc);best.material.uniforms.tR.value=U.mrt.texture;best.material.uniforms.uHas.value=1}
