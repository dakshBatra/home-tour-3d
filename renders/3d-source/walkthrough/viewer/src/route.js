// Finding a walking route through the rooms for the guided tour.

// walking route (A* on a half-foot grid, doors are opened on the way)
const NG = 0.4;
function route(a, b) {
  const W = Math.ceil((GR.w * GR.s) / NG) + 1,
    Hh = Math.ceil((GR.h * GR.s) / NG) + 1,
    X = GR.x0,
    Y = GR.y0,
    id = (x, y) => clamp(Math.floor((y - Y) / NG), 0, Hh - 1) * W + clamp(Math.floor((x - X) / NG), 0, W - 1),
    P = i => [X + ((i % W) + 0.5) * NG, Y + (Math.floor(i / W) + 0.5) * NG],
    C =
      GR.rc ||
      (GR.rc = (() => {
        const c = new Float32Array(W * Hh);
        for (let i = 0; i < W * Hh; i++) {
          const [x, y] = P(i),
            d = dist(x, y);
          c[i] =
            x > 12.1 && y > 26.5 && y < 37.2 && x < 20.3
              ? 0
              : d < 0.5
                ? 0
                : d < 0.62
                  ? 9
                  : d < 1
                    ? 2.6
                    : d < 1.6
                      ? 1.3
                      : 1;
        }
        return c;
      })());
  const near = p => {
    let b = -1,
      bd = 1e9;
    for (let i = 0; i < C.length; i++)
      if (C[i]) {
        const [x, y] = P(i),
          d = Math.hypot(x - p[0], y - p[1]);
        if (d < bd) {
          bd = d;
          b = i;
        }
      }
    return b;
  };
  const s = near(a),
    g = near(b),
    G = new Float32Array(W * Hh).fill(1e9),
    pr = new Int32Array(W * Hh).fill(-1),
    hp = [];
  const up = (i, f) => {
      hp.push([f, i]);
      let k = hp.length - 1;
      while (k) {
        const q = (k - 1) >> 1;
        if (hp[q][0] <= hp[k][0]) break;
        [hp[q], hp[k]] = [hp[k], hp[q]];
        k = q;
      }
    },
    pop = () => {
      const t = hp[0],
        l = hp.pop();
      if (hp.length) {
        hp[0] = l;
        let k = 0;
        for (;;) {
          let m = 2 * k + 1;
          if (m >= hp.length) break;
          if (m + 1 < hp.length && hp[m + 1][0] < hp[m][0]) m++;
          if (hp[m][0] >= hp[k][0]) break;
          [hp[m], hp[k]] = [hp[k], hp[m]];
          k = m;
        }
      }
      return t[1];
    };
  const [gx, gy] = P(g);
  G[s] = 0;
  up(s, 0);
  while (hp.length) {
    const i = pop();
    if (i == g) break;
    const x = i % W,
      y = Math.floor(i / W);
    for (let dy = -1; dy < 2; dy++)
      for (let dx = -1; dx < 2; dx++) {
        if (!dx && !dy) continue;
        const u = x + dx,
          v = y + dy;
        if (u < 0 || v < 0 || u >= W || v >= Hh) continue;
        const j = v * W + u;
        if (!C[j] || (dx && dy && (!C[y * W + u] || !C[v * W + x]))) continue;
        const n = G[i] + Math.hypot(dx, dy) * C[j];
        if (n < G[j] - 1e-5) {
          G[j] = n;
          pr[j] = i;
          up(j, n + Math.hypot(u - (gx - X) / NG, v - (gy - Y) / NG));
        }
      }
  }
  if (pr[g] < 0 && s != g) return null;
  let r = [];
  for (let i = g; i >= 0; i = pr[i]) r.push(P(i));
  r.reverse();
  r[0] = a.slice(0, 2);
  r.push(b.slice(0, 2));
  const clear = (p, q) => {
    const n = Math.ceil(Math.hypot(q[0] - p[0], q[1] - p[1]) / 0.15);
    for (let i = 1; i < n; i++) {
      const t = i / n,
        x = lerp(p[0], q[0], t),
        y = lerp(p[1], q[1], t);
      if (dist(x, y) < 0.72) return false;
    }
    return true;
  };
  const o = [r[0]];
  let i = 0;
  while (i < r.length - 1) {
    let j = Math.min(r.length - 1, i + 14);
    while (j > i + 1 && !clear(r[i], r[j])) j--;
    o.push(r[j]);
    i = j;
  }
  const f = [];
  for (let k = 0; k < o.length - 1; k++) {
    const n = Math.max(1, Math.ceil(Math.hypot(o[k + 1][0] - o[k][0], o[k + 1][1] - o[k][1]) / 0.3));
    for (let t = 0; t < n; t++) f.push([lerp(o[k][0], o[k + 1][0], t / n), lerp(o[k][1], o[k + 1][1], t / n)]);
  }
  f.push(o[o.length - 1]);
  for (let it = 0; it < 10; it++)
    for (let k = 1; k < f.length - 1; k++) {
      const x = (f[k - 1][0] + f[k][0] + f[k + 1][0]) / 3,
        y = (f[k - 1][1] + f[k][1] + f[k + 1][1]) / 3;
      if (dist(x, y) > 0.56) f[k] = [x, y];
    }
  return f;
}
