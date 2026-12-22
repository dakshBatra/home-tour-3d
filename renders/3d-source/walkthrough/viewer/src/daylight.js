// The time of day, the lamps, and how bright each room is.

// light of the day
const MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
  DIM = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
const doyOf = (m, d) => DIM.slice(0, m).reduce((a, b) => a + b, 0) + d,
  ofDoy = n => {
    let m = 0;
    while (n > DIM[m]) {
      n -= DIM[m];
      m++;
    }
    return [m, n];
  };
const hhmm = t => {
    const q = Math.round(t * 60),
      h = ((q / 60) | 0) % 24,
      m = q % 60;
    return (h % 12 || 12) + ':' + String(m).padStart(2, '0') + (h < 12 ? ' am' : ' pm');
  },
  CMP = ['N', 'NNE', 'NE', 'ENE', 'E', 'ESE', 'SE', 'SSE', 'S', 'SSW', 'SW', 'WSW', 'W', 'WNW', 'NW', 'NNW'];
function setTime(t, doy) {
  if (t !== undefined) S.time = clamp(t, 0, 23.99);
  if (doy !== undefined) S.doy = doy;
  S.ref = false;
  const s = sunAt(S.doy, S.time);
  S.alt = s.alt;
  setSun(s.alt, s.dir, false);
  const [m, d] = ofDoy(S.doy);
  $('tlab').textContent = hhmm(S.time);
  $('slab').textContent =
    s.alt > 0
      ? `Sun ${Math.round(s.alt)}° high, from the ${CMP[Math.round(s.az / 22.5) % 16]}`
      : s.alt > -6
        ? 'Twilight'
        : 'Night';
  $('time').value = S.time;
  $('date').value = S.doy;
  $('dlab').textContent = d + ' ' + MON[m];
  lamps();
}
function refLight(side) {
  S.ref = true;
  S.alt = 23;
  const d = (side == 'e' ? new THREE.Vector3(0.3, 1, 0.42) : new THREE.Vector3(0.38, -1, 0.46)).normalize();
  setSun(23, d, true);
  $('slab').textContent = 'Same light as the still picture';
  $('tlab').textContent = 'Picture light';
  lamps();
}
function lamps() {
  const ev = 1 - smooth(3, 10, S.alt ?? 20);
  for (const r in ROOM) {
    const q = ROOM[r];
    q.lampT = S.ref
      ? 1
      : S.lights == 'on'
        ? 1
        : S.lights == 'off'
          ? 0
          : DARK.includes(r) || r == 'stairs_cp'
            ? 1
            : r == 'fbal' || r == 'rbal' || r == 'ext'
              ? 1 - smooth(-2, 4, S.alt)
              : ev > 0.01
                ? clamp(ev, 0.0, 1)
                : r == 'dress1' || r == 'dress2' || r == 'store' || r == 'toilet2'
                  ? 0.75
                  : 0.22;
  }
  for (const r in SITE) {
    const q = SITE[r],
      a = S.alt ?? 20;
    q.lampT =
      S.lights == 'on'
        ? 1
        : S.lights == 'off'
          ? 0
          : r == 'gl'
            ? 1
            : r == 'gpark' || r == 'cars'
              ? lerp(0.55, 1, ev)
              : r == 'groom' || r == 'gdrg'
                ? Math.max(ev, 0.35)
                : r == 'gbath' || r == 'gwc'
                  ? Math.max(ev, 0.75)
                  : 1 - smooth(-2, 4, a);
  }
}
const Ml = c => L3(c);
function bright(r, ref) {
  const m = RM(r).mean,
    q = RM(r).u;
  return ref
    ? Ml(m.lamp) + Ml(m.sky) + Ml(m.west) + Ml(m.east) + 0.01
    : Ml(m.lamp) * q.uLamp.value +
        Ml(m.sky) * SUN.sky +
        (Ml(m.west) * U.uWest.value + Ml(m.east) * U.uEast.value) * SUN.si +
        0.004;
}
