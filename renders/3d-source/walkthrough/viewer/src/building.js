// The outside: loading the ground floor, street, cars and front, and their shadows.

const OWN = ['Stilt parking', 'Daksh Batra', 'Jai Batra', 'Yuvi Batra', 'Deepika Chachi'];
const FDET = [
  'Ground floor. 3 cars inside, drawing room, bedroom, Crysta parked outside',
  'First floor',
  'Second floor',
  'Third floor',
  'Fourth floor, open plan with a living room for 20 and the home theatre',
];
const SITE = {},
  WEST = ['ext', 'fbal', 'bed1', 'kitchen', 'living', 'dress1'],
  EAST = ['ext', 'rbal', 'bed2', 'theatre', 'wash', 'toilet2'],
  NEARG = ['gpark', 'gl', 'cars', 'gyard', 'gdrg', 'groom', 'gbath', 'gwc', 'grear'],
  GIN = ['gdrg', 'groom', 'gbath', 'gwc'];
const FOG = 0.00052,
  TAU = Math.PI * 2,
  ez = t => {
    t = clamp(t, 0, 1);
    return t * t * t * (t * (t * 6 - 15) + 10);
  },
  eo = t => 1 - Math.pow(1 - clamp(t, 0, 1), 3);
const RM = r => ROOM[r] || SITE[r];
async function loadSite(step) {
  const lA = smoothMap(await bmp('d-s_lmA'), 2048);
  await nextFrame();
  const lB = smoothMap(await bmp('d-s_lmB'), 1024);
  step(0.83, 'Parking the cars');
  await nextFrame();
  const V3 = (...a) => ({ value: new THREE.Vector3(...a) }),
    F1 = v => ({ value: v }),
    PR = {
      gpark: [4.4, 18, 5],
      gyard: [4.4, -5, 5],
      gdrg: [-5.2, 43.7, 5],
      groom: [6.9, 43.7, 5],
      gbath: [16.6, 42, 5],
      gwc: [16.6, 49.4, 5],
      grear: [4.4, 55, 5],
    },
    BXS = {
      gdrg: [-11.23, 35.74, 0, 0.77, 51.74, 9.4],
      groom: [1.14, 35.74, 0, 12.76, 51.74, 9.4],
      gbath: [13.13, 37.74, 0, 20.13, 46.74, 9.4],
      gwc: [13.13, 47.11, 0, 20.13, 51.74, 9.4],
    };
  for (const r of HS.rooms) {
    const q = HS.rect[r],
      m = HS.mean[r],
      inn = r == 'gpark' || r == 'cars' || r == 'gl',
      g = new THREE.Group();
    g.name = 'site ' + r;
    scene.add(g);
    const u = {
      uFade: F1(0),
      uLamp: F1(1),
      uSunR: F1(r == 'gl' || BXS[r] ? 0 : 1),
      uOut: F1(0.4),
      tEnv: F1(null),
      uCT: V3(1 / 768, 1 / 1024, 8),
      uMean: V3(...m.lamp),
      uSkyT: V3(...(L3(m.sky) > 0.004 ? m.sky.map(v => v / L3(m.sky)) : [1, 1, 1])),
      uBox0: BXS[r] ? V3(...BXS[r].slice(0, 3)) : inn ? V3(-12, -30, 0) : V3(-400, -400, -14),
      uBox1: BXS[r] ? V3(...BXS[r].slice(3)) : inn ? V3(20.87, 37.8, 10.6) : V3(400, 400, 400),
      uEnvP: V3(...(PR[r] || [7.6, 20, 5])),
      tLA: F1(lA),
      tLB: F1(lB),
    };
    const all = Object.assign({}, U, u),
      def = Object.assign(LOW ? { LOWQ: 1, NBIG: 8 } : { NBIG: 8 }, { CAP: 1 }),
      fs = FS.replace('MX.', H.mx + '.');
    SITE[r] = {
      id: r,
      site: 1,
      g,
      u,
      rect: q,
      mean: m,
      lampT: 1,
      env: null,
      dirty: true,
      lm: raw(VS, fs, all, { defines: { ...def, LM: 1 } }),
      vc: raw(VS, fs, all, { defines: { ...def } }),
      vd: raw(VS, fs, all, { defines: { ...def, DS: 1 }, side: THREE.DoubleSide }),
      tr: raw(VS, fs, all, {
        defines: { ...def, TR: 1 },
        transparent: true,
        depthWrite: false,
        side: THREE.DoubleSide,
        blending: THREE.CustomBlending,
        blendSrc: THREE.OneFactor,
        blendDst: THREE.OneMinusSrcAlphaFactor,
      }),
    };
  }
  const D = await inflate(b64('d-s_geo'));
  step(0.87);
  await nextFrame();
  let n = 0;
  U.west = [];
  for (const G of HS.groups) {
    const [id, kind] = G,
      d = HS.mv[id],
      u = SITE[d ? d.room : id],
      m = new THREE.Mesh(geom(D, G, HS), u[kind]);
    m.renderOrder = kind == 'tr' ? 10 : 0;
    if (d) {
      let M = MOV[id];
      if (!M) {
        M = MOV[id] = { id, ...d, site: 1, g: new THREE.Group(), open: 0, want: 0, ms: [] };
        M.g.matrixAutoUpdate = false;
        (d.kind == 'cab' || d.kind == 'fan' ? SITE[d.room].g : scene).add(M.g);
      }
      M.ms.push(m);
      M.g.add(m);
    } else {
      u.g.add(m);
      if (G[6]) U.west.push(m);
    }
    if (++n % 6 == 0) {
      step(0.87 + (0.05 * n) / HS.groups.length);
      await nextFrame();
    }
  }
  for (const m of Object.values(MOV))
    if (m.site) {
      m.box = new THREE.Box3();
      for (const k of m.ms) m.box.union(k.geometry.boundingBox);
      m.c = m.box.getCenter(new THREE.Vector3());
    }
  // plain stand-in for the house above, only used to cast its shadow on the street and the yard
  const px = new THREE.Group(),
    bx = (a, b, c, d, e, f) => {
      const m = new THREE.Mesh(new THREE.BoxGeometry(b - a, d - c, f - e));
      m.position.set((a + b) / 2, (c + d) / 2, (e + f) / 2);
      px.add(m);
    };
  for (let k = 1; k < 6; k++) bx(-11.9, 20.8, -5.5, 55.5, k * H.RS - 0.62, k * H.RS - 0.06);
  bx(-11.2, 20.2, 0.4, 51.4, H.RS, 5 * H.RS);
  px.visible = false;
  scene.add(px);
  U.proxy = px;
  // the parking shell runs through the stair hall and the lift shaft, which bring their own walls: cut it out there
  SITE.gpark.lm.defines.HOLE = 1;
  for (const r of ['gpark', 'gl', 'cars', 'fac', 'gyard', 'gdrg', 'groom', 'gbath', 'gwc', 'grear'])
    SITE[r].clip = r == 'gyard' || r == 'grear' ? 2 : 1;
}
const siteVis = f => {
  for (const r in SITE) SITE[r].g.visible = f(r);
};
function siteHide() {
  const a = Object.values(SITE).map(r => r.g.visible);
  siteVis(() => false);
  return () => Object.values(SITE).forEach((r, i) => (r.g.visible = a[i]));
}
function siteShadow() {
  const d = U.uSunDir.value,
    c = new THREE.Vector3(5, 2, 20);
  SC.up.set(0, 0, 1);
  SC.position.copy(c).addScaledVector(d, 190);
  SC.lookAt(c);
  SC.updateMatrixWorld();
  const v = new THREE.Vector3();
  let X0 = 0,
    Y0 = 0;
  for (const x of [-42, 50])
    for (const y of [-58, 60])
      for (const z of [-1.2, 66]) {
        v.set(x, y, z).applyMatrix4(SC.matrixWorldInverse);
        X0 = Math.max(X0, Math.abs(v.x));
        Y0 = Math.max(Y0, Math.abs(v.y));
      }
  SC.left = -X0;
  SC.right = X0;
  SC.top = Y0;
  SC.bottom = -Y0;
  SC.near = 40;
  SC.far = 380;
  SC.updateProjectionMatrix();
  const sv = Object.values(SITE).map(r => r.g.visible),
    rv = Object.values(ROOM).map(r => r.g.visible),
    mv = Object.values(MOV).map(m => m.g.visible),
    cv = U.caps.visible,
    pw = U.pano.w.visible,
    pe = U.pano.e.visible,
    sk = U.sky.visible,
    tz = SITE.terr.g.position.z;
  SITE.terr.g.position.z = 0;
  siteVis(r => ['gpark', 'gyard', 'cars', 'terr', 'near', 'street', 'grear'].includes(r));
  for (const r in ROOM) ROOM[r].g.visible = false;
  for (const m of Object.values(MOV)) m.g.visible = !!m.site;
  U.caps.visible = U.pano.w.visible = U.pano.e.visible = U.sky.visible = false;
  U.proxy.visible = true;
  scene.overrideMaterial = U.depthMat;
  R.setRenderTarget(U.srt);
  R.clear();
  R.render(scene, SC);
  R.setRenderTarget(null);
  scene.overrideMaterial = null;
  U.proxy.visible = false;
  SITE.terr.g.position.z = tz;
  Object.values(SITE).forEach((r, i) => (r.g.visible = sv[i]));
  Object.values(ROOM).forEach((r, i) => (r.g.visible = rv[i]));
  Object.values(MOV).forEach((m, i) => (m.g.visible = mv[i]));
  U.caps.visible = cv;
  U.pano.w.visible = pw;
  U.pano.e.visible = pe;
  U.sky.visible = sk;
  U.uSM.value
    .set(0.5, 0, 0, 0.5, 0, 0.5, 0, 0.5, 0, 0, 0.5, 0.5, 0, 0, 0, 1)
    .multiply(SC.projectionMatrix)
    .multiply(SC.matrixWorldInverse);
}
const ENVOF = {
  cars: 'gpark',
  gl: 'gpark',
  fac: 'gyard',
  terr: 'gyard',
  street: 'gyard',
  park: 'gyard',
  near: 'gyard',
  row: 'gyard',
  far: 'gyard',
};
function captureSite(r) {
  captureEnv(SITE[r], () => {
    for (const k in ROOM) ROOM[k].g.visible = false;
    siteVis(k => k != 'fac');
    for (const m of Object.values(MOV)) if (m.kind == 'door' || m.kind == 'lift') m.g.visible = !!m.site;
    U.pano.w.visible = U.pano.e.visible = false;
    U.sky.visible = true;
  });
  for (const k in ENVOF)
    if (ENVOF[k] == r) {
      SITE[k].u.tEnv.value = SITE[r].u.tEnv.value;
      SITE[k].u.uCT.value.copy(SITE[r].u.uCT.value);
    }
  for (const k of Object.keys(SITE)) SITE[k].g.visible = false;
}
const clipOn = (v, k) => {
  for (const r in ROOM)
    for (const M of [ROOM[r], ROOM[r].x4])
      if (M)
        for (const q of ['lm', 'vc', 'tr', 'ta']) {
          const m = M[q];
          if (!!m.defines.CLIP != v) {
            v ? (m.defines.CLIP = 1) : delete m.defines.CLIP;
            if (r == 'theatre' && (q == 'lm' || q == 'vc')) m.side = v ? THREE.DoubleSide : THREE.FrontSide;
            m.needsUpdate = true;
          }
        }
  for (const r in SITE)
    if (SITE[r].clip)
      for (const q of ['lm', 'vc', 'vd', 'tr']) {
        const m = SITE[r][q];
        if (!!m.defines.CLIP != v) {
          v ? (m.defines.CLIP = 1) : delete m.defines.CLIP;
          if ((q == 'lm' || q == 'vc') && SITE[r].clip == 1) m.side = v ? THREE.DoubleSide : THREE.FrontSide;
          m.needsUpdate = true;
        }
      }
};
const copies = () => {
  for (const r of ['stairs', 'stairs_cp'])
    for (const c of ROOM[r].g.children)
      if (c.userData.copy)
        c.visible = S.mode != 'doll' && S.mode != 'ext' && S.mode != 'dive' && (S.floor > 0 || c.position.z > 0);
};
