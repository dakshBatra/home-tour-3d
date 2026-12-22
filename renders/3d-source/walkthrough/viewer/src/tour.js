// The guided tour.

// guided tour
const TOUR = [
    ['stairs', 'living'],
    ['living'],
    ['dining'],
    ['kitchen'],
    ['wet'],
    ['bed1'],
    ['dress1'],
    ['toilet1'],
    ['fbal'],
    ['bed2'],
    ['store'],
    ['wash'],
    ['rbal'],
    ['dress2'],
    ['toilet2'],
  ].map(a => a[0]),
  TOUR4 = TOUR.filter(k => k != 'dress2' && k != 'store' && k != 'wash' && k != 'dining').map(k =>
    k == 'bed2' ? 'theatre' : k == 'bed1' ? 'lounge' : k,
  );
let T = null;
const TL = () => (S.floor == 4 ? TOUR4 : S.floor ? TOUR : GTOUR),
  TJ = k => (S.floor ? JP(k) : GJ[k]),
  TN = k => (S.floor ? NAMES[S.floor == 4 && k == 'living' ? 'living4' : k] : GN[k]);
function startTour(i = 0) {
  $('toast').classList.remove('show');
  leaveView();
  panel(null);
  S.lift = null;
  if (!S.floor) {
    S.z = 0;
    useGrid(0);
  }
  for (const m of Object.values(MOV))
    if (m.kind != 'fan' && m.kind != 'cab') {
      m.want = m.open = 0;
      pose(m);
    }
  SEG = segs();
  U.shadowDirty = true;
  showKey = '';
  document.exitPointerLock?.();
  S.mode = 'tour';
  S.keys = {};
  S.hold = false;
  T = { i: -1, ph: 'go', t: 0, play: true };
  document.body.classList.add('touring');
  tourGo(i, true);
  hud();
}
function tourGo(i, cut) {
  if (i >= TL().length) {
    tourEnd();
    return;
  }
  i = Math.max(0, i);
  const j = TJ(TL()[i]);
  T.i = i;
  T.t = 0;
  const tl = $('tcount');
  tl.textContent = i + 1 + ' / ' + TL().length;
  if (cut) {
    const go = () => {
      lookTo(...j);
      T.ph = 'look';
      T.t = 0;
      T.y0 = S.yaw;
      tourLabel();
    };
    if (i == 0 && !T.b) {
      T.b = 1;
      go();
    } else fade(go);
    T.ph = 'wait';
    if (i == 0 && T.b == 1) {
      T.b = 2;
      T.ph = 'look';
    }
    return;
  }
  const r = route([S.x, S.y], j);
  if (!r || r.length < 2) {
    fade(() => {
      lookTo(...j);
      T.ph = 'look';
      T.y0 = S.yaw;
      tourLabel();
    });
    T.ph = 'wait';
    return;
  }
  T.path = r;
  T.d = 0;
  T.L = [0];
  for (let k = 1; k < r.length; k++) T.L.push(T.L[k - 1] + Math.hypot(r[k][0] - r[k - 1][0], r[k][1] - r[k - 1][1]));
  T.ph = 'go';
  T.lb = 0;
}
function tourLabel() {
  setLabel(TN(TL()[T.i]));
  const l = $('label');
  l.classList.remove('show');
  void l.offsetWidth;
  l.classList.add('show', 'stay');
}
const angd = (a, b) => {
  let d = (b - a) % (2 * Math.PI);
  if (d > Math.PI) d -= 2 * Math.PI;
  if (d < -Math.PI) d += 2 * Math.PI;
  return d;
};
function along(d) {
  const { path: p, L } = T;
  d = clamp(d, 0, L[L.length - 1]);
  let k = 1;
  while (k < L.length - 1 && L[k] < d) k++;
  const t = (d - L[k - 1]) / Math.max(L[k] - L[k - 1], 1e-6);
  return [lerp(p[k - 1][0], p[k][0], t), lerp(p[k - 1][1], p[k][1], t)];
}
function tourStep(dt) {
  if (!T.play || T.ph == 'wait') return;
  T.t += dt;
  if (T.ph == 'go') {
    const D = T.L[T.L.length - 1];
    // open doors that are just ahead, wait for them; close them again behind
    let block = false;
    for (const m of doorsHere()) {
      const c =
        m.kind == 'door' && m.t == 'hinge'
          ? [
              m.pivot[0] + (Math.cos((m.a0 * Math.PI) / 180) * m.len) / 2,
              m.pivot[1] + (Math.sin((m.a0 * Math.PI) / 180) * m.len) / 2,
            ]
          : m.kind == 'door'
            ? [(m.seg[0] + m.seg[2]) / 2, m.seg[1]]
            : null;
      if (!c || m.label == 'Shower door') continue;
      let hit = -1;
      for (let q = 0; q < 7.5; q += 0.25) {
        const p = along(T.d + q);
        if (Math.hypot(p[0] - c[0], p[1] - c[1]) < (m.t == 'slide' ? 2.4 : 1.5)) {
          hit = q;
          break;
        }
      }
      if (hit >= 0 && T.d + hit <= D) {
        if (!m.want) toggle(m, 1);
        if (m.open < 0.93 && hit < (m.t == 'slide' ? 2.6 : 4.2)) block = true;
      } else if (m.want && Math.hypot(S.x - c[0], S.y - c[1]) > 6.5 && m.t != 'slide') toggle(m, 0);
    }
    const rem = D - T.d,
      v = block ? 0 : Math.min(5.0, 0.7 + rem * 1.6);
    T.v = lerp(T.v || 0, v, 1 - Math.exp(-dt * 5));
    T.d += T.v * dt;
    const p = along(T.d);
    S.x = p[0];
    S.y = p[1];
    S.z = S.floor ? 0 : ground(p[0], p[1], 0);
    S.bp = (S.bp || 0) + T.v * dt * 1.15;
    S.bob = Math.sin(S.bp * 2.4) * 0.02 * Math.min(T.v / 5, 1);
    const a = along(T.d + 3.2),
      j = TJ(TL()[T.i]),
      ty = rem < 3.4 ? Math.atan2(j[3] - S.y, j[2] - S.x) : Math.atan2(a[1] - S.y, a[0] - S.x);
    S.yaw += angd(S.yaw, ty) * (1 - Math.exp(-dt * 2.6));
    S.pitch = lerp(S.pitch, -0.05, 0.04);
    if (
      !T.lb &&
      (S.floor
        ? rem < 5 || roomAt(S.x, S.y) == (TL()[T.i] == 'dining' ? 'living' : TL()[T.i] == 'wet' ? 'kitchen' : TL()[T.i])
        : rem < 4) &&
      (!S.floor || ((TL()[T.i] != 'dining' || rem < 4) && (TL()[T.i] != 'wet' || rem < 3)))
    ) {
      T.lb = 1;
      tourLabel();
    }
    if (rem < 0.06 || T.t > 40) {
      T.ph = 'look';
      T.t = 0;
      T.y0 = S.yaw;
    }
  } else if (T.ph == 'look') {
    const j = TJ(TL()[T.i]),
      b = Math.atan2(j[3] - j[1], j[2] - j[0]),
      big = !S.floor || ['living', 'dining', 'bed1', 'bed2', 'kitchen', 'theatre'].includes(TL()[T.i]),
      A = big ? 0.75 : 0.55,
      D = big ? 8.5 : 6.2,
      u = T.t / D;
    S.bob = lerp(S.bob || 0, 0, 0.1);
    const ty = b + Math.sin(u * Math.PI * 2) * A * Math.min(1, T.t);
    S.yaw += angd(S.yaw, ty) * (1 - Math.exp(-dt * 3));
    S.pitch = lerp(S.pitch, S.floor ? -0.07 : (j[4] ?? -0.07), 0.03);
    if (T.t > D) tourGo(T.i + 1);
  }
}
function endTour() {
  if (S.mode != 'tour') return;
  T = null;
  S.mode = 'walk';
  document.body.classList.remove('touring');
  $('label').classList.remove('stay');
  S.z = S.floor ? 0 : ground(S.x, S.y, 0);
  hud();
}
function tourEnd() {
  endTour();
  fade(() => doll());
  toast(
    S.floor
      ? 'That was every room. This is the whole floor with the roof off.'
      : 'That was the ground floor. Pick a spot, or go back to the building.',
    5200,
  );
}
