// The ground floor: its height, zones, and what can be seen from where.

// ground floor: spots, names, what is visible
const GTOUR = [
  'gate',
  'crysta',
  'gyard',
  'xuv',
  'xev',
  'hycross',
  'util',
  'lobby',
  'gdrg',
  'groom',
  'gbath',
  'grear',
  'gwc',
  'stairs',
];
const GZ = y =>
  y > -0.37
    ? 0
    : y > -9.62
      ? ((y + 0.37) * 0.6) / 9.25
      : y > -10.37
        ? -0.6
        : y > -16
          ? -0.6 + ((y + 10.37) * 0.72) / 5.63
          : HS.street
            ? y > -17.2
              ? -1.32 - ((-16 - y) * 0.38) / 1.2
              : y > -36.4
                ? -1.7
                : -1.55
            : y > -21.4
              ? -1.32
              : y > -47.6
                ? -1.7
                : -1.34; // real street (OpenStreetMap) or the made-up one
function zoneG(x, y) {
  return x > 11.75 && x < 20.6 && y > 22 && y < 37.15
    ? 'stairs'
    : x > 13.5 && x < 20.5 && y > 15.6 && y <= 22
      ? 'lift'
      : y < -16
        ? 'street'
        : y < -0.37
          ? 'gyard'
          : y > 51.93
            ? 'grear'
            : y > 35.56 && x < 0.86
              ? 'gdrg'
              : y > 35.56 && x < 12.95 && !(x > 11.13 && y < 37.74)
                ? 'groom'
                : x >= 12.95 && y > 37.74
                  ? y < 46.92
                    ? 'gbath'
                    : 'gwc'
                  : 'gpark';
}
// the rooms behind the parking have their own walls: drawn when you are in them, look in through an open door, or through the glass sliders from the rear setback
function showGround(r, dl) {
  const op1 = k => (k || []).some(m => m.open > 0.002),
    o = k => dl || op1(MV_BY[k]),
    md = (MV_BY['Main door'] || [])[0],
    op = dl || (md && md.open > 0.002),
    lo = dl || MV_BY.lift.some(m => m.open > 0.002),
    hall = r == 'stairs' || r == 'lift',
    dd = o('Drawing room door'),
    bd = o('Bedroom door'),
    td = dl || op1(MV_BY.gbath),
    wd = o('Outer toilet door'),
    ok = !hall || op,
    V = {
      gdrg: ok && (r == 'gdrg' || r == 'grear' || dd || (r == 'gwc' && wd)),
      groom: ok && (r == 'groom' || r == 'grear' || bd || (r == 'gbath' && td) || (r == 'gwc' && wd)),
      gbath: ok && (r == 'gbath' || (td && (r == 'groom' || bd || r == 'grear'))),
      gwc: ok && (r == 'gwc' || (wd && (r == 'grear' || r == 'gdrg' || r == 'groom'))),
      grear:
        ok &&
        (r == 'grear' ||
          r == 'gdrg' ||
          r == 'groom' ||
          (r == 'gwc' && wd) ||
          (r == 'gbath' && td) ||
          (!hall && (dd || bd)) ||
          (hall && op && (dd || bd))),
    },
    front =
      dl ||
      (hall ? op : (!GIN.includes(r) && r != 'grear') || (r == 'gdrg' && dd) || ((r == 'groom' || r == 'gbath') && bd)),
    far = front || V.grear;
  for (const k in ROOM)
    ROOM[k].g.visible =
      k == 'stairs'
        ? hall || op || S.z > 1
        : k == 'lift'
          ? r == 'lift' || lo
          : k == 'stairs_cp'
            ? (hall || op) && !dl
            : false;
  siteVis(k =>
    dl
      ? NEARG.includes(k)
      : k == 'fac'
        ? false
        : k == 'gl'
          ? hall || op
          : k in V
            ? V[k]
            : k == 'gpark' || k == 'cars' || k == 'gyard' || k == 'street'
              ? front
              : k == 'terr'
                ? far && !hall
                : far,
  );
  for (const m of Object.values(MOV))
    if (m.kind == 'door' || m.kind == 'lift')
      m.g.visible = m.site ? m.adj.some(q => SITE[q]?.g.visible) : m.label == 'Main door' || m.kind == 'lift';
  U.pano.w.visible = U.pano.e.visible = false;
  U.sky.visible = dl || far;
}
let GRID = [];
function useGrid(i) {
  const g = GRID[i];
  if (GR === g) return;
  GR = g;
  DF = g.DF;
  TALL = g.TALL;
  FURN = g.FURN;
}
