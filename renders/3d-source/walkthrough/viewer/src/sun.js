// Where the sun is over Rohtak at any time of the year, its colour, and the shadows it casts.

// sun of Rohtak (28.8955 N, 76.6066 E, IST)
function sunAt(doy, hr) {
  const r = Math.PI / 180,
    g = ((2 * Math.PI) / 365) * (doy - 1 + (hr - 12) / 24),
    eq =
      229.18 *
      (0.000075 +
        0.001868 * Math.cos(g) -
        0.032077 * Math.sin(g) -
        0.014615 * Math.cos(2 * g) -
        0.040849 * Math.sin(2 * g)),
    dc =
      0.006918 -
      0.399912 * Math.cos(g) +
      0.070257 * Math.sin(g) -
      0.006758 * Math.cos(2 * g) +
      0.000907 * Math.sin(2 * g) -
      0.002697 * Math.cos(3 * g) +
      0.00148 * Math.sin(3 * g);
  const ha = ((hr * 60 + eq + 4 * 76.6066 - 330) / 4 - 180) * r,
    la = 28.8955 * r,
    sa = Math.sin(la) * Math.sin(dc) + Math.cos(la) * Math.cos(dc) * Math.cos(ha),
    al = Math.asin(sa),
    az = Math.atan2(
      -Math.sin(ha) * Math.cos(dc),
      Math.sin(dc) * Math.cos(la) - Math.cos(dc) * Math.sin(la) * Math.cos(ha),
    );
  const am = az - (HS.street ? HS.street.turn : 0) * r; // real street: the model's x runs along it, so its 'north' (-x) is turned by the street's bearing
  return {
    alt: al / r,
    az: (az / r + 360) % 360,
    dir: new THREE.Vector3(-Math.cos(am) * Math.cos(al), Math.sin(am) * Math.cos(al), Math.sin(al)),
  };
}
const WARMTH = [
  [-8, [1, 0.35, 0.15], 0],
  [-1, [1, 0.42, 0.18], 0],
  [1, [1, 0.5, 0.24], 0.12],
  [5, [1, 0.62, 0.36], 0.45],
  [12, [1, 0.74, 0.5], 0.8],
  [23, [1, 0.82, 0.6], 1],
  [40, [1, 0.9, 0.76], 1.05],
  [90, [1, 0.94, 0.84], 1.08],
];
const SKYT = [
  [-14, [0.18, 0.26, 0.6], 0.002],
  [-8, [0.25, 0.35, 0.8], 0.01],
  [-4, [0.45, 0.5, 0.95], 0.05],
  [0, [0.85, 0.75, 0.9], 0.16],
  [5, [1, 0.9, 0.88], 0.38],
  [12, [1, 0.97, 0.95], 0.68],
  [25, [1, 1, 1], 1],
  [90, [1, 1, 1], 1.12],
];
const ramp = (T, x) => {
  if (x <= T[0][0]) return [...T[0][1], T[0][2]];
  for (let i = 1; i < T.length; i++)
    if (x <= T[i][0]) {
      const t = (x - T[i - 1][0]) / (T[i][0] - T[i - 1][0]);
      return [0, 1, 2].map(k => lerp(T[i - 1][1][k], T[i][1][k], t)).concat(lerp(T[i - 1][2], T[i][2], t));
    }
  const l = T[T.length - 1];
  return [...l[1], l[2]];
};
const SUN = {};
function setSun(alt, dir, ref) {
  // ref: fixed light of the still pictures
  SUN.alt = alt;
  SUN.dir = dir;
  SUN.ref = ref;
  const s = ramp(WARMTH, ref ? 23 : alt),
    k = ramp(SKYT, ref ? 30 : alt);
  const si = ref ? 1 : s[3];
  U.uSunDir.value.copy(dir);
  U.uSunCol.value.set(s[0] * si, s[1] * si, s[2] * si);
  U.uSunOn.value = si > 0.01 && alt > -0.5 ? 1 : 0;
  U.uSkyCol.value.set(k[0] * k[3], k[1] * k[3], k[2] * k[3]);
  U.uWest.value = clamp(-dir.y / 0.858, 0, 1.1) / 0.843;
  U.uEast.value = clamp(dir.y / 0.858, 0, 1.1) / 0.843;
  SUN.sky = k[3];
  SUN.si = si;
  const d = smooth(-8, 12, ref ? 30 : alt),
    g = ref ? 0.15 : smooth(-9, 0, alt) * (1 - smooth(4, 22, alt));
  U.uZen.value.set(lerp(0.0015, 0.42, d), lerp(0.003, 0.95, d), lerp(0.011, 2.1, d));
  U.uHor.value.set(lerp(0.004, 2.1, d) + g * 1.1, lerp(0.006, 2.35, d) + g * 0.35, lerp(0.016, 2.6, d) - g * 0.2);
  const da = ref ? d : smooth(-7, 14, alt);
  U.uAnti.value.set(
    lerp(0.004, 2.1, da) + g * 0.075,
    lerp(0.007, 2.35, da) + g * 0.085,
    lerp(0.022, 2.6, da) + g * 0.21,
  );
  U.uGlow.value.set(1.6, 0.75, 0.3).multiplyScalar((g * 1.2 + 0.12 * d) * (ref ? 0.3 : 1));
  U.uStar.value = ref ? -1 : 1 - smooth(-14, -5, alt);
  const t = Math.max(k[3] * 0.75 + 0.25 * si, 0.014);
  U.uTint.value.set(
    t * lerp(k[0], s[0], 0.45 * g + 0.1),
    t * lerp(k[1], s[1], 0.45 * g + 0.1),
    t * lerp(k[2], s[2], 0.45 * g + 0.1),
  );
  U.uNight.value = ref ? 0 : 1 - smooth(-6, 3, alt);
  U.shadowDirty = true;
  for (const r in ROOM) ROOM[r].dirty = true;
  for (const r in SITE) SITE[r].dirty = true;
}
const SC = new THREE.OrthographicCamera();
function renderShadow() {
  U.shadowDirty = false;
  if (U.uSunOn.value < 0.5) return;
  if (S.floor == 0 || S.mode == 'ext') return siteShadow();
  const d = U.uSunDir.value,
    c = new THREE.Vector3(4.4, 24.8, 4.5);
  SC.up.set(0, 0, 1);
  SC.position.copy(c).addScaledVector(d, 90);
  SC.lookAt(c);
  SC.updateMatrixWorld();
  const v = new THREE.Vector3();
  let X = 0,
    Y = 0;
  for (const x of [-12.5, 21.3])
    for (const y of [-6.2, 56])
      for (const z of [-0.8, 11.8]) {
        v.set(x, y, z).applyMatrix4(SC.matrixWorldInverse);
        X = Math.max(X, Math.abs(v.x));
        Y = Math.max(Y, Math.abs(v.y));
      }
  SC.left = -X;
  SC.right = X;
  SC.top = Y;
  SC.bottom = -Y;
  SC.near = 30;
  SC.far = 150;
  SC.updateProjectionMatrix();
  const sv = siteHide();
  use4(S.floor);
  const hid = [];
  scene.traverse(o => {
    if (
      o === U.sky ||
      o === U.pano.w ||
      o === U.pano.e ||
      o === U.caps ||
      (o.isMesh && (o.material.transparent || o.userData.copy || o.material.vertexShader === MVS))
    ) {
      if (o.visible) {
        hid.push(o);
        o.visible = false;
      }
    }
  });
  const vs = Object.values(ROOM).map(r => {
    const q = r.g.visible;
    r.g.visible = r.id != 'stairs_cp' && onF(r.id);
    return q;
  });
  const mv = Object.values(MOV).map(m => {
    const q = m.g.visible;
    m.g.visible = !m.site && !gone4(m);
    return q;
  });
  U.roof.visible = true;
  scene.overrideMaterial = U.depthMat;
  R.setRenderTarget(U.srt);
  R.clear();
  R.render(scene, SC);
  R.setRenderTarget(null);
  scene.overrideMaterial = null;
  U.roof.visible = false;
  hid.forEach(o => (o.visible = true));
  sv();
  Object.values(ROOM).forEach((r, i) => (r.g.visible = vs[i]));
  Object.values(MOV).forEach((m, i) => (m.g.visible = mv[i]));
  U.uSM.value
    .set(0.5, 0, 0, 0.5, 0, 0.5, 0, 0.5, 0, 0, 0.5, 0.5, 0, 0, 0, 1)
    .multiply(SC.projectionMatrix)
    .multiply(SC.matrixWorldInverse);
}
