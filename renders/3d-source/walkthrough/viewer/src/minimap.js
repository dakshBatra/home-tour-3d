// The small floor plan with your position.

// minimap (plan up = east, as on the drawing)
const W4X = [
    [-3.63, -3.25, 35.75, 37.75],
    [-3.63, -3.25, 41.0, 51.75],
    [-11.62, -3.63, 45.75, 46.12],
    [-0.38, 0, 0, 15.5],
    [-0.38, 13.13, 19.0, 19.38],
    [-11.62, -3.25, 35.38, 35.75],
    [0.25, 11.38, 35.38, 35.75],
  ],
  W4N = [
    [-11.25, -3.63, 51.75, 52.13],
    [-11.62, -11.0, 35.75, 51.75],
    [-11.62, 7.25, 35.38, 35.75],
    [10.75, 11.38, 35.38, 35.75],
  ];
let mini,
  mc,
  MS,
  base,
  MB = { x: 12.9, y: 56.4, w: 34.6, h: 62.6 };
const mxy = (x, y) => [(x + MB.x) * MS, (MB.y - y) * MS];
function drawPlan(c, k, o = {}) {
  const P = (x, y) => [(x + MB.x) * k, (MB.y - y) * k],
    rc = (a, b, d, e) => {
      const [x, y] = P(a, e);
      c.fillRect(x, y, (b - a) * k, (e - d) * k);
    };
  const g = !S.floor;
  if (g) {
    c.fillStyle = '#b9b4aa';
    c.fillRect(0, 0, 9999, 9999);
    c.fillStyle = '#cfc6b4';
    rc(-12.6, 21.4, -16, -0.37);
    rc(-11.23, 20.13, 52.11, 58.24);
    c.fillStyle = '#f2ebde';
    rc(-11.23, 20.13, -0.37, 35.37);
    c.fillStyle = '#ece0ca';
    rc(-11.23, 0.77, 35.74, 51.74);
    rc(1.14, 12.76, 35.74, 51.74);
    rc(11.13, 12.76, 37.74, 51.74);
    rc(13.13, 20.13, 37.74, 46.74);
    rc(13.13, 20.13, 47.11, 51.74);
    if (HS.street) {
      c.fillStyle = '#8d8b88';
      rc(-40, 60, -36.4, -17.2);
      c.fillStyle = '#d8cfbd';
      rc(-40, -12.15, -10.37, 10);
      rc(21.02, 60, -10.37, 10);
      rc(-40, 60, -60, -43.2);
    } else {
      c.fillStyle = '#8d8b88';
      rc(-40, 60, -47.6, -22);
    }
  } else
    for (const r in ROOM) {
      if (r == 'ext' || r == 'stairs_cp' || !onF(r)) continue;
      const q = ROOM[r].rect;
      c.fillStyle = r == 'fbal' || r == 'rbal' ? '#cfc6b4' : '#f2ebde';
      rc(q[0], q[1], q[2], q[3]);
    }
  const im = c.createImageData(GR.w, GR.h);
  for (let j = 0; j < GR.h; j++)
    for (let i = 0; i < GR.w; i++) {
      const a = (GR.h - 1 - j) * GR.w + i,
        b = (j * GR.w + i) * 4;
      if (FURN[a]) {
        im.data[b] = 196;
        im.data[b + 1] = 178;
        im.data[b + 2] = 150;
        im.data[b + 3] = 255;
      }
    }
  const t = document.createElement('canvas');
  t.width = GR.w;
  t.height = GR.h;
  t.getContext('2d').putImageData(im, 0, 0);
  c.imageSmoothingEnabled = true;
  c.drawImage(t, (GR.x0 + MB.x) * k, (MB.y - GR.y0 - GR.h * GR.s) * k, GR.w * GR.s * k, GR.h * GR.s * k);
  c.fillStyle = '#3a2e25';
  if (g) {
    for (const [a, b, d, e] of [
      [-12, -11.23, -10.37, 58.61],
      [20.13, 20.88, -10.37, 58.61],
      [-11.98, 20.88, 58.24, 58.61],
      [-11.98, -1.24, -10.37, -9.62],
      [-2, -1.24, -10.52, -9.47],
      [4.26, 5.26, -10.52, -9.47],
      [13.63, 14.63, -10.52, -9.47],
      [-11.23, -2.74, 35.37, 35.74],
      [0.77, 1.14, 35.37, 51.74],
      [4.64, 11.13, 35.37, 35.74],
      [11.13, 12.76, 35.37, 37.74],
      [11.13, 20.13, 37.0, 37.74],
      [-11.23, -8.86, 51.74, 52.11],
      [-1.24, 3.14, 51.74, 52.11],
      [10.01, 13.13, 51.74, 52.11],
      [15.89, 17.01, 51.74, 52.11],
      [19.01, 20.13, 51.74, 52.11],
      [12.76, 13.13, 40.49, 51.74],
      [13.13, 20.13, 46.74, 47.11],
      [11.13, 12.76, 51.13, 51.74],
      [11.38, 13.13, 15.25, 22.37],
      [13.13, 20.13, 15.25, 16.0],
      [13.13, 13.89, 16.0, 21.62],
      [11.38, 16.88, 21.62, 22.37],
      [19.38, 20.13, 21.62, 22.37],
      [11.38, 12.14, 26.12, 37.0],
    ])
      rc(a, b, d, e);
  } else
    for (const [a, b, d, e] of S.floor == 4
      ? H.walls.filter(w => !W4X.some(q => q.every((v, i) => v == w[i]))).concat(W4N)
      : H.walls)
      rc(a, b, S.floor == 4 && a == 12.75 && b == 13.13 && d == 40.5 ? 44.88 : d, e);
  c.fillStyle = '#8aa0a8';
  for (const [a, b, d, e] of g
    ? [
        [-8.86, -1.24, 51.82, 52.03],
        [3.14, 10.01, 51.82, 52.03],
        [17.01, 19.01, 51.82, 52.03],
      ]
    : [
        [-9.63, -2.38, -0.3, -0.1],
        [15, 18.08, -0.3, -0.1],
        [14.62, 16.75, 55.1, 55.3],
        [0, 10.43, -0.3, -0.1],
        [-1.25, 10, 51.85, 52.05],
      ])
    rc(a, b, d, e);
  c.strokeStyle = '#8d7a63';
  c.lineWidth = 0.6;
  for (let i = 0; i < 8; i++) {
    for (const [a, b] of [
      [12.12, 15.75],
      [16.63, 20.13],
    ]) {
      const [x, y] = P(a, 26.5 + i * 0.875),
        [u] = P(b, 0);
      c.beginPath();
      c.moveTo(x, y);
      c.lineTo(u, y);
      c.stroke();
    }
  }
}
function miniInit() {
  const g = GR;
  MB = S.floor ? { x: 12.9, y: 56.4, w: 34.6, h: 62.6 } : { x: 14, y: 60, w: 37, h: 78 };
  useGrid(S.floor == 4 ? 2 : S.floor ? 1 : 0);
  mini = $('mini');
  mc = mini.getContext('2d');
  const w = mini.clientWidth || 150,
    d = Math.min(devicePixelRatio || 1, 2);
  mini.width = w * d;
  mini.height = (w * d * MB.h) / MB.w;
  MS = mini.width / MB.w;
  base = document.createElement('canvas');
  base.width = mini.width;
  base.height = mini.height;
  drawPlan(base.getContext('2d'), MS);
  useGrid(GRID.indexOf(g));
}
function miniDraw() {
  if (!mc || S.mode == 'doll') return;
  mc.drawImage(base, 0, 0);
  const q = S.floor || S.room == 'stairs' || S.room == 'lift' ? ROOM[S.room]?.rect : null,
    view = S.mode == 'view';
  if (q && S.room != 'ext') {
    const [a, b] = mxy(q[0], q[3]);
    mc.fillStyle = 'rgba(184,134,62,.28)';
    mc.fillRect(a, b, (q[1] - q[0]) * MS, (q[3] - q[2]) * MS);
  }
  mc.lineWidth = MS * 0.28;
  mc.strokeStyle = '#b8863e';
  for (const m of doorsHere()) {
    if (m.label == 'Shower door') continue;
    const [a, b, c, d] =
      m.kind == 'lift' || m.t == 'slide'
        ? [m.seg[0] + m.vec[0] * m.open, m.seg[1], m.seg[2] + m.vec[0] * m.open, m.seg[3]]
        : (t => [m.pivot[0], m.pivot[1], m.pivot[0] + Math.cos(t) * m.len, m.pivot[1] + Math.sin(t) * m.len])(
            ((m.a0 + m.ang * m.open) * Math.PI) / 180,
          );
    mc.beginPath();
    mc.moveTo(...mxy(a, b));
    mc.lineTo(...mxy(c, d));
    mc.stroke();
  }
  const px = view ? cam.position.x : S.x,
    py = view ? cam.position.y : S.y,
    yaw = view ? Math.atan2(H.views[S.view][1][1] - py, H.views[S.view][1][0] - px) : S.yaw,
    [x, y] = mxy(clamp(px, -MB.x + 1, MB.w - MB.x - 1), clamp(py, MB.y - MB.h + 1, MB.y - 1)),
    r = MS * 1.05;
  mc.save();
  mc.translate(x, y);
  mc.rotate(-yaw);
  const g = mc.createRadialGradient(0, 0, 0, 0, 0, r * 5);
  g.addColorStop(0, 'rgba(176,68,38,.55)');
  g.addColorStop(1, 'rgba(176,68,38,0)');
  mc.fillStyle = g;
  mc.beginPath();
  mc.moveTo(0, 0);
  mc.arc(0, 0, r * 5, -0.55, 0.55);
  mc.fill();
  mc.fillStyle = '#b04426';
  mc.strokeStyle = '#fff';
  mc.lineWidth = MS * 0.25;
  mc.beginPath();
  mc.arc(0, 0, r * 0.72, 0, 7);
  mc.fill();
  mc.stroke();
  mc.restore();
}
