// Which room you are in and which rooms can be seen from it, so the rest is not drawn.

// which room, what is visible
function roomAt(x, y) {
  if (S.floor == 0 && S.mode != 'view') return zoneG(x, y);
  let b = 'living',
    d = 1e9;
  for (const r in ROOM) {
    if (r == 'ext' || r == 'stairs_cp' || r == 'theatre') continue;
    const q = ROOM[r].rect,
      k = Math.hypot(Math.max(q[0] - x, 0, x - q[1]), Math.max(q[2] - y, 0, y - q[3]));
    if (k < d) {
      d = k;
      b = r;
    }
    if (!k) break;
  }
  return rmap(b);
}
let MV_BY = {};
const isOpen = k => (k === undefined ? true : k === 0 ? false : (MV_BY[k] || []).some(m => m.open > 0.002));
function pvs(r, depth = 4) {
  const s = new Set([r]);
  let f = [r];
  for (let i = 0; i < depth && f.length; i++) {
    const n = [];
    for (const a of f)
      for (const [p, q, k] of PRT()) {
        const o = p == a ? q : q == a ? p : null;
        if (o && !s.has(o) && isOpen(k)) {
          s.add(o);
          n.push(o);
        }
      }
    f = n;
  }
  return s;
}
const showFrom = (r, d) => (S.floor == 0 ? showGround(r, d) : showFloor(r, d));
function showFloor(r, doll) {
  use4(S.floor);
  const s = doll ? null : pvs(r);
  siteVis(k => k == 'fac' && (doll || s.has('fbal') || s.has('rbal')));
  U.sky.visible = true;
  for (const k in ROOM)
    ROOM[k].g.visible = doll
      ? k != 'stairs_cp' && onF(k)
      : k == 'stairs_cp'
        ? s.has('stairs')
        : k == 'ext'
          ? r == 'fbal' || r == 'rbal' || r == 'wash' || s.has('fbal') || s.has('rbal')
          : s.has(k);
  for (const m of Object.values(MOV))
    if (m.kind == 'door' || m.kind == 'lift') {
      const a = m.adj;
      m.g.visible = !m.site && !gone4(m) && (doll || a.some(q => s.has(rmap(q))));
    }
  const ou = !doll && (s.has('fbal') || s.has('kitchen') || s.has('bed1') || s.has('dress1')),
    oe = !doll && (s.has('rbal') || s.has('bed2') || s.has('theatre') || s.has('toilet2') || s.has('wash'));
  U.pano.w.visible = ou;
  U.pano.e.visible = oe;
}
