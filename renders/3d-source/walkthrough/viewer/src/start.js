// Starts everything, and the HOUSE object the tests use.

// start
async function boot() {
  const step = (p, t) => {
    $('pbar').style.transform = `scaleX(${0.5 + p * 0.5})`;
    if (t) $('ptext').textContent = t;
  };
  try {
    if (!window.DecompressionStream)
      throw Error('This browser is too old. Please use a current Chrome, Edge, Safari or Firefox.');
    await loadAll(step);
    cam = new THREE.PerspectiveCamera(62, 1, 0.08, 1500);
    GRID[1] = buildGrid(b64('d-grid'), H.grid);
    GRID[0] = buildGrid(await inflate(b64('d-s_grid')), HS.grid);
    GRID[2] = buildGrid(await inflate(b64('d-t_grid')), H.grid);
    useGrid(1);
    UN = Object.values(ROOM).concat(Object.values(SITE));
    for (const m of Object.values(MOV)) {
      if (m.kind == 'fan') {
        m.g.matrixAutoUpdate = false;
        continue;
      }
      (MV_BY[m.label] = MV_BY[m.label] || []).push(m);
      m.adj = [m.room];
      if (m.kind == 'lift') {
        (MV_BY.lift = MV_BY.lift || []).push(m);
        m.adj = ['stairs', 'lift'];
      }
      if (m.label == 'Toilet door') {
        MV_BY[m.room] = [m];
        m.adj = [m.room, m.room == 'toilet1' ? 'dress1' : m.room == 'gbath' ? 'groom' : 'dress2'];
      }
      if (m.label == 'Drawing room door') m.adj = ['gdrg', 'gpark'];
      if (m.label == 'Bedroom door') m.adj = ['groom', 'gpark'];
      if (m.label == 'Sliding door') m.adj = [m.room, 'grear'];
      if (m.label == 'Outer toilet door') m.adj = ['gwc', 'grear'];
      if (m.site && m.room == 'gyard') m.adj = ['gyard', 'street'];
      for (const [a, b, k] of PORT) if (k && k == m.label) m.adj = [a, b];
      if (m.label == 'Balcony door') m.adj = [m.room, m.room == 'bed1' ? 'fbal' : 'rbal'];
      if (m.label == 'Bedroom-2 door') {
        const p = m.pivot,
          q = [p[0] + 10.5, p[1]];
        m.p0 = p;
        Object.defineProperty(m, 'pivot', { get: () => (S.floor == 4 ? q : p) });
      } // on the 4th floor (version 3) the theatre door is 10′6″ further east, clear of the living room's back sofa
      if (m.kind == 'door' || m.kind == 'lift') DOORL.push(m);
      m.t != 'fan' && pose(m);
    }
    SEG = segs();
    const d = new Date();
    S.doy = doyOf(d.getMonth(), Math.min(d.getDate(), DIM[d.getMonth()]));
    buildMenus();
    bind();
    setTime(dusk());
    for (const r of UN) r.u.uLamp.value = r.lampT;
    lookTo(9.7, 22.3, -3.2, 30.6, -0.07);
    for (const r of UN)
      r.g.traverse(m => {
        if (m.isMesh && m.geometry.attributes.colA) m.userData.vc = m.material.transparent ? 0 : 1;
      });
    size();
    miniInit();
    renderShadow();
    step(0.96, 'Turning on the street lights');
    await nextFrame();
    for (const r of ['fbal', 'bed1', 'kitchen', 'living', 'dress1']) {
      captureEnv(ROOM[r], q => showFloor(q, false));
      fillEnv(r);
    }
    captureSite('gpark');
    captureSite('gyard');
    await nextFrame();
    S.mode = 'ext';
    setX('pick');
    copies();
    X.hov = -1;
    for (const c of [true, false]) {
      clipOn(c);
      X.ph = c ? 'enter' : 'pick';
      X.f = c ? 1 : -1;
      X.t = c ? 3 : 0;
      draw(0.001);
      await nextFrame();
    }
    S.exp = 0;
    S.wb = 0;
    X.ph = 'intro';
    X.t = 0;
    X.f = -1;
    draw(0.001);
    document.body.classList.add('ready');
    requestAnimationFrame(t => {
      last = t;
      frame(t);
      if (!Q.has('hold')) opening();
    });
    window.READY = true;
  } catch (e) {
    console.error(e);
    $('err').hidden = false;
    $('errt').textContent = e.message || String(e);
    window.READY = 'error ' + e.message;
  }
}
window.HOUSE = {
  S,
  X,
  C,
  SITE,
  GRID,
  PRT,
  onF,
  rmap,
  TOUR4,
  MOV,
  ROOM,
  chooseFloor,
  toBuilding,
  picking,
  startIntro,
  opening,
  dive,
  hover,
  floorAt,
  drawExt,
  GJ,
  GTOUR,
  zoneG,
  setX,
  aim,
  useGrid,
  captureSite,
  get U() {
    return U;
  },
  jump,
  savedView,
  doll,
  undoll,
  startTour,
  setTime,
  toggle,
  goLift,
  setFloor,
  route,
  dist,
  JUMP,
  TOUR,
  pick,
  leaveView,
  endTour,
  step,
  draw,
  lookTo,
  enter,
  H: () => H,
  cam: () => cam,
  R: () => R,
  segs,
  openFor,
  push,
  ground,
  size,
  tour: () => T,
  JUMPK: Object.keys(JUMP),
};
boot();
