// The camera for walking, the dollhouse and the saved views.

// camera placement
function placeCam(dt) {
  const asp = innerWidth / innerHeight;
  cam.aspect = asp;
  cam.far = S.floor ? 1500 : 3600;
  if (S.mode == 'dive') {
    if (!diveCam(dt)) {
      cam.updateMatrixWorld();
      cam.matrixWorldInverse.copy(cam.matrixWorld).invert();
      U.uCam.value.copy(cam.position);
      return;
    }
  }
  if (S.mode == 'view') {
    const [p, t, lens] = H.views[S.view],
      hf = 2 * Math.atan(18 / lens),
      vf = 2 * Math.atan(Math.tan(hf / 2) / Math.max(asp, 0.6)),
      v169 = 2 * Math.atan((Math.tan(hf / 2) * 9) / 16);
    cam.fov = (Math.max(asp > 16 / 9 ? v169 : vf, v169) * 180) / Math.PI;
    if (cam.fov > 105) cam.fov = 105;
    cam.near = 0.06;
    cam.position.set(...p);
    cam.up.set(0, 0, 1);
    cam.lookAt(t[0], t[1], p[2]);
    cam.updateProjectionMatrix();
    cam.projectionMatrix.elements[9] += 2 * (t[2] - p[2]) * 0.02 * Math.min(asp, 16 / 9);
    cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert();
  } else if (S.mode == 'doll') {
    const D = S.doll;
    cam.fov = innerWidth < innerHeight ? 58 : 42;
    cam.near = 2;
    const c = Math.cos(D.el);
    cam.up.set(0, 0, 1);
    cam.position.set(D.x + Math.cos(D.az) * c * D.r, D.y + Math.sin(D.az) * c * D.r, 2 + Math.sin(D.el) * D.r);
    cam.lookAt(D.x, D.y, 2);
    cam.updateProjectionMatrix();
  } else {
    cam.fov = FOV();
    cam.near = 0.08;
    S.sz = lerp(S.sz ?? 0, S.z, 1 - Math.exp(-dt * 14));
    if (Math.abs(S.sz - S.z) > 3) S.sz = S.z;
    cam.up.set(0, 0, 1);
    cam.position.set(S.x, S.y, S.sz + EYE + (CALM ? 0 : S.bob || 0));
    const c = Math.cos(S.pitch);
    cam.lookAt(S.x + Math.cos(S.yaw) * c, S.y + Math.sin(S.yaw) * c, cam.position.z + Math.sin(S.pitch));
    cam.updateProjectionMatrix();
  }
  cam.updateMatrixWorld();
  cam.matrixWorldInverse.copy(cam.matrixWorld).invert();
  U.uCam.value.copy(cam.position);
}
