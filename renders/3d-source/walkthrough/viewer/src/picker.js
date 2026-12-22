// Choosing a floor on the building, and going back to it.

// floor picker
const FB = f => [-12.2, 21.1, -5.8, 56, f ? f * H.RS - 0.75 : -0.6, f ? f * H.RS + H.RS - 0.8 : H.RS - 0.8];
function floorAt(nx, ny) {
  RC.setFromCamera({ x: nx, y: ny }, cam);
  const o = RC.ray.origin,
    d = RC.ray.direction;
  let b = -1,
    bt = 1e9;
  for (let f = 0; f < 5; f++) {
    const q = FB(f);
    let a = -1e9,
      z = 1e9;
    for (let i = 0; i < 3; i++) {
      const p = [o.x, o.y, o.z][i],
        v = [d.x, d.y, d.z][i] || 1e-9,
        t1 = (q[i * 2] - p) / v,
        t2 = (q[i * 2 + 1] - p) / v;
      a = Math.max(a, Math.min(t1, t2));
      z = Math.min(z, Math.max(t1, t2));
    }
    if (z >= a && a > 0 && a < bt) {
      bt = a;
      b = f;
    }
  }
  return b;
}
function hover(f) {
  if (X.hov == f) return;
  X.hov = f;
  document.querySelectorAll('#floors button').forEach(b => b.classList.toggle('on', +b.dataset.f == f));
  $('view').style.cursor = f >= 0 ? 'pointer' : '';
  if (f >= 0) {
    $('fnum').textContent = f || 'G';
    $('fname').textContent = OWN[f];
    $('fdet').textContent = FDET[f];
  }
}
function outline() {
  const f = X.hov,
    on = f >= 0;
  $('ov').style.display = on ? 'block' : 'none';
  $('ftag').style.display = on ? 'flex' : 'none';
  if (!on) return;
  const q = FB(f),
    P = [],
    w = innerWidth,
    h = innerHeight;
  for (const x of [0, 1])
    for (const y of [q[2], q[2] + 8])
      for (const z of [4, 5]) {
        _v.set(q[x], y, q[z]).project(cam);
        P.push([(_v.x * 0.5 + 0.5) * w, (-_v.y * 0.5 + 0.5) * h]);
      }
  P.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const cr = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]),
    hf = L => {
      const r = [];
      for (const p of L) {
        while (r.length > 1 && cr(r[r.length - 2], r[r.length - 1], p) <= 0) r.pop();
        r.push(p);
      }
      r.pop();
      return r;
    },
    hu = hf(P).concat(hf([...P].reverse()));
  $('ovp').setAttribute('points', hu.map(p => p.map(v => v.toFixed(1)).join()).join(' '));
  const l = Math.min(...hu.map(p => p[0])),
    m = hu.filter(p => p[0] < l + 30),
    y = m.reduce((a, p) => a + p[1], 0) / m.length,
    t = $('ftag'),
    tw = t.offsetWidth,
    th = t.offsetHeight,
    tx = Math.max(10, l - tw - 46),
    ty = clamp(y - th / 2 - 26, 70, h - th - 20);
  if (POR()) {
    t.style.display = 'none';
    $('ovl').setAttribute('points', '');
    return;
  }
  t.style.transform = `translate(${tx}px,${ty}px)`;
  $('ovl').setAttribute(
    'points',
    `${l},${y.toFixed(1)} ${l - 22},${y.toFixed(1)} ${tx + tw},${(ty + th / 2).toFixed(1)}`,
  );
}
function dusk() {
  let a = 14,
    b = 20;
  for (let i = 0; i < 24; i++) {
    const m = (a + b) / 2;
    sunAt(S.doy, m).alt > -4.4 ? (a = m) : (b = m);
  }
  return Math.round(a * 20) / 20;
}
function setX(ph) {
  X.ph = ph;
  document.body.dataset.ext = ph;
  if (ph != 'pick') {
    hover(-1);
    $('ov').style.display = $('ftag').style.display = 'none';
  }
}
function extOn() {
  S.mode = 'ext';
  S.lift = null;
  S.keys = {};
  S.hold = false;
  padOff();
  document.exitPointerLock?.();
  panel(null);
  $('label').classList.remove('show');
  $('toast').classList.remove('show');
  U.shadowDirty = true;
  showKey = '';
  copies();
  hud();
}
function startIntro() {
  extOn();
  X.t = 0;
  X.f = -1;
  setX('intro');
  if (CALM) picking();
}
function picking() {
  X.t = 0;
  X.f = -1;
  X.from = null;
  clipOn(false);
  setX('pick');
  if (S.kb) setTimeout(() => X.ph == 'pick' && $('floors').children[4 - S.floor]?.focus(), 60);
  if (S.q < 1 && !S.up) {
    S.q = 1;
    size();
  }
}
function chooseFloor(f) {
  if (S.mode != 'ext' || X.ph == 'enter' || X.ph == 'exit' || !roomsHere(f)) return;
  tick(640);
  if (X.ph == 'intro') {
    const a = C.far(),
      b = C.hero();
    X.from = mixC(a, b, ez(X.t / TIN));
  } else X.from = null;
  X.f = f;
  X.t = 0;
  if (f) setPano(f);
  clipOn(true);
  setX('enter');
  S.room = '';
  if (CALM) X.t = TEN;
}
function arrive(f) {
  S.mode = 'walk';
  setFloor(f, true);
  doll(true);
  setX('');
  if (S.kb) $('wwalk').focus();
}
function toBuilding() {
  if (S.mode == 'ext') return;
  if (!CALM && S.mode == 'doll' && Math.abs(S.doll.az - dollCam(S.floor).az) < 9) {
    const D = S.doll,
      f = S.floor;
    undoll(true);
    extOn();
    X.f = f;
    X.t = TEN;
    clipOn(true);
    setX('exit');
    X.lamp = X.lamp.map((v, i) => (i == f ? 1 : 0.1));
    D.az = ((((D.az + Math.PI * 1.5) % TAU) + TAU) % TAU) - Math.PI * 1.5;
    C._d = D;
    return;
  }
  fade(() => {
    leaveView();
    endTour();
    undoll(true);
    extOn();
    picking();
    S.exp = 0;
  });
}
