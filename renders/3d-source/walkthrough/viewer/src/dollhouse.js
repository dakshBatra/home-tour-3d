// The floor with its roof off, and the room names on it.

// dollhouse
function whoFill(f) {
  $('who').textContent = OWN[f];
  $('whof').textContent = FT(f);
  $('whon').textContent = f || 'G';
  $('whod').textContent =
    f == 4
      ? "Open plan: a living room seating 13 and dining for 10 by the kitchen's breakfast bar; a home theatre with 11 recliners and a snack bar behind its own wall. Wet kitchen, dressing room, 2 toilets, 2 balconies"
      : f
        ? '2 bedrooms, 2 dressing rooms, 2 toilets, living and dining, kitchen and wet kitchen, store, washing area, 2 balconies'
        : '3 cars inside (Crysta parked outside), drawing room, bedroom with attached toilet, outer toilet, rear setback, lift and stairs lobby, EV charger, inverter and meters';
}
function doll(keep) {
  $('toast').classList.remove('show');
  if (S.mode == 'view') leaveView();
  endTour();
  document.exitPointerLock?.();
  panel(null);
  S.mode = 'doll';
  S.dollTop = keep !== true && S.floor > 0;
  S.doll = dollCam(S.floor, S.dollTop);
  S.dollWH = [innerWidth, innerHeight];
  S.lift = null;
  U.uClip.value = 8;
  U.uDoll.value = 1;
  U.caps.visible = S.floor > 0;
  clipOn(true);
  copies();
  if (keep !== true) S.exp = 0;
  document.body.classList.add('dolling');
  $('label').classList.remove('show');
  whoFill(S.floor);
  $('tags').dataset.g = S.floor ? 1 : 0;
  hud();
  showKey = '';
}
function undoll(keep) {
  if (S.mode != 'doll') return;
  S.mode = 'walk';
  U.uClip.value = 99;
  U.uDoll.value = 0;
  U.caps.visible = false;
  clipOn(false);
  copies();
  if (keep !== true) S.exp = 0;
  document.body.classList.remove('dolling');
  hud();
  showKey = '';
}
// the keyboard turns, tilts and zooms the model, as dragging and pinching do
function turnModel(dt) {
  const k = S.keys,
    D = S.doll,
    side = (k.left || k.a ? 1 : 0) - (k.right || k.d ? 1 : 0),
    up = (k.up || k.w ? 1 : 0) - (k.down || k.s ? 1 : 0),
    zoom = (k.near ? 1 : 0) - (k.away ? 1 : 0);
  D.az += side * dt * 1.2;
  if (up) D.el = clamp(D.el + up * dt * 0.8, 0.35, 1.54);
  if (zoom) D.r = clamp(D.r * Math.exp(-zoom * dt * 0.9), 18, 150);
}
function spreadTags(L) {
  for (let it = 0; it < 10; it++)
    for (let i = 0; i < L.length; i++)
      for (let j = i + 1; j < L.length; j++) {
        const a = L[i],
          c = L[j],
          ox = (a.w + c.w) / 2 - Math.abs(a.x - c.x),
          oy = (a.h + c.h) / 2 - Math.abs(a.y - c.y);
        if (ox > 0 && oy > 0 && a.w > 6 && c.w > 6) {
          const d = ((a.y <= c.y ? -1 : 1) * Math.min(oy, 40)) / 2;
          a.y += d;
          c.y -= d;
        }
      }
  return L;
}
function dollTags() {
  const w = innerWidth,
    h = innerHeight,
    L = [];
  for (const e of $('tags').children) {
    const g = !S.floor;
    if (!!e.dataset.g != g) continue;
    const p = (g ? GTAG : TAGP)[e.dataset.r];
    _v.set(p[0], p[1], g ? (p[1] > 50 || p[1] < -6 ? 1 : 5.4) : e.dataset.r == 'stairs' ? 3 : 0.5).project(cam);
    L.push({ e, x: (_v.x * 0.5 + 0.5) * w, y: (-_v.y * 0.5 + 0.5) * h, w: e.offsetWidth + 6, h: e.offsetHeight + 4 });
  }
  // tags that land on top of each other are pushed apart up and down
  spreadTags(L);
  for (const t of L) t.e.style.transform = `translate(-50%,-50%) translate(${t.x}px,${t.y}px)`;
}
