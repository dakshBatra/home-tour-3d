// Draws the building floor by floor, from the street and while a floor opens up.

// drawing floor after floor, the camera is moved down instead of the rooms moved up
const _sm = new THREE.Matrix4(),
  _tm = new THREE.Matrix4(),
  _bp = new THREE.Vector3();
function floorPass(f, dz, o) {
  const all = o.all,
    set = o.set;
  use4(f);
  for (const r in ROOM) {
    const q = ROOM[r],
      v = onF(r, f) && (all ? r != 'stairs_cp' : set.includes(r));
    q.g.visible = v;
    if (!v) continue;
    q._l = q.u.uLamp.value;
    q.u.uLamp.value = o.lamp * (r == 'fbal' || r == 'rbal' || r == 'ext' ? Math.max(q.lampT, 0.0) : q.lampT);
    q.u.uFade.value = o.fade;
    for (const c of q.g.children)
      if (c.isMesh && c.userData.vc && !c.userData.copy)
        c.visible = (all || (r != 'living' && r != 'dress1' && !(LOW && r != 'fbal'))) && f4ok(c, f);
  }
  for (const m of Object.values(MOV))
    if (m.kind == 'door' || m.kind == 'lift')
      m.g.visible = !m.site && !gone4(m, f) && (all || (m.adj.some(a => set.includes(a)) && m.label == 'Balcony door'));
  siteVis(r => r == 'fac');
  SITE.fac.u.uFade.value = o.fade;
  SITE.fac._l = SITE.fac.u.uLamp.value;
  SITE.fac.u.uLamp.value = SITE.fac.lampT * Math.max(o.lamp, 0.25);
  U.sky.visible = U.pano.w.visible = U.pano.e.visible = false;
  U.uClip.value = o.clip;
  U.caps.visible = o.clip < 8.02 && o.fade < 0.5;
  capsF(f);
  cam.position.set(_bp.x, _bp.y, _bp.z - dz);
  cam.updateMatrixWorld();
  U.uCam.value.copy(cam.position);
  U.uSM.value.copy(_sm).multiply(_tm.makeTranslation(0, 0, dz));
  R.render(scene, cam);
  for (const r in ROOM) {
    const q = ROOM[r];
    if (q.g.visible) {
      q.u.uLamp.value = q._l;
      q.u.uFade.value = 0;
    }
    for (const c of q.g.children) if (c.userData.vc && !c.userData.copy) c.visible = f4ok(c);
  }
  ROOM.stairs_cp.g.children.forEach(c => {
    if (!c.userData.copy) c.visible = false;
  });
  SITE.fac.u.uLamp.value = SITE.fac._l;
  SITE.fac.u.uFade.value = 0;
}
function endPasses() {
  use4(S.floor);
  cam.position.copy(_bp);
  cam.updateMatrixWorld();
  U.uCam.value.copy(_bp);
  U.uSM.value.copy(_sm);
  U.uClip.value = 99;
  U.caps.visible = false;
  capsF(S.floor);
  R.autoClear = true;
  showKey = '';
}
// the house above you, seen from the yard or the street
function upperFloors() {
  const w = cam.position.y < -5.2,
    e = cam.position.y > 51.9;
  if (!w && !e) return;
  _bp.copy(cam.position);
  _sm.copy(U.uSM.value);
  R.autoClear = false;
  const ev = 1 - smooth(3, 10, S.alt ?? 20);
  for (let f = 1; f < 5; f++)
    floorPass(f, f * H.RS, { set: w ? WEST : EAST, lamp: 0.4 + 0.45 * ev, fade: 0, clip: 99 });
  endPasses();
}
function drawExt(dt) {
  if (!extCam(dt)) {
    draw(dt);
    return;
  }
  if (U.shadowDirty) {
    sunT = S.t;
    renderShadow();
  }
  if (X.ph == 'pick' && X.t > 1.5 && S.t - (X.et || 0) > 0.6) {
    const k = ['gyard', 'gpark'].find(q => SITE[q].dirty);
    if (k) {
      X.et = S.t;
      captureSite(k);
    } else {
      const r = WEST.find(q => ROOM[q].dirty);
      if (r) {
        X.et = S.t;
        captureEnv(ROOM[r], q => showFloor(q, false));
      }
    }
    aim(C.hero());
    extCam(0);
  }
  const ev = 1 - smooth(3, 10, S.alt ?? 20),
    day = smooth(-5, 14, S.alt ?? 20),
    ex = Math.pow(2, lerp(1.15, -0.62, day)),
    dl = Math.pow(2, 0.45) * clamp(Math.pow(0.42 / (bright('bed1') + 0.12), 0.6), 0.8, 2.6),
    tE = Math.exp(lerp(Math.log(ex), Math.log(dl), X.ob)),
    k = S.exp ? 1 - Math.exp(-dt * 5) : 1;
  S.exp = Math.exp(lerp(Math.log(S.exp || tE), Math.log(tE), k));
  const wa = H.wb.front.flat(),
    wl = H.wb.living.flat(),
    wd = dayWB('street'),
    wt = wa.map((v, i) => lerp(lerp(lerp(v, [1, 0, 0, 0, 1, 0, 0, 0, 1][i], 0.45), wd[i], day), wl[i], X.ob * 0.8));
  wbT = S.wb ? wbT.map((v, i) => lerp(v, wt[i], k)) : wt;
  S.wb = 1;
  U.uExp.value = S.exp;
  U.uWB.value.set(...wbT);
  for (let f = 1; f < 5; f++) {
    const on =
      X.ph == 'enter' || (X.ph == 'exit' && X.t > 0.8)
        ? X.f == f
          ? 1
          : 0.1
        : X.hov < 0
          ? 0.9
          : X.hov == f
            ? 1.25
            : 0.6;
    X.lamp[f] = lerp(X.lamp[f], on * (X.f == f && X.ph == 'enter' ? 1 : lerp(0.5, 1, ev)), 1 - Math.exp(-dt * 4));
  }
  R.info.reset();
  U.room = 'fbal';
  renderMirror(cam, true);
  for (const m in MOV) if (MOV[m].blk) MOV[m].blk.visible = false;
  _bp.copy(cam.position);
  _sm.copy(U.uSM.value);
  R.setRenderTarget(null);
  R.autoClear = false;
  R.clear();
  // 1. street, yard, parking, terrace
  const f = X.f,
    g0 = f === 0 && X.ph != 'pick' && X.ph != 'intro',
    DZ = 58,
    sink = f > 0 ? -X.s * DZ : 0;
  U.uDoll.value = X.fade;
  U.uFog.value = FOG * (1 - X.fade) * lerp(1, 0.28, day);
  U.sky.visible = true;
  U.pano.w.visible = U.pano.e.visible = false;
  siteVis(r => r != 'fac' && ((X.fade < 0.999 && !GIN.includes(r)) || (g0 && NEARG.includes(r))));
  for (const r in SITE) {
    const q = SITE[r];
    q.u.uFade.value = g0 && NEARG.includes(r) ? 0 : X.fade;
    q.g.position.z =
      r == 'terr' ? X.s * DZ : r == 'gpark' || r == 'gl' || r == 'cars' || r == 'grear' || GIN.includes(r) ? sink : 0;
  }
  for (const r in ROOM) {
    const v = (r == 'stairs' || r == 'lift') && (g0 || X.fade < 0.999);
    ROOM[r].g.visible = v;
    if (v) {
      ROOM[r].g.position.z = sink;
      ROOM[r].u.uFade.value = g0 ? 0 : X.fade;
    }
  }
  for (const m of Object.values(MOV))
    if (m.kind == 'door' || m.kind == 'lift') {
      m.g.visible = m.site ? X.fade < 0.999 || g0 : (X.s < 0.001 || g0) && (m.label == 'Main door' || m.kind == 'lift');
    }
  U.uClip.value = g0 ? X.clip : 99;
  U.caps.visible = false;
  for (const m of U.west) m.visible = false;
  R.render(scene, cam);
  for (const m of U.west) m.visible = true;
  for (const r of ['stairs', 'lift']) {
    ROOM[r].g.position.z = 0;
    ROOM[r].u.uFade.value = 0;
  }
  // 2. the four homes
  for (let i = 1; i < 5; i++) {
    const me = i == f && !g0 && X.s > 0,
      fd = me ? 0 : X.fade;
    if (fd > 0.999) continue;
    floorPass(i, i * H.RS + (f < 0 || i == f ? 0 : i > f ? X.s * DZ : -X.s * DZ), {
      set: WEST,
      all: me,
      lamp: X.lamp[i],
      fade: fd,
      clip: me ? X.clip : 99,
    });
  }
  endPasses();
  U.uDoll.value = 0;
  U.uFog.value = 0;
  for (const r in SITE) {
    SITE[r].u.uFade.value = 0;
    SITE[r].g.position.z = 0;
  }
  S.calls = R.info.render.calls;
  S.tris = R.info.render.triangles;
  if (X.ph == 'pick') outline();
}
