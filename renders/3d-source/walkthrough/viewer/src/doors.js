// Doors, drawers, cupboards, gates and fans: moving them, and finding the one you point at.

// doors, drawers, cupboards
const M1 = new THREE.Matrix4(),
  M2 = new THREE.Matrix4();
function pose(m) {
  const k = m.open * m.open * (3 - 2 * m.open);
  if (m.t == 'hinge') {
    M1.makeTranslation(m.pivot[0], m.pivot[1], 0);
    M2.makeRotationZ((m.ang * k * Math.PI) / 180);
    const o = m.p0 || m.pivot;
    m.g.matrix
      .copy(M1)
      .multiply(M2)
      .multiply(M1.makeTranslation(-o[0], -o[1], 0));
  } else if (m.t == 'slide') m.g.matrix.makeTranslation(m.vec[0] * k, m.vec[1] * k, 0);
  m.g.matrixWorldNeedsUpdate = true;
}
function toggle(m, w) {
  if (m.kind == 'lift') {
    liftDoors(w ?? !m.want);
    return;
  }
  m.want = w === undefined ? (m.want ? 0 : 1) : w ? 1 : 0;
  tick(m.want ? 660 : 520);
}
let AC = null;
function tick(f) {
  if (!S.sound) return;
  try {
    AC = AC || new (window.AudioContext || window.webkitAudioContext)();
    const o = AC.createOscillator(),
      g = AC.createGain();
    o.frequency.value = f * 0.25;
    o.type = 'triangle';
    g.gain.setValueAtTime(0.05, AC.currentTime);
    g.gain.exponentialRampToValueAtTime(0.0005, AC.currentTime + 0.18);
    o.connect(g).connect(AC.destination);
    o.start();
    o.stop(AC.currentTime + 0.2);
  } catch (e) {}
}
function liftDoors(w) {
  for (const m of MV_BY.lift) m.want = w ? 1 : 0;
}
function animDoors(dt) {
  let ch = false,
    sh = false;
  for (const m of Object.values(MOV)) {
    if (m.kind == 'fan') {
      const a = (m.sp = lerp(m.sp ?? 1, 1, 0.02)) * S.t * 1.9 + m.c.x;
      if (m.g.parent.visible) {
        const [x, y] = m.pivot;
        M1.makeTranslation(x, y, 0);
        M2.makeRotationZ(-a * 3.2);
        m.g.matrix
          .copy(M1)
          .multiply(M2)
          .multiply(M1.makeTranslation(-x, -y, 0));
        m.g.matrixWorldNeedsUpdate = true;
      }
      continue;
    }
    if (m.open != m.want) {
      const v = dt / (m.kind == 'door' ? 0.9 : 0.6);
      m.open = m.want > m.open ? Math.min(m.want, m.open + v) : Math.max(m.want, m.open - v);
      pose(m);
      ch = true;
      if (m.kind != 'cab') sh = true;
      if (m.open == m.want && m.kind == 'door' && m.t == 'slide') sh = true;
    }
  }
  if (ch) {
    SEG = segs();
    if (sh) {
      U.shadowDirty = true;
      showKey = '';
    }
  }
  return ch;
}
const RC = new THREE.Raycaster();
let hot = null;
// gates have gaps between the slats: aim at the whole leaf
const GI = new THREE.Matrix4(),
  GR_ = new THREE.Ray(),
  GP = new THREE.Vector3();
function gateHit(m) {
  GI.copy(m.g.matrix).invert();
  GR_.copy(RC.ray).applyMatrix4(GI);
  if (!GR_.intersectBox(m.box, GP)) return null;
  GP.applyMatrix4(m.g.matrix);
  const d = GP.distanceTo(RC.ray.origin);
  return d < RC.far ? { distance: d, point: GP.clone() } : null;
}
function pick(nx, ny, reach = 9) {
  RC.setFromCamera({ x: nx, y: ny }, cam);
  RC.far = reach;
  let b = null;
  for (const m of Object.values(MOV)) {
    if (m.kind == 'fan' || !m.g.visible || !m.g.parent.visible) continue;
    if (m.c.distanceToSquared(cam.position) > 260) continue;
    const h = RC.intersectObjects(m.ms, false)[0] || (m.site && gateHit(m));
    if (h && (!b || h.distance < b.d)) b = { m, d: h.distance, p: h.point };
  }
  if (!b) return null;
  const o = cam.position,
    n = Math.ceil(b.d / 0.08);
  for (let i = 2; i < n - 9; i++) {
    const t = i / n,
      x = lerp(o.x, b.p.x, t),
      y = lerp(o.y, b.p.y, t),
      z = lerp(o.z, b.p.z, t);
    if (z > 6.9 || (S.floor == 0 && y < 2)) continue;
    const k = Math.floor((y - GR.y0) / GR.s) * GR.w + Math.floor((x - GR.x0) / GR.s);
    if (TALL[k] && Math.hypot(x - b.p.x, y - b.p.y) > 1.2) return null;
  }
  return b.m;
}
const verb = m =>
  ((m.label == 'Gate' ? MV_BY.Gate.some(q => q.want) : m.want) ? 'Close ' : 'Open ') +
  (m.kind == 'lift'
    ? 'the lift'
    : m.label == 'Gate'
      ? 'the gate'
      : m.label == 'Small gate'
        ? 'the small gate'
        : !S.floor && m.label == 'Main door'
          ? 'the lobby door'
          : m.label == 'Cabinet' ||
              m.label == 'Drawer' ||
              m.label == 'Wardrobe' ||
              m.label == 'Glass cabinet' ||
              m.label == 'Fridge'
            ? m.label.toLowerCase()
            : m.label
                .replace('Toilet door', 'toilet door')
                .replace('Shower door', 'shower door')
                .replace('Washing machine', 'washing machine')
                .replace('Balcony door', 'balcony door')
                .replace(
                  /^(Drawing room door|Bedroom door|Outer toilet door|Sliding door|Side gate)$/,
                  t => 'the ' + t.toLowerCase(),
                ));
