// The menus, the buttons, and jumping to a room.

// menus
// a room the current floor does not have (the lift can arrive during the fade) leaves you where you are
function jump(k) {
  const r = k;
  const go = () => {
    leaveView();
    endTour();
    undoll();
    S.lift = null;
    for (const m of Object.values(MOV))
      if (m.kind == 'door' && m.label != 'Shower door') {
        m.want = m.open = 0;
        pose(m);
      }
    SEG = segs();
    if (r == 'lift') {
      lookTo(17.3, 24.4, 17.6, 19);
      liftDoors(true);
    } else if (S.floor) {
      const j = JP(r);
      if (j) lookTo(...j);
    } else if (GJ[r]) {
      useGrid(0);
      lookTo(...GJ[r]);
      S.z = S.sz = ground(S.x, S.y, 0);
    }
    const p = { x: S.x, y: S.y };
    push(p, RAD);
    S.x = p.x;
    S.y = p.y;
    S.exp = 0;
    S.room = '';
    roomLabel();
    hud();
  };
  fade(go);
  panel(null);
}
// lights up the room you are standing in
function markHere() {
  const z = zone(),
    here = S.mode == 'doll' ? '' : !S.floor ? ({ gpark: 'xuv' }[z] ?? z) : (S.floor == 4 && { bed1: 'lounge', living: 'living4' }[z]) || z;
  for (const b of document.querySelectorAll('#jlist button, #glist button')) {
    b.classList.toggle('on', b.dataset.k == here);
    b.dataset.k == here ? b.setAttribute('aria-current', 'location') : b.removeAttribute('aria-current');
  }
}
let cur = null,
  pfrom = null;
function panel(id) {
  const a = document.activeElement,
    kb = !!(a && a.closest && a.closest('#bar') && a.matches(':focus-visible'));
  cur = cur == id ? null : id;
  document.body.classList.toggle('pan', !!cur);
  document.querySelectorAll('.panel').forEach(p => p.classList.toggle('open', p.id == cur));
  document.querySelectorAll('#bar button[data-p]').forEach(b => {
    b.classList.toggle('on', b.dataset.p == cur);
    b.setAttribute('aria-expanded', b.dataset.p == cur);
  });
  if (cur) $('toast').classList.remove('show');
  if (cur == 'p-jump') markHere();
  if (cur) document.exitPointerLock?.();
  // opened from the keyboard: move focus into the menu, and give it back to the menu's button when the menu closes
  if (cur && kb) {
    pfrom = a;
    [...$(cur).querySelectorAll('.scroll :is(button,input)')].find(e => e.offsetParent)?.focus();
  } else if (pfrom) {
    const p = pfrom,
      f = document.activeElement;
    pfrom = null;
    if (!cur && (!f || f == document.body || $(p.dataset.p).contains(f))) p.focus();
  }
}
const setIcon = (button, name) => button.querySelector('use').setAttribute('href', '#i-' + name);
function hud() {
  const m = S.mode;
  document.body.dataset.mode = m;
  if (m != 'walk' && (S.pad || (S.tb && Object.keys(S.tb).length))) padOff();
  $('bdoll').classList.toggle('on', m == 'doll');
  $('btour').classList.toggle('on', m == 'tour');
  const paused = T && !T.play;
  $('tplay').lastElementChild.textContent = paused ? 'Resume' : 'Pause';
  setIcon($('tplay'), paused ? 'play' : 'pause');
}
function buildMenus() {
  const J = $('jlist');
  for (const k of [
    'stairs',
    'living',
    'living4',
    'dining',
    'kitchen',
    'wet',
    'bed1',
    'lounge',
    'dress1',
    'toilet1',
    'fbal',
    'bed2',
    'theatre',
    'store',
    'wash',
    'rbal',
    'dress2',
    'toilet2',
    'lift',
  ]) {
    const b = document.createElement('button');
    if (k == 'theatre' || k == 'lounge' || k == 'living4') b.dataset.f4 = 1;
    else if (MP4[k] || k == 'bed1' || k == 'dining' || k == 'living') b.dataset.f4 = 0;
    b.className = 'card';
    b.dataset.k = k;
    b.innerHTML = `<b>${NAMES[k][0]}</b><small>${NAMES[k][1]}</small>`;
    b.onclick = () => jump(k == 'living4' ? 'living' : k);
    J.append(b);
  }
  for (const k of [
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
    'lift',
    'street',
  ]) {
    const b = document.createElement('button');
    b.className = 'card';
    b.dataset.k = k;
    b.innerHTML = `<b>${GN[k][0]}</b><small>${GN[k][1] || 'Ground floor'}</small>`;
    b.onclick = () => jump(k);
    $('glist').append(b);
  }
  for (const f of [4, 3, 2, 1, 0]) {
    const b = document.createElement('button');
    b.dataset.f = f;
    b.className = 'card';
    b.innerHTML = `<i class="lift">${f || 'G'}</i><span><b>${OWN[f]}</b><small>${FDET[f]}</small></span>`;
    b.onclick = () => chooseFloor(f);
    b.onpointerenter = b.onfocus = () => hover(f);
    b.onpointerleave = b.onblur = () => hover(-1);
    $('floors').append(b);
  }
  const L = $('vlist'),
    by = {};
  for (const k in H.views) {
    const b = k.replace(/_\d$/, '');
    (by[b] = by[b] || []).push(k);
  }
  for (const r of [
    'stairs',
    'living',
    'dining',
    'kitchen',
    'bed1',
    'dress1',
    'toilet1',
    'fbal',
    'bed2',
    'store',
    'wash',
    'rbal',
    'dress2',
    'toilet2',
  ]) {
    const d = document.createElement('div');
    d.className = 'vrow';
    const n = document.createElement('b');
    n.textContent = NAMES[r][0];
    d.append(n);
    (by[VW[r]] || []).sort().forEach((k, i) => {
      const b = document.createElement('button');
      b.className = 'btn';
      b.textContent = i + 1;
      b.title = k + '.jpg';
      b.setAttribute('aria-label', NAMES[r][0] + ' view ' + (i + 1));
      b.onclick = () => {
        fade(() => {
          undoll();
          savedView(k);
        });
      };
      d.append(b);
    });
    L.append(d);
  }
  for (const r in TAGP) {
    const b = document.createElement('button');
    b.dataset.r = r;
    if (r == 'theatre' || r == 'lounge' || r == 'living4') b.dataset.f4 = 1;
    else if (MP4[r] || r == 'bed1' || r == 'dining' || r == 'living') b.dataset.f4 = 0;
    b.innerHTML = `<b>${r == 'dining' ? 'Dining' : SHORT[r]}</b><span>${NAMES[r][1].replace('part of the living room', '')}</span>`;
    b.onclick = () => dive(r == 'living4' ? 'living' : r);
    $('tags').append(b);
  }
  for (const r in GTAG) {
    const b = document.createElement('button');
    b.dataset.r = r;
    b.dataset.g = 1;
    b.innerHTML = `<b>${(innerWidth < 700 && GSH[r]) || GN[r][0]}</b><span>${GN[r][1]}</span>`;
    b.onclick = () => (r == 'lift' ? jump(r) : dive(r));
    $('tags').append(b);
  }
  document.querySelectorAll('[data-floor]').forEach(
    b =>
      (b.onclick = () => {
        const f = +b.dataset.floor;
        if (S.mode == 'doll') {
          if (f != S.floor)
            fade(() => {
              undoll();
              setFloor(f, true);
              doll(true);
            });
          return;
        }
        leaveView();
        endTour();
        goLift(f);
        panel(null);
      }),
  );
  document.querySelectorAll('[data-lights]').forEach(
    b =>
      (b.onclick = () => {
        S.lights = b.dataset.lights;
        document.querySelectorAll('[data-lights]').forEach(q => q.classList.toggle('on', q == b));
        if (S.ref && S.mode != 'view') S.ref = false;
        lamps();
      }),
  );
  document.querySelectorAll('[data-t]').forEach(
    b =>
      (b.onclick = () => {
        S.play = false;
        $('tplaysun').classList.remove('on');
        setTime(+b.dataset.t);
      }),
  );
  $('time').oninput = e => {
    S.play = false;
    $('tplaysun').classList.remove('on');
    setTime(+e.target.value);
  };
  $('date').oninput = e => setTime(undefined, +e.target.value);
  $('tplaysun').onclick = e => {
    S.play = !S.play;
    e.currentTarget.classList.toggle('on', S.play);
  };
  $('tprev').onclick = () => tourGo(Math.max(0, T.i - 1), true);
  $('tnext').onclick = () => (T.i + 1 >= TL().length ? tourEnd() : tourGo(T.i + 1, true));
  $('tplay').onclick = () => {
    T.play = !T.play;
    hud();
  };
  $('tstop').onclick = endTour;
  document.querySelectorAll('#bar button[data-p]').forEach(b => (b.onclick = () => panel(b.dataset.p)));
  document.querySelectorAll('.panel .close').forEach(b => (b.onclick = () => panel(null)));
  $('btour').onclick = () => (S.mode == 'tour' ? endTour() : (undoll(), startTour()));
  $('bbld').onclick = $('wback').onclick = toBuilding;
  $('wtour').onclick = () =>
    fade(() => {
      undoll();
      startTour();
    });
  $('wwalk').onclick = () => dive(S.floor ? 'stairs' : 'gyard');
  $('skip').onclick = () => {
    if (X.ph == 'intro') {
      X.t = Math.max(X.t, TIN - 0.5);
    }
  };
  $('bdoll').onclick = () => (S.mode == 'doll' ? fade(undoll) : fade(doll));
  $('vexit').onclick = () => fade(leaveView);
  $('vsave').onclick = shot;
  $('vhide').onclick = () => clean(true);
  $('mini').onclick = () => panel('p-jump');
  f4ui();
}
function f4ui() {
  document
    .querySelectorAll('[data-f4]')
    .forEach(b => (b.style.display = (b.dataset.f4 == '1') == (S.floor == 4) ? '' : 'none'));
}
function clean(v) {
  S.ui = !v;
  document.body.classList.toggle('clean', v);
  if (v) toast(TOUCH ? 'Tap the screen to bring the buttons back' : 'Press H to bring the buttons back', 2200);
}
function shot() {
  draw(0.016);
  const u = $('view').toDataURL('image/png'),
    a = document.createElement('a');
  a.href = u;
  a.download = 'house-' + (S.view || S.room) + '.png';
  a.click();
}
function opening() {
  $('welcome').classList.add('gone');
  setTimeout(() => $('welcome')?.remove(), 1500);
  S.sound = true;
  startIntro();
  $('view').focus();
}
function enter(fn, f = 1) {
  $('welcome')?.remove();
  S.sound = true;
  setFloor(f, true);
  S.mode = 'walk';
  setX('');
  copies();
  if (f) lookTo(9.7, 22.3, -3.2, 30.6, -0.07);
  else {
    lookTo(...GJ.gyard);
  }
  S.exp = 0;
  showKey = '';
  const p = { x: S.x, y: S.y };
  for (let i = 0; i < 20; i++) push(p, RAD);
  S.x = p.x;
  S.y = p.y;
  roomLabel();
  hud();
  fn && fn();
}
let told = 0;
function tell() {
  if (told) return;
  told = 1;
  toast(
    (CRASHED ? 'The phone ran short of memory last time, so the picture is a little softer now. ' : '') +
      (TOUCH
        ? 'Push the round pad to walk and turn. Drag the screen to look around. Tap a door or drawer to open it.'
        : 'W A S D to walk, mouse to look. Click a door, drawer or wardrobe to open it.'),
    CRASHED ? 9000 : 6500,
  );
}
