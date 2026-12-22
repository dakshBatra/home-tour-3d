// The camera outside: the opening flight, the front view, and fitting the dollhouse on the screen.

// camera for the outside shots: a target, two angles and a distance
const X = {
  ph: '',
  t: 0,
  f: -1,
  hov: -1,
  lamp: [0, 0.5, 0.5, 0.5, 0.5],
  s: 0,
  fade: 0,
  clip: 99,
  mx: 0,
  my: 0,
  sx: 0,
  sy: 0,
};
const fit = (w, h, fov) => {
    const a = innerWidth / innerHeight,
      v = Math.tan((fov * Math.PI) / 360);
    return Math.max(h / 2 / v, w / 2 / (v * a));
  },
  POR = () => innerWidth < innerHeight;
// the front view on an upright screen: the building, from the gate to the roof, fills the space between the name and the list of floors
let _hero;
function heroTall() {
  const H = innerHeight,
    key = innerWidth + ' ' + H;
  if (_hero?.key != key) {
    const roof = 69,
      gate = -4,
      top = $('brand').offsetTop + $('brand').offsetHeight + 14,
      bottom = Math.max($('pickbox').offsetTop - 8, top + H * 0.3),
      tv = Math.tan((60 * Math.PI) / 360),
      // no further back than 150 ft, or the trees in the park get in the way (on a very short screen the list then hides the gate)
      r = clamp((H * (roof - gate)) / (2 * tv * (bottom - top)) + 8, fit(40, 1, 60), 150),
      z = roof - ((H / 2 - top) * 2 * tv * (r - 8)) / H;
    // the lower it has to aim, the more it looks down, so that the camera itself stays 22 ft up
    _hero = { key, z, r, el: Math.max(0.045, Math.asin(Math.min(0.6, (22 - z) / r))) };
  }
  return { x: 4.4, y: 0, z: _hero.z, az: -Math.PI / 2, el: _hero.el, r: _hero.r, fov: 60 };
}
const C = {
  far: () => ({ x: -6, y: 0, z: 52, az: -Math.PI / 2 - 0.42, el: 0.17, r: POR() ? 430 : 372, fov: POR() ? 56 : 38 }),
  hero: () => (POR() ? heroTall() : { x: 9.9, y: 0, z: 31, az: -Math.PI / 2, el: 0.045, r: fit(64, 85, 46) + 5, fov: 46 }),
  close: f => {
    const p = POR(),
      fov = p ? 60 : 46;
    return { x: 4.4, y: 4, z: f * H.RS + 5.2, az: -Math.PI / 2, el: f ? 0.02 : 0.21, r: fit(40, 17, fov) + 9.6, fov };
  },
  doll: f => {
    // going back out starts from the model as the visitor left it, turned and zoomed
    const D = (X.ph == 'exit' && C._d) || dollCam(f);
    return { x: D.x, y: D.y, z: f * H.RS + 2, az: D.az, el: D.el, r: D.r, fov: POR() ? 58 : 42 };
  },
};
const _dc = {};
function dollCam(f, top) {
  const k = [innerWidth, innerHeight, f, top ? 1 : 0, document.body.classList.contains('clean') ? 1 : 0].join();
  if (!_dc[k]) _dc[k] = dollFit(dollCam0(f, top), f);
  const D = _dc[k];
  return { x: D.x, y: D.y, r: D.r, az: D.az, el: D.el };
}
// the screen area the model can use: clear of the notch, the menu bar and the info panel (measured from the page's own CSS)
function dollFree(f) {
  const W = innerWidth,
    H = innerHeight;
  let e = $('sabox');
  if (!e) {
    e = document.createElement('div');
    e.id = 'sabox';
    e.style.cssText =
      'position:fixed;left:0;top:0;width:0;height:0;visibility:hidden;pointer-events:none;padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left)';
    document.body.appendChild(e);
  }
  const cs = getComputedStyle(e),
    F = {
      l: 14 + (parseFloat(cs.paddingLeft) || 0),
      t: 12 + (parseFloat(cs.paddingTop) || 0),
      r: W - 14 - (parseFloat(cs.paddingRight) || 0),
      b: H - 12,
    },
    br = $('bar').getBoundingClientRect();
  if (br.height) F.b = Math.min(F.b, br.top - 10);
  const w = $('whobox'),
    bc = document.body.classList,
    pn = bc.contains('pan');
  if (typeof whoFill == 'function') whoFill(f);
  bc.remove('pan');
  const o = w.style.cssText;
  w.style.cssText = o + ';display:block;visibility:hidden;animation:none';
  const q = w.getBoundingClientRect();
  w.style.cssText = o;
  if (pn) bc.add('pan');
  if (q.width && q.height) {
    let best = F,
      ba = -1;
    for (const c of [
      { ...F, r: Math.min(F.r, q.left - 12) },
      { ...F, t: Math.max(F.t, q.bottom + 10) },
      { ...F, l: Math.max(F.l, q.right + 12) },
      { ...F, b: Math.min(F.b, q.top - 10) },
    ]) {
      const a = Math.max(0, c.r - c.l) * Math.max(0, c.b - c.t);
      if (a > ba) {
        ba = a;
        best = c;
      }
    }
    return best;
  }
  return F;
}
// pull the camera back and slide it until the whole floor (and, at ground level, the car parked outside) sits inside that area
function dollFit(D, f, nt) {
  const D0 = { ...D },
    F = dollFree(f),
    W = innerWidth,
    H = innerHeight,
    fw = F.r - F.l,
    fh = F.b - F.t;
  if (fw < 80 || fh < 80) return D;
  const tv = Math.tan(((POR() ? 58 : 42) * Math.PI) / 360),
    a = W / H,
    P = [],
    box = (x0, x1, y0, y1, z1) => {
      for (const x of [x0, x1]) for (const y of [y0, y1]) for (const z of [0, z1]) P.push([x, y, z]);
    };
  if (f === 0) {
    box(-12.6, 21.4, -16, 58.6, 8);
    box(-6, -3.6, -28.5, -22, 2);
  } else box(-12.2, 21, -5.8, 55.8, 8);
  // room labels too, at their real size, so a wide label near the edge is not tucked under the panel
  const T = $('tags'),
    og = T.dataset.g,
    TG = [];
  T.dataset.g = f ? 1 : 0;
  if (!nt)
    for (const e of T.children) {
      if (!!e.dataset.g != !f) continue;
      const t = (f ? TAGP : GTAG)[e.dataset.r];
      if (!t) continue;
      const o = e.style.cssText;
      e.style.cssText = o + ';display:block;visibility:hidden';
      const tw = e.offsetWidth,
        th = e.offsetHeight;
      e.style.cssText = o;
      if (tw)
        TG.push([
          t[0],
          t[1],
          f ? (e.dataset.r == 'stairs' ? 3 : 0.5) : t[1] > 50 || t[1] < -6 ? 1 : 5.4,
          tw + 6,
          th + 4,
        ]);
    }
  T.dataset.g = og;
  for (let i = 0; i < 12; i++) {
    const c = Math.cos(D.el),
      s = Math.sin(D.el),
      ca = Math.cos(D.az),
      sa = Math.sin(D.az),
      cx = D.x + ca * c * D.r,
      cy = D.y + sa * c * D.r,
      cz = 2 + s * D.r;
    let x0 = 1e9,
      x1 = -1e9,
      y0 = 1e9,
      y1 = -1e9;
    const pr = (px, py, pz) => {
      const vx = px - cx,
        vy = py - cy,
        vz = pz - cz,
        X = -sa * vx + ca * vy,
        Y = -s * ca * vx - s * sa * vy + c * vz,
        Z = Math.max(1, -(ca * c * vx + sa * c * vy + s * vz));
      return [((X / (Z * tv * a) + 1) * W) / 2, ((1 - Y / (Z * tv)) * H) / 2];
    };
    for (const [px, py, pz] of P) {
      const [u, v] = pr(px, py, pz);
      x0 = Math.min(x0, u);
      x1 = Math.max(x1, u);
      y0 = Math.min(y0, v);
      y1 = Math.max(y1, v);
    }
    // labels are pushed apart where they crowd (as dollTags does), so fit them where they will really end up
    for (const t of spreadTags(
      TG.map(([px, py, pz, w, h]) => {
        const [x, y] = pr(px, py, pz);
        return { x, y, w, h };
      }),
    )) {
      x0 = Math.min(x0, t.x - t.w / 2);
      x1 = Math.max(x1, t.x + t.w / 2);
      y0 = Math.min(y0, t.y - t.h / 2);
      y1 = Math.max(y1, t.y + t.h / 2);
    }
    const k = Math.max((x1 - x0) / fw, (y1 - y0) / fh),
      m = (2 * D.r * tv) / H;
    let dx, dy;
    if (k > 1.004) {
      dx = (F.l + F.r - x0 - x1) / 2;
      dy = (F.t + F.b - y0 - y1) / 2;
      D.r *= Math.min(k, 1.8);
    } else {
      dx = x0 < F.l ? F.l - x0 : x1 > F.r ? F.r - x1 : 0;
      dy = y0 < F.t ? F.t - y0 : y1 > F.b ? F.b - y1 : 0;
      if (Math.abs(dx) < 0.5 && Math.abs(dy) < 0.5) break;
    }
    D.x += (sa * dx - (ca * dy) / s) * m;
    D.y += (-ca * dx - (sa * dy) / s) * m;
  }
  // on a very short screen the names alone can need more height than there is: pulling back then only crowds them more, and the model
  // shrinks to a speck. If that happens, fit the model without its names
  if (!nt && D.r > D0.r * 2.2) return dollFit(D0, f, true);
  return D;
}
function dollCam0(f, top) {
  const p = POR(),
    tv = Math.tan(((p ? 58 : 42) * Math.PI) / 360),
    th = (tv * innerWidth) / innerHeight,
    g = f === 0,
    L = g ? 80 : 62,
    yc = g ? 18 : 24.8;
  if (top)
    return {
      x: 4.4,
      y: 24.8,
      r: Math.max((p ? 33 : 62) / 2 / th, ((p ? 62 : 33) * Math.sin(1.27)) / 2 / tv) * 1.09 + (p ? 13 : 11),
      az: p ? -Math.PI / 2 : 0,
      el: p ? 1.2 : 1.27,
    };
  const el = p ? 1.12 : 0.98,
    az = p ? -Math.PI / 2 : -Math.PI / 2 + 0.72,
    W = innerWidth,
    tp = p ? th : (tv * Math.max(W - 330, W * 0.55)) / innerHeight,
    r =
      Math.max((p ? 37 : g ? 73 : 66) / 2 / tp, ((p ? L * 1.05 : L * 0.98) * Math.sin(el)) / 2 / tv) *
        (p ? 1.06 : 1.13) +
      (p ? 12 : 9),
    d = p ? 0 : ((165 - 0.05 * W) * 2 * r * tv) / innerHeight;
  return { x: (p ? 4.4 : 10.5) - Math.sin(az) * d, y: yc - (p ? (g ? -1.5 : 4) : 5.5) + Math.cos(az) * d, r, az, el };
}
const mixC = (a, b, t) => {
  const o = {};
  for (const k in a) o[k] = k == 'r' ? Math.exp(lerp(Math.log(a.r), Math.log(b.r), t)) : lerp(a[k], b[k], t);
  return o;
};
function aim(c) {
  cam.fov = c.fov;
  cam.aspect = innerWidth / innerHeight;
  cam.near = c.r > 40 ? 1.5 : 0.6;
  cam.far = 3600;
  const q = Math.cos(c.el);
  cam.up.set(0, 0, 1);
  cam.position.set(c.x + Math.cos(c.az) * q * c.r, c.y + Math.sin(c.az) * q * c.r, c.z + Math.sin(c.el) * c.r);
  cam.lookAt(c.x, c.y, c.z);
  cam.updateProjectionMatrix();
  cam.updateMatrixWorld();
  cam.matrixWorldInverse.copy(cam.matrixWorld).invert();
  U.uCam.value.copy(cam.position);
}
const TIN = 7.2,
  TEN = 6.6,
  CALM = matchMedia('(prefers-reduced-motion:reduce)').matches;
function extCam(dt) {
  X.sx = lerp(X.sx, X.mx, 1 - Math.exp(-dt * 2.5));
  X.sy = lerp(X.sy, X.my, 1 - Math.exp(-dt * 2.5));
  let c;
  X.s = X.fade = 0;
  X.clip = 99;
  X.ob = 0;
  if (X.ph == 'intro') {
    X.t += dt;
    const u = X.t / TIN,
      t = ez(Math.min(1, 0.02 + u * 0.98)),
      a = C.far(),
      b = C.hero();
    c = mixC(a, b, t);
    c.el = lerp(a.el, b.el, Math.pow(t, 0.8));
    c.x += Math.sin(t * Math.PI) * -4;
    if (u >= 1) picking();
  } else if (X.ph == 'pick') {
    c = C.hero();
    X.t += dt;
    const k = POR() || CALM ? 0 : 1,
      q = eo(X.t / 1.2);
    c.az += (X.sx * 0.05 + Math.sin(X.t * 0.21) * 0.012) * k * q;
    c.el = Math.max(0.012, c.el + (X.sy * 0.02 + Math.sin(X.t * 0.17) * 0.006) * k * q);
  } else {
    X.t += dt * (X.ph == 'exit' ? -1.55 : 1);
    const t = X.t,
      f = X.f,
      a = ez(t / 1.9),
      s = ez((t - 1.75) / 2.0);
    X.s = s;
    X.fade = smooth(2.1, 3.7, t);
    X.clip = t < 1.75 ? 99 : lerp(12.2, 8, smooth(1.8, 3.0, t));
    X.ob = ez((t - 2.9) / (TEN - 2.9));
    c = mixC(mixC(X.from || C.hero(), C.close(f), a), C.doll(f), X.ob);
    if (X.ph == 'enter' && t >= TEN) {
      arrive(f);
      return false;
    }
    if (X.ph == 'exit' && t <= 0) {
      picking();
      c = C.hero();
    }
  }
  aim(c);
  return true;
}
