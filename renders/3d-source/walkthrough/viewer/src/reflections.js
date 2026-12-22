// What shiny things reflect: one small picture per room, and the flat mirrors.

const BLACK = new THREE.DataTexture(new Uint8Array([0, 0, 0, 255]), 1, 1);
BLACK.needsUpdate = true;
function captureEnv(r, show) {
  const fg = U.uFog.value;
  U.uFog.value = 0; // small reflection cube of one room
  r.dirty = false;
  const vis = Object.values(ROOM).map(q => q.g.visible);
  show(r.id);
  for (const m of U.mirrors) {
    m.material.uniforms.uHas.value = 0;
    const l = r.mean.lamp;
    m.material.uniforms.uFlat.value.set(l[0] * 0.35, l[1] * 0.35, l[2] * 0.35).multiplyScalar(r.u.uLamp.value + 0.15);
  }
  const e = U.uEnvOn.value,
    c = U.uCam.value.clone();
  U.uEnvOn.value = 0;
  U.uTM.value = 0;
  U.cube.position.copy(r.u.uEnvP.value);
  U.cube.updateMatrixWorld();
  U.uCam.value.copy(r.u.uEnvP.value);
  U.cube.update(R, scene);
  r.env = U.pm.fromCubemap(U.cubeRT.texture, r.env);
  r.u.tEnv.value = r.env.texture;
  const h = r.env.height,
    mm = Math.log2(h) - 2;
  r.u.uCT.value.set(1 / (3 * Math.max(Math.pow(2, mm), 112)), 1 / h, mm);
  U.uFog.value = fg;
  U.uEnvOn.value = e;
  U.uTM.value = 1;
  U.uCam.value.copy(c);
  for (const m of U.mirrors) m.visible = true;
  Object.values(ROOM).forEach((q, i) => (q.g.visible = vis[i]));
}
// planar mirror (nearest one in view)
const _f = new THREE.Frustum(),
  _m = new THREE.Matrix4(),
  _v = new THREE.Vector3(),
  _p = new THREE.Plane();
function renderMirror(cam, doll) {
  let best = null,
    bd = 1e9;
  for (const m of U.mirrors) {
    m.material.uniforms.uHas.value = 0;
    m.material.uniforms.tR.value = null;
    const l = ROOM[m.userData.room].mean.lamp;
    m.material.uniforms.uFlat.value
      .set(l[0] * 0.35, l[1] * 0.35, l[2] * 0.35)
      .multiplyScalar(ROOM[m.userData.room].u.uLamp.value + 0.15);
  }
  if (doll) return;
  _m.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse);
  _f.setFromProjectionMatrix(_m);
  for (const m of U.mirrors) {
    if (!ROOM[m.userData.room].g.visible || !m.visible) continue;
    _v.copy(cam.position).sub(m.userData.c);
    if (_v.dot(m.userData.n) <= 0.05) continue;
    if (!_f.intersectsSphere(m.geometry.boundingSphere)) continue;
    const d = (_v.length() / m.userData.r) * (m.userData.room == U.room ? 1 : 5);
    if (d < bd) {
      bd = d;
      best = m;
    }
  }
  if (!best || cam.position.distanceTo(best.userData.c) / best.userData.r > 15) return;
  const n = best.userData.n,
    c = best.userData.c,
    vc = U.mcam,
    view = c.clone().sub(cam.position).reflect(n).negate().add(c),
    rot = new THREE.Matrix4().extractRotation(cam.matrixWorld),
    look = new THREE.Vector3(0, 0, -1).applyMatrix4(rot).add(cam.position),
    tg = c.clone().sub(look).reflect(n).negate().add(c);
  vc.position.copy(view);
  vc.up.set(0, 1, 0).applyMatrix4(rot).reflect(n);
  vc.lookAt(tg);
  vc.far = cam.far;
  vc.updateMatrixWorld();
  vc.projectionMatrix.copy(cam.projectionMatrix);
  const t = best.material.uniforms.uTMx.value;
  t.set(0.5, 0, 0, 0.5, 0, 0.5, 0, 0.5, 0, 0, 0.5, 0.5, 0, 0, 0, 1)
    .multiply(vc.projectionMatrix)
    .multiply(vc.matrixWorldInverse)
    .multiply(best.matrixWorld);
  _p.setFromNormalAndCoplanarPoint(n, c.clone().addScaledVector(n, 0.02)).applyMatrix4(vc.matrixWorldInverse);
  const cp = new THREE.Vector4(_p.normal.x, _p.normal.y, _p.normal.z, _p.constant),
    e = vc.projectionMatrix.elements,
    q = new THREE.Vector4((Math.sign(cp.x) + e[8]) / e[0], (Math.sign(cp.y) + e[9]) / e[5], -1, (1 + e[10]) / e[14]);
  cp.multiplyScalar(2 / cp.dot(q));
  e[2] = cp.x;
  e[6] = cp.y;
  e[10] = cp.z + 1;
  e[14] = cp.w;
  vc.projectionMatrixInverse.copy(vc.projectionMatrix).invert();
  const uc = U.uCam.value.clone();
  U.uCam.value.copy(vc.position);
  U.uTM.value = 0;
  best.visible = false;
  R.setRenderTarget(U.mrt);
  R.clear();
  R.render(scene, vc);
  R.setRenderTarget(null);
  best.visible = true;
  U.uTM.value = 1;
  U.uCam.value.copy(uc);
  best.material.uniforms.tR.value = U.mrt.texture;
  best.material.uniforms.uHas.value = 1;
}
