// Where you are and what the page is doing (S), and what is different on the 4th floor.

const EYE = 5.25,
  RAD = 0.52,
  FOV = () => (innerWidth < innerHeight ? 78 : 62);
const S = {
  mode: 'load',
  x: 15.2,
  y: 24.6,
  z: 0,
  yaw: 0,
  pitch: -0.04,
  vx: 0,
  vy: 0,
  floor: 1,
  room: 'stairs',
  time: 16.25,
  doy: 1,
  lights: 'auto',
  keys: {},
  hold: false,
  lock: false,
  view: null,
  exp: 1,
  wb: null,
  t: 0,
  fps: 60,
  pr: 1,
  ui: true,
  lift: null,
};
let cam,
  GR,
  DF,
  TALL,
  FURN,
  sunT = 0;
// the 4th floor has the home theatre where the other floors have Bedroom-2, Dressing room 2, the store and the washing area (no store door there)
// and it is open plan: Bedroom-1 is a lounge, with no walls round it and none between the living room and the theatre. The living room, kitchen and lounge keep
// their room names inside; their meshes have 4th floor copies (userData.f4 true, the usual ones false), and furniture and doors that are not there are gone4
const rmap = r => (S.floor == 4 && MP4[r]) || r,
  onF = (r, f = S.floor) => (r == 'theatre' ? f == 4 : MP4[r] ? f != 4 : true),
  gone4 = (m, f = S.floor) => f == 4 && !!m.gone4,
  OPEN4 = ['living', 'kitchen', 'bed1'],
  f4ok = (c, f = S.floor) => c.userData.f4 === undefined || c.userData.f4 === (f == 4);
function use4(f) {
  const q = f == 4;
  for (const r of OPEN4)
    for (const c of ROOM[r].g.children) if (c.userData.f4 !== undefined) c.visible = c.userData.f4 === q;
  for (const m of Object.values(MOV)) if (m.gone4 && m.kind != 'door' && m.kind != 'lift') m.g.visible = !q;
}
let PORT4 = null;
const NOK4 = new Set(['Master bedroom door']),
  PRT = () =>
    S.floor == 4
      ? PORT4 ||
        (PORT4 = PORT.map(([p, q, k]) => [MP4[p] || p, MP4[q] || q, NOK4.has(k) ? undefined : k])
          .filter(q => q[0] != q[1])
          .concat([['living', 'bed1']]))
      : PORT;
const capsF = f => {
  if (U.caps) {
    U.caps.children[0].visible = f != 4;
    U.caps.children[1].visible = f == 4;
  }
};
