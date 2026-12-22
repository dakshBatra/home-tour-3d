// The room label, the short messages at the bottom, and the fade to black between places.

// the screen goes dark, fn runs, the screen comes back; if fn ever fails, the screen must still come back (never leave it black)
function fade(fn) {
  const f = $('fade');
  f.classList.add('on');
  setTimeout(() => {
    try {
      fn();
    } finally {
      showKey = '';
      U.shadowDirty = true;
      setTimeout(() => f.classList.remove('on'), 90);
    }
  }, 260);
}
// ============================ map, tour, dollhouse, menus, input ============================
function toast(t, ms = 3200) {
  const e = $('toast');
  if (S.tl == t && S.t - S.tt < 3) return;
  S.tl = t;
  S.tt = S.t;
  e.textContent = t;
  e.classList.add('show');
  clearTimeout(toast.h);
  toast.h = setTimeout(() => e.classList.remove('show'), ms);
}
// a button that stays on: the look, and the same fact for screen readers
function lit(button, on) {
  button.classList.toggle('on', on);
  button.setAttribute('aria-pressed', on);
}
function setLabel(n, sub) {
  $('lname').textContent = n[0];
  $('lsize').textContent = sub || n[1];
}
let lastZone = '';
function zone() {
  const r = S.room;
  return !S.floor
    ? r
    : r == 'kitchen' && S.y < 6.04
      ? 'wet'
      : r == 'living' && S.x < -1.8 && S.floor != 4
        ? 'dining'
        : r;
}
function wetLabel() {
  const z = zone();
  if (z != lastZone) {
    lastZone = z;
    if (S.mode != 'tour') roomLabel();
  }
}
function roomLabel() {
  if (S.mode == 'ext') return;
  if (!S.room) S.room = roomAt(S.x, S.y);
  const z = zone();
  tell();
  setLabel(
    S.floor
      ? NAMES[(S.floor == 4 && { bed1: 'lounge', living: 'living4' }[z]) || z] || NAMES.living
      : GN[z] || NAMES[z],
  );
  const l = $('label');
  l.classList.remove('show');
  void l.offsetWidth;
  l.classList.add('show');
}
