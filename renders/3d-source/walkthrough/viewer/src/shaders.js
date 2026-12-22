// The GLSL programs that draw the house, the glass, the sky, the street views and the mirrors.

// shaders
const COMMON = `precision highp float;precision highp int;precision highp sampler2D;precision highp sampler2DArray;precision mediump sampler3D;precision highp sampler2DShadow;
#define texture2D texture
#define varying in
#define saturate(a) clamp(a,0.,1.)
#define PI 3.14159265
`;
const TM = `uniform float uExp,uTM;uniform mat3 uWB;uniform sampler3D tLUT;
vec3 show0(vec3 c){c=max(uWB*(c*uExp),vec3(0.));vec3 x=clamp((log2(max(c,vec3(1e-7))/.18)+10.)/16.5,0.,1.);return texture(tLUT,(x*39.+.5)/40.).rgb;}
vec3 show(vec3 c){ if(uTM<.5) return min(c,vec3(60.));
 c=max(uWB*(c*uExp),vec3(0.)); vec3 x=clamp((log2(max(c,vec3(1e-7))/.18)+10.)/16.5,0.,1.); c=texture(tLUT,(x*39.+.5)/40.).rgb;
 float n=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5; return c+n/255.;}
`;
const VS =
  COMMON +
  `in vec3 position;in vec4 normal;in vec4 aux;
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
const FS =
  COMMON +
  `uniform float uDoll,uEnvLod;uniform samplerCube tEnv;
// tEnv holds the room blurrier and blurrier, one step per mip level: rough surfaces read the blurry ones (same rule as three.js)
vec3 envAt(vec3 d,float rough){float r=saturate(rough);return textureLod(tEnv,d,uEnvLod*r*(2.-r)).rgb;}
` +
  TM +
  `in vec3 vP,vW,vN,vNl; flat in vec4 m0,m1,m2,m3,m4,m5; flat in vec2 vOff;
#ifdef LM
in vec2 vLm; uniform sampler2D tLA,tLB;
#else
in vec3 vA,vB;
#endif
uniform sampler2DArray tTile,tBig,tPic;uniform sampler2D tNoise;uniform sampler2DShadow tShadow;uniform mat4 uSM;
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
  e=envAt(d,rough);vec4 k0=vec4(-1.,-.0275,-.572,.022),k1=vec4(1.,.0425,1.04,-.04),r=rough*k0+k1;float a4=min(r.x*r.x,exp2(-9.28*NoV))*r.x+r.y;vec2 ab=vec2(-1.04,1.04)*a4+r.zw;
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
const DVS =
  COMMON +
  `in vec3 position;uniform mat4 modelMatrix,viewMatrix,projectionMatrix;void main(){gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(position,1.);}`;
const DFS = COMMON + `out vec4 o;void main(){o=vec4(1.);}`;
// sky + street
const SVS =
  COMMON +
  `in vec3 position;out vec3 vD;uniform mat4 viewMatrix,projectionMatrix;uniform vec3 uCam;void main(){vD=position;vec4 p=projectionMatrix*viewMatrix*vec4(uCam+position*900.,1.);gl_Position=p.xyww;}`;
const SFS =
  COMMON +
  TM +
  `in vec3 vD;out vec4 o;uniform vec3 uSunDir,uZen,uHor,uAnti,uGlow,uSunCol;uniform float uStar,uDoll;
float hs(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+vec2(1,1)),f.x),f.y);}
void main(){vec3 d=normalize(vD);vec3 bk=mix(vec3(.047,.043,.075),vec3(.125,.112,.178),.5+.5*d.z);if(uDoll>.995){o=vec4(bk,1.);return;}
 float h=max(d.z,0.);vec3 hr=mix(uHor,uAnti,smoothstep(.35,-.5,dot(d,uSunDir)));vec3 c=mix(hr,uZen,pow(h,.45));float s=max(dot(d,uSunDir),0.);c+=uGlow*(pow(s,6.)*.35+pow(s,60.)*.8)*(1.-h*.6);if(uStar>-.5)c+=uSunCol*smoothstep(.9996,.99985,s)*90.;
 if(d.z>.015){vec2 q=d.xy/(d.z+.12)*1.1;float f=0.,a=.5;mat2 m=mat2(1.6,1.2,-1.2,1.6);q*=vec2(.55,1.25);for(int i=0;i<5;i++){f+=a*vn(q);q=m*q;a*=.5;}float k=smoothstep(.46,.78,f)*smoothstep(.015,.16,d.z)*.62;c=mix(c,hr*1.18+uGlow*.25*pow(s,3.),k);}
 if(uStar>0.){vec3 q=floor(d*190.);float r=fract(sin(dot(q,vec3(12.1,78.2,37.7)))*43758.5);c+=vec3(.9,.95,1.)*step(.9982,r)*uStar*.06*smoothstep(.02,.25,d.z);}
 o=vec4(mix(show(c),bk,uDoll),1.);}`;
const PVS =
  COMMON +
  `in vec3 position;in vec2 uv;out vec2 vU;uniform mat4 modelMatrix,viewMatrix,projectionMatrix;void main(){vU=uv;gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(position,1.);}`;
const PFS =
  COMMON +
  TM +
  `in vec2 vU;out vec4 o;uniform sampler2D tP,tN;uniform vec3 uTint;uniform float uNight;void main(){vec4 c=texture(tP,vU);vec3 k=c.rgb*1.866*uTint+vec3(1.,.66,.34)*pow(texture(tN,vU).r,1.6)*uNight*1.6;o=vec4(show(k),c.a);}`;
const MVS =
  COMMON +
  `in vec3 position;uniform mat4 modelMatrix,viewMatrix,projectionMatrix,uTMx;out vec4 vU;void main(){vU=uTMx*vec4(position,1.);gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(position,1.);}`;
const MFS =
  COMMON +
  TM +
  `in vec4 vU;out vec4 o;uniform sampler2D tR;uniform float uHas;uniform vec3 uFlat;void main(){vec3 c=uHas>.5?textureProj(tR,vU).rgb*vec3(.86,.87,.86):uFlat;o=vec4(show(c),1.);}`;
const CVS =
  COMMON +
  `in vec3 position;in vec3 color;uniform mat4 modelMatrix,viewMatrix,projectionMatrix;out vec3 vC;void main(){vC=color;gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(position,1.);}`;
const CFS = COMMON + `in vec3 vC;out vec4 o;void main(){o=vec4(vC,1.);}`;
// the picture on the theatre screen, shown as it is, like a lit display
const QVS =
  COMMON +
  `in vec3 position;in vec2 uv;uniform mat4 modelMatrix,viewMatrix,projectionMatrix;out vec2 vU;void main(){vU=uv;gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(position,1.);}`;
const QFS =
  COMMON + `in vec2 vU;uniform sampler2D tS;uniform float uK;out vec4 o;void main(){o=vec4(texture(tS,vU).rgb*uK,1.);}`;

const L3 = c => c[0] * 0.2126 + c[1] * 0.7152 + c[2] * 0.0722;
// what every surface program starts from, and its code with the light map's width filled in
const QUALITY = LOW ? { LOWQ: 1, NBIG: 8 } : { NBIG: 8 },
  surfaceCode = () => FS.replace('MX.', H.mx + '.');
function raw(vs, fs, u, o = {}) {
  return new THREE.RawShaderMaterial(
    Object.assign({ glslVersion: THREE.GLSL3, vertexShader: vs, fragmentShader: fs, uniforms: u }, o),
  );
}
// see-through materials: [mirror share, kind, tint, roughness]  kinds: 0 pane, 1 milky, 2 sheer curtain, 3 drinking glass
const TRK = {
  glass: [0.06, 0, [1, 1, 1], 0.02],
  smokel: [0.07, 0, [0.8, 0.73, 0.65], 0.02],
  smoke: [0.08, 0, [0.5, 0.4, 0.31], 0.02],
  frost: [0.25, 0, [0.85, 0.88, 0.88], 0.4],
  sheer: [0.6, 2, [0.9, 0.84, 0.75], 0.9],
  glass2: [0.04, 3, [0.97, 0.98, 0.98], 0.03],
  cgl: [0.5, 1, [0.9, 0.8, 0.65], 0.06],
};
