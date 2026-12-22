// The walking map: walls, furniture, moving doors, stairs, and taking a step.

// walking map
function buildGrid(b, G) {
  const [x0, y0, s, w, h] = G,
    n = w * h;
  GR = { x0, y0, s, w, h };
  const bit = i => (b[i >> 3] >> (7 - (i & 7))) & 1,
    o = new Uint8Array(n);
  TALL = new Uint8Array(n);
  FURN = new Uint8Array(n);
  for (let i = 0; i < n; i++) {
    o[i] = bit(i);
    TALL[i] = bit(n + i);
    FURN[i] = bit(2 * n + i);
  }
  GR.occ = o;
  const INF = 1e6,
    f = new Float32Array(n);
  for (let i = 0; i < n; i++) f[i] = o[i] ? 0 : INF;
  const m = Math.max(w, h),
    d = new Float32Array(m),
    v = new Int32Array(m),
    z = new Float32Array(m + 1),
    g = new Float32Array(m);
  const e1 = (get, set, n) => {
    for (let q = 0; q < n; q++) g[q] = get(q);
    let k = 0;
    v[0] = 0;
    z[0] = -1e9;
    z[1] = 1e9;
    for (let q = 1; q < n; q++) {
      let t;
      do {
        const r = v[k];
        t = (g[q] + q * q - (g[r] + r * r)) / (2 * q - 2 * r);
      } while (t <= z[k] && --k > -1);
      k++;
      v[k] = q;
      z[k] = t;
      z[k + 1] = 1e9;
    }
    k = 0;
    for (let q = 0; q < n; q++) {
      while (z[k + 1] < q) k++;
      const r = v[k];
      d[q] = (q - r) * (q - r) + g[r];
    }
    for (let q = 0; q < n; q++) set(q, d[q]);
  };
  for (let x = 0; x < w; x++)
    e1(
      q => f[q * w + x],
      (q, k) => (f[q * w + x] = k),
      h,
    );
  for (let y = 0; y < h; y++)
    e1(
      q => f[y * w + q],
      (q, k) => (f[y * w + q] = k),
      w,
    );
  for (let i = 0; i < n; i++) f[i] = Math.sqrt(f[i]) * s;
  DF = f;
  return Object.assign(GR, { DF, TALL, FURN });
}
function dist(x, y) {
  const u = (x - GR.x0) / GR.s - 0.5,
    v = (y - GR.y0) / GR.s - 0.5,
    i = Math.floor(u),
    j = Math.floor(v);
  if (i < 0 || j < 0 || i >= GR.w - 1 || j >= GR.h - 1) return 0;
  const a = u - i,
    b = v - j,
    k = j * GR.w + i;
  return (DF[k] * (1 - a) + DF[k + 1] * a) * (1 - b) + (DF[k + GR.w] * (1 - a) + DF[k + GR.w + 1] * a) * b;
}
// moving obstacles: door leaves, sliding panels, lift doors
function segs() {
  const A = [];
  for (const m of doorsHere()) {
    if (m.kind == 'lift' || m.t == 'slide') {
      const [a, b, c, d] = m.seg,
        k = m.open;
      A.push([a + m.vec[0] * k, b + m.vec[1] * k, c + m.vec[0] * k, d + m.vec[1] * k]);
    } else {
      const t = ((m.a0 + m.ang * m.open) * Math.PI) / 180;
      A.push([m.pivot[0], m.pivot[1], m.pivot[0] + Math.cos(t) * m.len, m.pivot[1] + Math.sin(t) * m.len]);
    }
  }
  return A;
}
function push(p, r) {
  for (let it = 0; it < 4; it++) {
    const d = dist(p.x, p.y);
    if (d < r) {
      const e = 0.12;
      let gx = dist(p.x + e, p.y) - dist(p.x - e, p.y),
        gy = dist(p.x, p.y + e) - dist(p.x, p.y - e),
        l = Math.hypot(gx, gy);
      if (l < 1e-4) break;
      p.x += (gx / l) * (r - d);
      p.y += (gy / l) * (r - d);
    }
    for (const [a, b, c, q] of SEG) {
      const dx = c - a,
        dy = q - b,
        t = clamp(((p.x - a) * dx + (p.y - b) * dy) / (dx * dx + dy * dy + 1e-9), 0, 1),
        ex = p.x - a - dx * t,
        ey = p.y - b - dy * t,
        l = Math.hypot(ex, ey),
        R_ = r * 0.82;
      if (l < R_ && l > 1e-4) {
        p.x += (ex / l) * (R_ - l);
        p.y += (ey / l) * (R_ - l);
      }
    }
  }
}
let SEG = [],
  DOORL = [];
const doorsHere = () =>
  S.floor
    ? DOORL.filter(m => !m.site && !gone4(m))
    : DOORL.filter(m => m.site || m.kind == 'lift' || m.label == 'Main door');
// stairs: lobby at 0, left flight up to the half landing, right flight carries on up; the same shape repeats below
const XB = 15.95,
  XC = 16.43,
  XD = 20.13,
  Y0 = 26.5,
  Y1 = 33.5;
function ground(x, y, z) {
  const g = S.floor == 0;
  if (x < 12.1 || y < 26.2 || y > 37.1 || x > 20.2)
    return g ? GZ(y) : S.floor == 4 && x > 2.25 && x < 12.8 && y > 40.7 && y < 51.1 ? (x > 8.05 ? 1.1 : 0.55) : 0;
  const h = H.RS / 2,
    c = [];
  if (y >= Y1) c.push(h, g ? 0 : -h);
  else {
    const t = clamp((y - Y0 + 0.45) / (Y1 - Y0 + 0.45), 0, 1);
    if (x < (XB + XC) / 2) c.push(t * h, g ? 0 : -h * 2 + t * h);
    else c.push(g ? 0 : -t * h, h * 2 - t * h);
  }
  let b = -99;
  for (const q of c) if (q <= z + 1.3 && q > b) b = q;
  return b < -50 ? 0 : b;
}
function move(dx, dy) {
  const st = Math.max(1, Math.ceil(Math.hypot(dx, dy) / 0.12));
  const p = { x: S.x, y: S.y };
  for (let i = 0; i < st; i++) {
    const ox = p.x,
      oy = p.y;
    p.x += dx / st;
    p.y += dy / st;
    push(p, RAD);
    if (dist(p.x, p.y) < RAD * 0.45) {
      p.x = ox;
      p.y = oy;
      break;
    }
    if (S.x > 12 && p.y > 26.2 && p.x > 12) {
      const rope = S.floor == 4 && S.z >= -0.1 && p.x < 16.2 && p.y > 26.75 && p.y < 34 && S.z < 1;
      if (rope) {
        p.y = Math.min(p.y, 26.75);
        toast('The terrace is for looking at from outside. The walk ends on the 4th floor.');
      }
      if (S.floor == 0 && S.z < 1.3 && p.y > 32.3 && p.y < 37.2) p.y = 32.3;
    }
    const g = ground(p.x, p.y, S.z);
    S.z = g;
    if (S.floor == 0) useGrid(S.z > 1.3 ? 1 : 0);
    if (S.z > (S.floor ? H.RS / 2 + 0.35 : H.RS - 1.1)) {
      S.z -= H.RS;
      S.sz -= H.RS;
      setFloor(S.floor + 1);
    } else if (S.z < (S.floor == 1 ? -1.3 : -H.RS / 2 - 0.35)) {
      S.z += H.RS;
      S.sz += H.RS;
      setFloor(S.floor - 1);
    }
  }
  S.x = p.x;
  S.y = p.y;
}
