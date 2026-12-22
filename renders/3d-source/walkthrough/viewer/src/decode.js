// Turns packed pictures into textures: tiles, paintings and the baked light.

function tex2(img, o = {}) {
  const t = new THREE.Texture(img);
  t.flipY = false;
  t.premultiplyAlpha = false;
  t.generateMipmaps = !!o.mip;
  t.minFilter = o.mip ? THREE.LinearMipmapLinearFilter : THREE.LinearFilter;
  t.magFilter = THREE.LinearFilter;
  t.anisotropy = o.an || 1;
  if (o.srgb) t.colorSpace = THREE.SRGBColorSpace;
  t.needsUpdate = true;
  return t;
}
async function layers(ids, size, per, total, srgb, rep) {
  // image strips -> texture array
  const data = new Uint8Array(size * size * 4 * total),
    c = document.createElement('canvas');
  c.width = c.height = size;
  const x = c.getContext('2d', { willReadFrequently: true });
  x.imageSmoothingQuality = 'high';
  for (let s = 0; s < ids.length; s++) {
    const b = await bmp(ids[s]),
      n = Math.min(per, total - s * per),
      w = b.width;
    for (let i = 0; i < n; i++) {
      x.drawImage(b, 0, (n - 1 - i) * w, w, w, 0, 0, size, size);
      data.set(x.getImageData(0, 0, size, size).data, (s * per + i) * size * size * 4);
    }
    b.close();
    await nextFrame();
  }
  const t = new THREE.DataArrayTexture(data, size, size, total);
  t.format = THREE.RGBAFormat;
  t.type = THREE.UnsignedByteType;
  t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace;
  t.wrapS = t.wrapT = rep ? THREE.RepeatWrapping : THREE.MirroredRepeatWrapping;
  t.minFilter = THREE.LinearMipmapLinearFilter;
  t.magFilter = THREE.LinearFilter;
  t.generateMipmaps = true;
  t.anisotropy = LOW ? 2 : 8;
  t.needsUpdate = true;
  t.onUpdate = () => {
    t.image.data = null;
    t.onUpdate = null;
  };
  return t;
}

// light pictures are 8 bit: smooth away the steps once on the graphics card and keep 10 bits
function smoothMap(img, most) {
  const g = R.getContext(),
    n = img.width,
    size = Math.min(n, most),
    mk = (t, src) => {
      const s = g.createShader(t);
      g.shaderSource(s, src);
      g.compileShader(s);
      if (!g.getShaderParameter(s, g.COMPILE_STATUS)) throw Error(g.getShaderInfoLog(s));
      return s;
    };
  const p = g.createProgram();
  g.attachShader(
    p,
    mk(
      g.VERTEX_SHADER,
      `#version 300 es
  void main(){vec2 p=vec2(float((gl_VertexID<<1)&2),float(gl_VertexID&2));gl_Position=vec4(p*2.-1.,0.,1.);}`,
    ),
  );
  g.attachShader(
    p,
    mk(
      g.FRAGMENT_SHADER,
      `#version 300 es
  precision highp float;uniform sampler2D t;uniform int k;out vec4 o;
  vec3 q(ivec2 p){return texelFetch(t,clamp(p,ivec2(0),textureSize(t,0)-1),0).rgb;}
  void main(){ivec2 p=ivec2(gl_FragCoord.xy)*k;vec3 c=vec3(0.);for(int y=0;y<k;y++)for(int x=0;x<k;x++)c+=q(p+ivec2(x,y));c/=float(k*k);vec3 s=c,w=vec3(1.);
   for(int i=0;i<20;i++){float a=float(i)*2.39996,r=1.2+float(i)*.36;vec3 v=q(p+ivec2(round(vec2(cos(a),sin(a))*r*float(k))));vec3 m=step(abs(v-c),vec3(2.2/255.));s+=v*m;w+=m;}
   o=vec4(s/w,1.);}`,
    ),
  );
  g.linkProgram(p);
  if (!g.getProgramParameter(p, g.LINK_STATUS)) throw Error(g.getProgramInfoLog(p));
  const P = [g.TEXTURE_MIN_FILTER, g.TEXTURE_MAG_FILTER, g.TEXTURE_WRAP_S, g.TEXTURE_WRAP_T],
    set = f => P.forEach((q, i) => g.texParameteri(g.TEXTURE_2D, q, i < 2 ? f : g.CLAMP_TO_EDGE));
  const src = g.createTexture();
  g.activeTexture(g.TEXTURE0);
  g.bindTexture(g.TEXTURE_2D, src);
  g.pixelStorei(g.UNPACK_FLIP_Y_WEBGL, false);
  g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
  g.pixelStorei(g.UNPACK_COLORSPACE_CONVERSION_WEBGL, g.NONE);
  g.texImage2D(g.TEXTURE_2D, 0, g.RGBA8, g.RGBA, g.UNSIGNED_BYTE, img);
  set(g.NEAREST);
  const dst = g.createTexture();
  g.bindTexture(g.TEXTURE_2D, dst);
  g.texStorage2D(g.TEXTURE_2D, 1, g.RGB10_A2, size, size);
  set(g.LINEAR);
  const fb = g.createFramebuffer();
  g.bindFramebuffer(g.FRAMEBUFFER, fb);
  g.framebufferTexture2D(g.FRAMEBUFFER, g.COLOR_ATTACHMENT0, g.TEXTURE_2D, dst, 0);
  g.disable(g.DEPTH_TEST);
  g.disable(g.BLEND);
  g.disable(g.CULL_FACE);
  g.disable(g.SCISSOR_TEST);
  g.viewport(0, 0, size, size);
  g.bindTexture(g.TEXTURE_2D, src);
  g.useProgram(p);
  g.uniform1i(g.getUniformLocation(p, 't'), 0);
  g.uniform1i(g.getUniformLocation(p, 'k'), Math.max(1, (n / size) | 0));
  const va = g.createVertexArray();
  g.bindVertexArray(va);
  g.drawArrays(g.TRIANGLES, 0, 3);
  g.bindVertexArray(null);
  g.deleteVertexArray(va);
  g.bindFramebuffer(g.FRAMEBUFFER, null);
  g.deleteFramebuffer(fb);
  g.deleteTexture(src);
  g.deleteProgram(p);
  img.close && img.close();
  R.resetState();
  const T = new THREE.ExternalTexture(dst); // already on the graphics card: three.js only has to bind it
  T.flipY = false;
  T.generateMipmaps = false;
  T.minFilter = T.magFilter = THREE.LinearFilter;
  return T;
}

// The baked light, two maps each for the floors (lm), the 4th floor (t_lm) and the outside (s_lm).
// Every material points at these slots, so a sharper map can be swapped in later.
const LIGHT = Object.fromEntries(['lmA', 'lmB', 't_lmA', 't_lmB', 's_lmA', 's_lmB'].map(id => [id, { value: null }]));
async function loadLight(id, full) {
  const img = await bmp(full ? sharp(id) : small(id)),
    old = LIGHT[id].value;
  if (old) await calm();
  LIGHT[id].value = smoothMap(img, LOW || R.capabilities.maxTextureSize < 8192 ? 2048 : 4096);
  if (old) R.getContext().deleteTexture(old.sourceTexture);
}
// wood, stone and fabric tiles (the first 8 are the big ones) and the paintings
async function loadTextures(full, step = () => {}) {
  const pickId = full ? sharp : small,
    half = LOW || (!full && small('pics') != 'pics'),
    ids = [];
  for (let i = 0; has('tile' + i); i++) ids.push(pickId('tile' + i));
  const swap = (slot, t) => {
    slot.value?.dispose();
    slot.value = t;
  };
  if (U.tBig.value) await calm();
  swap(U.tBig, await layers(ids.slice(0, 2), half ? 512 : 1024, 4, 8, true));
  swap(U.tTile, await layers(ids.slice(2), half ? 512 : 1024, 4, H.nt - 8, true, true));
  step();
  swap(U.tPic, await layers([pickId('pics')], half ? 256 : 512, H.np, H.np, true));
}
