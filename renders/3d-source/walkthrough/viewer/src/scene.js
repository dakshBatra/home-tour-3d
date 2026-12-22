// Builds the whole scene when the page opens: colours, light maps, rooms, furniture, street views, mirrors.

async function loadAll(step) {
  H = JSON.parse($('d-head').textContent);
  $('d-head').remove();
  HS = JSON.parse($('d-s_head').textContent);
  $('d-s_head').remove();
  if (HS.street) {
    const C = ['north', 'north-east', 'east', 'south-east', 'south', 'south-west', 'west', 'north-west'],
      cd = b => C[Math.round((((b % 360) + 360) % 360) / 45) % 8],
      fr = cd(270 + HS.street.turn),
      bk = cd(90 + HS.street.turn);
    NAMES.fbal[0] = `Front balcony (${fr})`;
    NAMES.rbal[0] = `Rear balcony (${bk})`;
    $('mapdir').textContent =
      bk
        .split('-')
        .map(w => w[0].toUpperCase())
        .join('') + ' ↑';
    $('mapdir').title = `Plan up is ${bk}, away from the street`;
    $('sunnote').append(
      ` The front looks ${fr}. The streets, parks and mapped buildings around the house are from OpenStreetMap (© OpenStreetMap contributors, ODbL).`,
    );
  }
  HT = JSON.parse($('d-t_head').textContent);
  $('d-t_head').remove();
  for (const p of HS.pal) {
    if (p.n == 'wlit') p.e = [0.46, 0.27, 0.125];
    if (p.n == 'wlit2') p.e = [0.36, 0.225, 0.115];
    if (p.n == 'wlit3') p.e = [0.2, 0.245, 0.29];
    if (p.n == 'wnl1') p.e = [0.46, 0.27, 0.125];
    if (p.n == 'wnl2') p.e = [0.36, 0.225, 0.115];
    if (p.n == 'wnl3') p.e = [0.2, 0.245, 0.29];
  }
  if (HT.base != H.pal.length + HS.pal.length) throw Error('The theatre colours are out of step');
  H.pal = H.pal.concat(HS.pal, HT.pal);
  H.rect.theatre = HT.rect.theatre;
  H.mean.theatre = HT.mean.theatre;
  H.nt = HS.nt;
  const cv = $('view');
  R = new THREE.WebGLRenderer({
    canvas: cv,
    antialias: !Q.has('noaa'),
    powerPreference: 'high-performance',
    preserveDrawingBuffer: false,
  });
  R.autoClear = true;
  R.outputColorSpace = THREE.LinearSRGBColorSpace;
  R.toneMapping = THREE.NoToneMapping;
  R.info.autoReset = false;
  scene = new THREE.Scene();
  scene.matrixWorldAutoUpdate = true;
  const maxT = R.capabilities.maxTextureSize,
    lmS = LOW || maxT < 8192 ? 2048 : 4096;
  step(0.04, 'Opening the plans');
  await nextFrame();
  // ---- palette
  const NP = H.pal.length,
    pd = new Float32Array(8 * NP * 4),
    G = { x: 1, y: 2, z: 3 };
  H.pal.forEach((p, i) => {
    const s = (k, ...v) => v.forEach((q, j) => (pd[(i * 8 + k) * 4 + j] = q));
    const tk = TRK[p.n],
      c = tk ? tk[2] : p.c || [0.5, 0.5, 0.5];
    s(0, ...c, tk ? Math.max(tk[3], 0.05) : Math.max(p.r ?? 0.5, 0.05));
    s(1, ...(p.e || [0, 0, 0]), p.m || 0);
    if (p.pic !== undefined) s(2, 3, p.pic, 0, 1);
    else if (p.t !== undefined) s(2, p.big ? 2 : 1, p.t, G[p.g] || 0, p.s);
    if (p.pic !== undefined) {
      s(3, p.ax, p.o[0], p.o[1], 0);
      s(4, p.ss[0], p.ss[1], 0, 0);
    } else s(4, 0, 0, p.sh || 0, p.co || 0);
    s(5, p.b || 0, p.bs || 0, tk ? tk[0] : 1, tk ? tk[1] : 0);
  });
  const pal = new THREE.DataTexture(pd, 8, NP, THREE.RGBAFormat, THREE.FloatType);
  pal.needsUpdate = true;
  // ---- colour look table
  const lb = await inflate(b64('d-lut')),
    la = new Uint8Array(64000 * 4);
  for (let i = 0; i < 64000; i++) {
    la[i * 4] = lb[i * 3];
    la[i * 4 + 1] = lb[i * 3 + 1];
    la[i * 4 + 2] = lb[i * 3 + 2];
    la[i * 4 + 3] = 255;
  }
  const lut = new THREE.Data3DTexture(la, 40, 40, 40);
  lut.format = THREE.RGBAFormat;
  lut.minFilter = lut.magFilter = THREE.LinearFilter;
  lut.needsUpdate = true;
  // ---- fabric grain
  const ns = 256,
    hgt = new Float32Array(ns * ns),
    nd = new Uint8Array(ns * ns * 4);
  let sd = 7;
  const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
  for (const [f, a] of [
    [64, 1],
    [128, 0.7],
    [32, 0.5],
  ]) {
    const g = new Float32Array(f * f);
    for (let i = 0; i < f * f; i++) g[i] = rnd();
    for (let y = 0; y < ns; y++)
      for (let x = 0; x < ns; x++) {
        const u = (x * f) / ns,
          v = (y * f) / ns,
          i = u | 0,
          j = v | 0,
          s = u - i,
          t = v - j,
          q = (a, b) => g[(b % f) * f + (a % f)];
        hgt[y * ns + x] +=
          a * ((q(i, j) * (1 - s) + q(i + 1, j) * s) * (1 - t) + (q(i, j + 1) * (1 - s) + q(i + 1, j + 1) * s) * t);
      }
  }
  for (let y = 0; y < ns; y++)
    for (let x = 0; x < ns; x++) {
      const h = (a, b) => hgt[((b + ns) % ns) * ns + ((a + ns) % ns)],
        k = (y * ns + x) * 4;
      nd[k] = clamp(127.5 + (h(x + 1, y) - h(x - 1, y)) * 110, 0, 255);
      nd[k + 1] = clamp(127.5 + (h(x, y + 1) - h(x, y - 1)) * 110, 0, 255);
      nd[k + 3] = 255;
    }
  const noise = new THREE.DataTexture(nd, ns, ns);
  noise.wrapS = noise.wrapT = THREE.RepeatWrapping;
  noise.generateMipmaps = true;
  noise.minFilter = THREE.LinearMipmapLinearFilter;
  noise.magFilter = THREE.LinearFilter;
  noise.needsUpdate = true;
  step(0.08, 'Unrolling rugs and wood');
  await nextFrame();
  const ts = LOW ? 512 : 1024,
    ids = [];
  for (let i = 0; $('d-tile' + i); i++) ids.push('d-tile' + i);
  const big = await layers(ids.slice(0, 2), ts, 4, 8, true),
    tile = await layers(ids.slice(2), ts, 4, H.nt - 8, true, true);
  step(0.3, 'Hanging the pictures');
  await nextFrame();
  const pic = await layers(['d-pics'], LOW ? 256 : 512, H.np, H.np, true);
  step(0.36, 'Switching on the lights');
  await nextFrame();
  const lA = smoothMap(await bmp('d-lmA'), lmS);
  step(0.48);
  await nextFrame();
  const lB = smoothMap(await bmp('d-lmB'), Math.min(lmS, 2048));
  step(0.58, 'Placing the furniture');
  await nextFrame();
  const tA = smoothMap(await bmp('d-t_lmA'), lmS),
    tB = smoothMap(await bmp('d-t_lmB'), Math.min(lmS, 2048));
  // ---- shared uniforms
  const SR = LOW ? 2048 : 4096,
    srt = new THREE.WebGLRenderTarget(SR, SR, {
      depthBuffer: true,
      minFilter: THREE.NearestFilter,
      magFilter: THREE.NearestFilter,
    });
  srt.depthTexture = new THREE.DepthTexture(SR, SR, THREE.UnsignedIntType);
  srt.depthTexture.compareFunction = THREE.LessEqualCompare;
  srt.depthTexture.minFilter = srt.depthTexture.magFilter = THREE.LinearFilter;
  R.setRenderTarget(srt);
  R.clear();
  R.setRenderTarget(null);
  const V3 = (...a) => ({ value: new THREE.Vector3(...a) }),
    F1 = v => ({ value: v });
  U = {
    uSh: { value: new THREE.Vector2(0.14, 0.5) },
    uExp: F1(1),
    uTM: F1(1),
    uWB: { value: new THREE.Matrix3() },
    tLUT: F1(lut),
    tPal: F1(pal),
    tLA: F1(lA),
    tLB: F1(lB),
    tTile: F1(tile),
    tBig: F1(big),
    tPic: F1(pic),
    tNoise: F1(noise),
    tShadow: F1(srt.depthTexture),
    uSM: { value: new THREE.Matrix4() },
    uCam: V3(),
    uSunDir: V3(0, 0, 1),
    uSunCol: V3(1, 1, 1),
    uSkyCol: V3(1, 1, 1),
    uWest: F1(0),
    uEast: F1(0),
    uEnvOn: F1(1),
    uClip: F1(99),
    uSunOn: F1(1),
    uZen: V3(),
    uHor: V3(),
    uGlow: V3(),
    uStar: F1(0),
    uDoll: F1(0),
    uTint: V3(1, 1, 1),
    uNight: F1(0),
    uAnti: V3(),
    uFog: F1(0),
    srt,
    SR,
  };
  // ---- rooms
  const BX = {};
  for (const r of [...H.rooms, 'theatre']) {
    const q = H.rect[r] || [-60, 60, -40, 100];
    BX[r] = q;
  }
  const ZT = { stairs: H.RS, lift: 8, fbal: 11, rbal: 11, ext: 40 };
  for (const r of [...H.rooms, 'stairs_cp', 'theatre']) {
    const q = BX[r] || BX.stairs,
      g = new THREE.Group();
    g.name = r;
    scene.add(g);
    const out = r == 'fbal' || r == 'rbal' || r == 'ext',
      zt = ZT[r] || 9.4,
      m = H.mean[r] || H.mean.stairs;
    const u = {
      uFade: F1(0),
      uLamp: F1(1),
      uSunR: F1(r.startsWith('stairs') || r == 'lift' ? 0 : 1),
      uOut: F1(
        { theatre: 0.12, bed1: 0.5, bed2: 0.5, kitchen: 0.5, dress1: 0.5, fbal: 0.16, rbal: 0.16, wash: 0.4, ext: 0.4 }[
          r
        ] || 0.02,
      ),
      tEnv: F1(null),
      uCT: V3(1 / 768, 1 / 1024, 8),
      uMean: V3(...m.lamp),
      uSkyT: V3(...(L3(m.sky) > 0.012 ? m.sky.map(v => v / L3(m.sky)) : [1, 1, 1])),
      uBox0: V3(q[0] - (out ? 60 : 0), q[2] - (out ? 60 : 0), out ? -14 : r == 'stairs' ? -H.RS : 0),
      uBox1: V3(q[1] + (out ? 60 : 0), q[3] + (out ? 60 : 0), r == 'stairs' ? H.RS * 2 : out ? 60 : zt),
      uEnvP: V3((q[0] + q[1]) / 2, (q[2] + q[3]) / 2, r == 'lift' ? 4.5 : 5),
    };
    if (r == 'kitchen') u.uEnvP.value.set(-6, 10, 5);
    if (r == 'fbal') u.uEnvP.value.set(5, -3.2, 5);
    if (r == 'rbal') u.uEnvP.value.set(4, 53.6, 5);
    if (r == 'stairs') u.uEnvP.value.set(16.2, 24.6, 5);
    if (r == 'theatre') {
      u.tLA = F1(tA);
      u.tLB = F1(tB);
      u.uEnvP.value.set(0.8, 44, 5);
    }
    const all = Object.assign({}, U, u),
      def = LOW ? { LOWQ: 1, NBIG: 8 } : { NBIG: 8 };
    if (r == 'theatre') def.CAP = 1;
    const mats = all => ({
      lm: raw(VS, FS.replace('MX.', H.mx + '.'), all, { defines: { ...def, LM: 1 } }),
      vc: raw(VS, FS.replace('MX.', H.mx + '.'), all, { defines: { ...def } }),
      tr: raw(VS, FS.replace('MX.', H.mx + '.'), all, {
        defines: { ...def, TR: 1, MUL: 1 },
        transparent: true,
        depthWrite: false,
        side: THREE.DoubleSide,
        blending: THREE.CustomBlending,
        blendSrc: THREE.ZeroFactor,
        blendDst: THREE.SrcColorFactor,
        blendSrcAlpha: THREE.ZeroFactor,
        blendDstAlpha: THREE.OneFactor,
      }),
      ta: raw(VS, FS.replace('MX.', H.mx + '.'), all, {
        defines: { ...def, TR: 1 },
        transparent: true,
        depthWrite: false,
        side: THREE.DoubleSide,
        blending: THREE.CustomBlending,
        blendSrc: THREE.OneFactor,
        blendDst: THREE.OneMinusSrcAlphaFactor,
        blendSrcAlpha: THREE.ZeroFactor,
        blendDstAlpha: THREE.OneFactor,
      }),
    });
    ROOM[r] = { id: r, g, u, rect: q, mean: m, lampT: 1, env: null, dirty: true, ...mats(all) };
    if (OPEN4.includes(r)) ROOM[r].x4 = mats({ ...all, tLA: F1(tA), tLB: F1(tB) });
  }
  ROOM.stairs_cp.u.tEnv = ROOM.stairs.u.tEnv;
  for (const k of ['lm', 'vc', 'tr', 'ta'])
    Object.assign(ROOM.stairs_cp[k].uniforms, {
      tEnv: ROOM.stairs.u.tEnv,
      uLamp: ROOM.stairs.u.uLamp,
      uMean: ROOM.stairs.u.uMean,
    });
  // ---- geometry
  const D = await inflate(b64('d-geo'));
  step(0.66);
  await nextFrame();
  const add = (gr, kind, geo, rm) => {
    const m = new THREE.Mesh(geo, rm[kind]);
    m.renderOrder = kind == 'tr' ? 10 : 0;
    gr.add(m);
    if (kind == 'tr') {
      const a = new THREE.Mesh(geo, rm.ta);
      a.renderOrder = 10;
      m.add(a);
    }
    return m;
  };
  let cnt = 0;
  for (const G of H.groups) {
    const [id, kind] = G,
      g = geom(D, G, H);
    if (ROOM[id]) {
      const m = add(ROOM[id].g, kind, g, ROOM[id]);
      if (ROOM[id].x4) m.userData.f4 = false;
      if (id == 'stairs' || id == 'stairs_cp')
        for (const s of [-1, 1]) {
          const k = add(ROOM[id].g, kind, g, ROOM[id]);
          k.position.z = s * H.RS;
          k.userData.copy = 1;
        }
      if (id == 'stairs_cp') m.visible = false;
    } else {
      const d = H.mv[id];
      let M = MOV[id];
      if (!M) {
        M = MOV[id] = { id, ...d, g: new THREE.Group(), open: 0, want: 0, ms: [] };
        M.g.matrixAutoUpdate = false;
        (d.kind == 'door' || d.kind == 'lift' ? scene : ROOM[d.room].g).add(M.g);
      }
      M.ms.push(add(M.g, kind, g, ROOM[d.room]));
    }
    if (++cnt % 40 == 0) {
      step(0.66 + (0.14 * cnt) / H.groups.length);
      await nextFrame();
    }
  }
  // ---- the 4th floor: the home theatre in place of Bedroom-2, Dressing room 2, the store and the washing area, and the open living room, kitchen and lounge
  // (shown instead of the usual ones on that floor only); the picture on the theatre's 150 inch screen
  {
    const DT = await inflate(b64('d-t_geo'));
    for (const G of HT.groups) {
      const r = ROOM[G[0]];
      if (G[0] == 'theatre') add(r.g, G[1], geom(DT, G, H), r);
      else {
        const m = add(r.g, G[1], geom(DT, G, H), r.x4);
        m.userData.f4 = true;
        m.visible = false;
      }
    }
    const x = -10.61,
      y0 = 39.85,
      y1 = 50.75,
      z0 = 2.085,
      z1 = 8.215,
      sg = new THREE.BufferGeometry();
    sg.setIndex([0, 1, 2, 0, 2, 3]);
    sg.setAttribute('position', new THREE.Float32BufferAttribute([x, y0, z0, x, y1, z0, x, y1, z1, x, y0, z1], 3));
    sg.setAttribute('uv', new THREE.Float32BufferAttribute([0, 1, 1, 1, 1, 0, 0, 0], 2));
    const sm = new THREE.Mesh(
      sg,
      raw(
        QVS,
        QFS,
        { tS: { value: tex2(await bmp('d-t_scr'), { mip: true, an: 4, srgb: false }) }, uK: { value: 0.92 } },
        { polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -4 },
      ),
    );
    ROOM.theatre.g.add(sm);
    U.screen = sm;
  }
  for (const m of Object.values(MOV)) {
    m.box = new THREE.Box3();
    for (const k of m.ms) m.box.union(k.geometry.boundingBox);
    m.c = m.box.getCenter(new THREE.Vector3());
    m.gone4 =
      m.label == 'Store door' ||
      NOK4.has(m.label) ||
      (m.room == 'bed1' && m.label != 'Balcony door') ||
      (m.room == 'kitchen' && m.kind == 'cab' && m.c.x > -1.9 && m.c.z > 4.5); // not on the 4th floor: Bedroom-1 furniture, its door and Bedroom-2's, the wall cupboards over the peninsula
    if (m.kind == 'door' && m.t == 'hinge' && m.label != 'Shower door' && !m.site) {
      const D = DOORF.map(d => [
          Math.hypot(
            (d[0] == 'y' ? (d[3] + d[4]) / 2 : (d[1] + d[2]) / 2) - m.c.x,
            (d[0] == 'y' ? (d[1] + d[2]) / 2 : (d[3] + d[4]) / 2) - m.c.y,
          ),
          d,
        ]).sort((a, b) => a[0] - b[0])[0][1],
        [ax, a0, a1, f0, f1] = D,
        l = a0 + 0.1,
        r = a1 - 0.1,
        p = ax == 'y' ? m.c.x : m.c.y,
        u = f0 + 0.015,
        v = f1 - 0.015,
        t = 7.07,
        z = -0.012,
        P = [],
        Qd = (...c) => {
          for (const i of [0, 1, 2, 0, 2, 3]) {
            const [s, d, h] = c[i];
            P.push(ax == 'y' ? d : s, ax == 'y' ? s : d, h);
          }
        };
      Qd([l, p, z], [r, p, z], [r, p, t], [l, p, t]);
      Qd([l, u, z], [l, v, z], [l, v, t], [l, u, t]);
      Qd([r, u, z], [r, v, z], [r, v, t], [r, u, t]);
      Qd([l, u, t], [r, u, t], [r, v, t], [l, v, t]);
      Qd([l, f0 - 0.012, z], [r, f0 - 0.012, z], [r, f1 + 0.012, z], [l, f1 + 0.012, z]);
      const g = new THREE.BufferGeometry();
      g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(P), 3));
      g.setAttribute(
        'color',
        new THREE.BufferAttribute(
          new Float32Array(P.length).fill(0.045).map((q, i) => (i < P.length - 18 ? q : [0.2, 0.15, 0.11][i % 3])),
          3,
        ),
      );
      m.blk = new THREE.Mesh(g, raw(CVS, CFS, {}, { side: THREE.DoubleSide }));
      m.blk.updateMatrixWorld();
      scene.add(m.blk);
    }
  }
  // ---- sky and street
  const sky = new THREE.Mesh(
    new THREE.SphereGeometry(1, 32, 20),
    raw(SVS, SFS, U, { side: THREE.BackSide, depthWrite: false }),
  );
  sky.frustumCulled = false;
  sky.renderOrder = -5;
  scene.add(sky);
  U.sky = sky;
  U.pano = {};
  for (const s of ['w', 'e']) {
    const g = new THREE.BufferGeometry(),
      P = [],
      T = [],
      I = [],
      nx = 64,
      ny = 28,
      r = 120,
      yc = s == 'w' ? -5.6 : 55.6;
    for (let j = 0; j <= ny; j++)
      for (let i = 0; i <= nx; i++) {
        const lo = ((-100 + (200 * i) / nx) * Math.PI) / 180,
          la = ((-62 + (100 * j) / ny) * Math.PI) / 180,
          f = s == 'w' ? -1 : 1;
        P.push(
          4 + r * Math.cos(la) * Math.sin(lo) * f,
          yc + r * Math.cos(la) * Math.cos(lo) * f,
          5.2 + r * Math.sin(la),
        );
        T.push(i / nx, 1 - j / ny);
      }
    for (let j = 0; j < ny; j++)
      for (let i = 0; i < nx; i++) {
        const a = j * (nx + 1) + i;
        I.push(a, a + 1, a + nx + 2, a, a + nx + 2, a + nx + 1);
      }
    g.setIndex(I);
    g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
    g.setAttribute('uv', new THREE.Float32BufferAttribute(T, 2));
    const m = new THREE.Mesh(
      g,
      raw(
        PVS,
        PFS,
        { ...U, tP: F1(null), tN: F1(null) },
        { side: THREE.DoubleSide, transparent: true, depthWrite: false },
      ),
    );
    m.renderOrder = -4;
    m.frustumCulled = false;
    m.material.depthTest = true;
    scene.add(m);
    U.pano[s] = m;
  }
  await loadSite(step);
  step(0.93, 'Opening the curtains');
  await nextFrame();
  await setPano(1);
  // ---- mirrors
  U.mirrors = [];
  for (const q of H.mir) {
    q.P = q.P.map(p => p.map((v, i) => v + q.n[i] * 0.065));
    const rr = ROOM[q.room].rect,
      c = q.P.reduce((a, p) => a.map((v, i) => v + p[i] / q.P.length), [0, 0, 0]),
      n = q.n;
    if (((rr[0] + rr[1]) / 2 - c[0]) * n[0] + ((rr[2] + rr[3]) / 2 - c[1]) * n[1] <= 0) continue;
    const g = new THREE.BufferGeometry(),
      I = [];
    for (let i = 1; i < q.P.length - 1; i++) I.push(0, i, i + 1);
    g.setAttribute('position', new THREE.Float32BufferAttribute(q.P.flat(), 3));
    g.setIndex(I);
    g.computeBoundingSphere();
    const m = new THREE.Mesh(
      g,
      raw(
        MVS,
        MFS,
        { ...U, tR: F1(null), uTMx: { value: new THREE.Matrix4() }, uHas: F1(0), uFlat: V3(0.25, 0.22, 0.2) },
        { side: THREE.DoubleSide },
      ),
    );
    m.userData = { n: new THREE.Vector3(...n), c: new THREE.Vector3(...c), room: q.room, r: g.boundingSphere.radius };
    if (q.mv && MOV[q.mv]) MOV[q.mv].g.add(m);
    else ROOM[q.room].g.add(m);
    U.mirrors.push(m);
  }
  // ---- dollhouse caps on cut walls
  {
    const mk = L => {
      const P = [],
        C = [],
        I = [];
      for (const [a, b, c, d, mi, sh, mv] of L) {
        if (mv && H.mv[mv].kind != 'cab') continue;
        const k = P.length / 3,
          z = sh ? 8.0 : 7.99,
          p = H.pal[mi],
          col = sh ? [0.16, 0.13, 0.11] : (p.c || [0.3, 0.25, 0.2]).map(v => Math.pow(v * 0.5, 1 / 2.2));
        P.push(a, c, z, b, c, z, b, d, z, a, d, z);
        for (let i = 0; i < 4; i++) C.push(...col);
        I.push(k, k + 1, k + 2, k, k + 2, k + 3);
      }
      const g = new THREE.BufferGeometry();
      g.setIndex(I);
      g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
      g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3));
      const m = new THREE.Mesh(g, raw(CVS, CFS, {}, { side: THREE.DoubleSide }));
      m.frustumCulled = false;
      return m;
    };
    // 4th floor: no Bedroom-2, store or washing-area furniture, no walls round the store and washing area, the wall between Bedroom-2 and Dressing room 2 only from the toilet on,
    // and two new walls: the one that shuts the old washing area off the balcony, and the flat wall behind the screen
    const in2 = (a, b, c, d) =>
        (a > -3.3 && b < 12.8 && c > 35.7 && d < 51.8) ||
        (a > 12.7 && b < 20.2 && c > 37.3 && d < 44.95) ||
        (a > -11.7 && b < -3.2 && c > 35.7 && d < 52.2),
      X4 = [
        [-3.63, -3.25, 35.75, 37.75],
        [-3.63, -3.25, 41.0, 51.75],
        [-11.62, -3.63, 45.75, 46.12],
        [-3.63, -3.25, 37.75, 41.0],
      ],
      inn = (q, a, b, c, d) => q[0] > a - 0.01 && q[1] < b + 0.01 && q[2] > c - 0.01 && q[3] < d + 0.01,
      O4 = [
        [-0.38, 0, 0, 19.0],
        [-0.38, 13.13, 19.0, 19.38],
        [-11.62, 11.38, 35.38, 35.75],
      ],
      F4 = [
        [-0.4, 12.99, -0.1, 19.1],
        [-1.75, -0.3, -0.1, 12.3],
        [-0.4, 10.9, 19.38, 19.8],
        [-11.1, 11.4, 35.2, 35.4],
      ],
      L4 = H.caps
        .filter(
          q =>
            (q[5] || !in2(...q)) &&
            !X4.some(w => w.every((v, i) => v == q[i])) &&
            !O4.some(w => inn(q, ...w)) &&
            !(!q[5] && F4.some(w => inn(q, ...w))),
        )
        .map(q => (q[5] && q[0] == 12.75 && q[1] == 13.13 && q[2] == 40.5 ? [12.75, 13.13, 44.88, ...q.slice(3)] : q))
        .concat([
          [-11.25, -3.63, 51.75, 52.13, 78, 1, ''],
          [-11.62, -11.0, 35.75, 51.75, 78, 1, ''],
        ]);
    U.caps = new THREE.Group();
    U.caps.add(mk(H.caps), mk(L4));
    U.caps.children[1].visible = false;
    U.caps.visible = false;
    scene.add(U.caps);
  }
  {
    const g = new THREE.PlaneGeometry(32.9, 61);
    U.roof = new THREE.Mesh(g, raw(CVS, CFS, {}, { side: THREE.DoubleSide }));
    U.roof.position.set(4.43, 24.9, 11.02);
    U.roof.visible = false;
    U.roof.updateMatrixWorld();
    scene.add(U.roof);
  }
  U.depthMat = raw(
    DVS,
    DFS,
    {},
    { side: THREE.DoubleSide, colorWrite: false, polygonOffset: true, polygonOffsetFactor: 1.5, polygonOffsetUnits: 4 },
  );
  U.pm = new THREE.PMREMGenerator(R);
  U.es = LOW ? 128 : 256;
  U.cubeRT = new THREE.WebGLCubeRenderTarget(U.es, {
    type: HALF,
    generateMipmaps: true,
    minFilter: THREE.LinearMipmapLinearFilter,
  });
  U.cube = new THREE.CubeCamera(0.3, 400, U.cubeRT);
  scene.add(U.cube);
  U.mrt = new THREE.WebGLRenderTarget(LOW ? 512 : 1024, LOW ? 512 : 1024, { type: HALF, samples: LOW ? 0 : 4 });
  U.mcam = new THREE.PerspectiveCamera();
  step(1, 'Welcome home');
  await nextFrame();
}

let panoFloor = 0,
  panoC = {};
async function setPano(f) {
  if (panoFloor == f) return;
  panoFloor = f;
  for (const s of ['w', 'e']) {
    const u = U.pano[s].material.uniforms;
    for (const [k, q] of [
      ['tP', 'pano_'],
      ['tN', 'night_'],
    ]) {
      const id = q + s + (f - 1);
      if (!panoC[id]) {
        let b = await createImageBitmap(new Blob([panoRaw(id)], { type: 'image/webp' }), {
          colorSpaceConversion: 'none',
          premultiplyAlpha: 'none',
        });
        panoC[id] = tex2(b, { srgb: k == 'tP', mip: k == 'tP', an: 4 });
      }
      if (panoFloor == f) u[k].value = panoC[id];
    }
  }
}
const panoD = {};
function panoRaw(id) {
  return panoD[id] || (panoD[id] = b64('d-' + id));
}
