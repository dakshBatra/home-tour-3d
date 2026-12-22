// The flight from the dollhouse down into a room.

// from the dollhouse down into a room, without a cut
let V = null;
function dive(k) {
  const j = (S.floor ? JUMP : GJ)[k];
  if (!j) {
    jump(k);
    return;
  }
  for (const m of Object.values(MOV)) if (m.kind == 'door' && m.label != 'Shower door') m.want = 0;
  const p = [j[0], j[1]],
    gz = S.floor ? 0 : ground(j[0], j[1], 0),
    e = new THREE.Vector3(p[0], p[1], gz + EYE),
    yaw = Math.atan2(j[3] - j[1], j[2] - j[0]),
    pit = j[4] ?? -0.05;
  const P0 = cam.position.clone();
  V = {
    k,
    t: 0,
    T: CALM ? 0.01 : 3.1,
    p0: P0,
    p1: new THREE.Vector3(
      lerp(e.x, P0.x, 0.12) - Math.cos(yaw) * 3,
      lerp(e.y, P0.y, 0.12) - Math.sin(yaw) * 3,
      e.z + 19,
    ),
    p2: e,
    l0: S.doll ? new THREE.Vector3(S.doll.x, S.doll.y, 2) : e,
    l1: new THREE.Vector3(
      e.x + Math.cos(yaw) * 9 * Math.cos(pit),
      e.y + Math.sin(yaw) * 9 * Math.cos(pit),
      e.z + Math.sin(pit) * 9,
    ),
    f0: cam.fov,
    yaw,
    pit,
    z: gz,
  };
  S.mode = 'dive';
  $('toast').classList.remove('show');
  hud();
}
function diveCam(dt) {
  V.t += dt;
  const t = ez(V.t / V.T),
    a = (1 - t) * (1 - t),
    b = 2 * t * (1 - t),
    c = t * t;
  cam.position.set(
    a * V.p0.x + b * V.p1.x + c * V.p2.x,
    a * V.p0.y + b * V.p1.y + c * V.p2.y,
    a * V.p0.z + b * V.p1.z + c * V.p2.z,
  );
  {
    const q = ez(t * 1.25);
    _v.lerpVectors(V.l0, V.l1, q);
    cam.up.set(0, 0, 1);
    cam.lookAt(_v);
  }
  cam.aspect = innerWidth / innerHeight;
  cam.fov = lerp(V.f0, FOV(), t);
  cam.near = clamp((cam.position.z - 9) * 0.3, 0.08, 2);
  cam.updateProjectionMatrix();
  const z = cam.position.z;
  U.uClip.value = z > 9.6 ? 8 : 8 + (9.6 - z) * 1.3;
  U.caps.visible = S.floor > 0 && U.uClip.value < 8.02;
  U.uDoll.value = 1 - smooth(0.72, 0.98, V.t / V.T);
  if (V.t >= V.T) {
    const v = V;
    V = null;
    S.x = v.p2.x;
    S.y = v.p2.y;
    S.z = S.sz = v.z;
    S.yaw = v.yaw;
    S.pitch = v.pit;
    S.vx = S.vy = 0;
    S.mode = 'doll';
    undoll(true);
    const p = { x: S.x, y: S.y };
    push(p, RAD);
    S.x = p.x;
    S.y = p.y;
    S.room = '';
    roomLabel();
    if (S.kb) $('view').focus();
    return true;
  }
}
