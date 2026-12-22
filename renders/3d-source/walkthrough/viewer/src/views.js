// Placing the camera at a spot, and the saved views that match the still pictures.

// saved views
function lookTo(x, y, tx, ty, p = -0.05) {
  S.x = x;
  S.y = y;
  S.z = 0;
  S.sz = 0;
  S.yaw = Math.atan2(ty - y, tx - x);
  S.pitch = p;
}
function openFor(rs, r) {
  for (const m of Object.values(MOV))
    if (m.kind == 'door' && m.label != 'Balcony door') {
      const w =
        m.label == 'Shower door'
          ? m.room == r
            ? 0.27
            : 0
          : rs.filter(q => m.adj.includes(q == 'living' && m.adj.includes('kitchen') ? 'kitchen' : q)).length >= 2
            ? 1
            : 0;
      m.want = m.open = w;
      pose(m);
    }
  SEG = segs();
  U.shadowDirty = true;
  showKey = '';
}
function savedView(k) {
  if (!S.floor) setFloor(1, true);
  $('toast').classList.remove('show');
  endTour();
  const v = H.views[k];
  if (!v) return;
  S.mode = 'view';
  S.view = k;
  const b = k.replace(/_\d$/, ''),
    r = VR[b],
    east = v[4] > 0 || r == 'store';
  if (
    S.floor == 4 &&
    v[3]
      .split(' ')
      .concat(r)
      .some(q => MP4[q] || OPEN4.includes(q) || q == 'dining' || q == 'wet')
  )
    setFloor(3, true);
  openFor(v[3].split(' '), r);
  refLight(east ? 'e' : 'w');
  for (const q in ROOM) {
    ROOM[q].u.uLamp.value = ROOM[q].lampT;
  }
  S.vr = r;
  S.exp = 0;
  panel(null);
  hud();
  $('label').classList.add('show');
  setLabel(NAMES[b == 'dining' ? 'dining' : r], 'Saved view: same angle as ' + k + '.jpg');
  document.body.classList.add('viewing');
}
function leaveView() {
  if (S.mode != 'view') return;
  S.mode = 'walk';
  document.body.classList.remove('viewing');
  S.exp = S.exp || 0;
  const [p, t] = H.views[S.view];
  const q = { x: p[0], y: p[1] };
  SEG = segs();
  for (let i = 0; i < 30; i++) push(q, RAD);
  S.x = q.x;
  S.y = q.y;
  S.z = S.vr == 'stairs' && p[1] > 26.4 ? ground(q.x, q.y, p[2] - 4) : 0;
  if (dist(q.x, q.y) < RAD * 0.6 && S.vr != 'stairs') {
    const j = JUMP[S.vr];
    S.x = j[0];
    S.y = j[1];
  }
  S.sz = S.z;
  S.yaw = Math.atan2(t[1] - p[1], t[0] - p[0]);
  S.pitch = -0.05;
  setTime(S.time);
  S.view = null;
  S.room = '';
  roomLabel();
  hud();
}
