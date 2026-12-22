// Keyboard, mouse, touch and the walking pad.

// input
function padOff() {
  S.pad = null;
  S.padId = null;
  S.tb = {};
  const p = $('pad');
  if (!p) return;
  p.classList.remove('on');
  $('knob').style.transform = '';
  for (const b of document.querySelectorAll('#padr .hold')) b.classList.remove('on');
}
function bind() {
  const c = $('view'),
    K = {
      KeyW: 'w',
      KeyA: 'a',
      KeyS: 's',
      KeyD: 'd',
      ArrowUp: 'up',
      ArrowDown: 'down',
      ArrowLeft: 'left',
      ArrowRight: 'right',
      ShiftLeft: 'shift',
      ShiftRight: 'shift',
    },
    ZOOM = { Equal: 'near', NumpadAdd: 'near', Minus: 'away', NumpadSubtract: 'away' };
  // after a key press the focus follows from screen to screen; after a click or a tap it stays out of the way
  addEventListener('keydown', () => (S.kb = true), true);
  addEventListener('pointerdown', () => (S.kb = false), true);
  addEventListener('keydown', e => {
    if (S.mode == 'load' || S.mode == 'dive') return;
    if (S.mode == 'ext') {
      if (X.ph == 'intro' && (e.code == 'Escape' || e.code == 'Space' || e.code == 'Enter')) $('skip').click();
      else if (X.ph == 'pick') {
        const n = '01234G'.indexOf(e.key.toUpperCase?.() || e.key);
        if (n >= 0 && e.key.length == 1) chooseFloor(n % 5);
        else if (e.code == 'ArrowUp' || e.code == 'ArrowDown') {
          e.preventDefault();
          hover(clamp((X.hov < 0 ? (e.code == 'ArrowUp' ? -1 : 5) : X.hov) + (e.code == 'ArrowUp' ? 1 : -1), 0, 4));
        } else if (e.code == 'Enter' && X.hov >= 0 && e.target.tagName != 'BUTTON') chooseFloor(X.hov);
      }
      return;
    }
    const k = K[e.code],
      inp = e.target.tagName == 'INPUT';
    if (inp && k) return;
    if (S.mode == 'doll' && ZOOM[e.code] && !e.metaKey && !e.ctrlKey) {
      S.keys[ZOOM[e.code]] = true;
      return;
    }
    if (k && !e.metaKey && !e.ctrlKey) {
      if (S.mode == 'view' && k != 'shift') (leaveView(), hud());
      else if (S.mode == 'tour' && k != 'shift') endTour();
      S.keys[k] = true;
      if (k.length > 1 && k != 'shift') e.preventDefault();
    } else if (e.code == 'KeyE' && !e.repeat) {
      if (S.mode == 'walk') {
        const m = hot || pick(0, 0);
        if (m) act(m);
      }
    } else if (e.code == 'KeyH' && !e.repeat) clean(S.ui);
    else if (e.code == 'KeyM') panel('p-jump');
    else if (e.code == 'KeyP' && !e.repeat) shot();
    else if (e.code == 'Escape') {
      if (cur) panel(null);
      else if (S.mode == 'view') fade(leaveView);
      else if (S.mode == 'tour') endTour();
      else if (S.mode == 'doll') fade(undoll);
    } else if (e.code == 'Space' && S.mode == 'tour' && !/^(BUTTON|INPUT)$/.test(e.target.tagName)) {
      e.preventDefault();
      T.play = !T.play;
      hud();
    }
  });
  addEventListener('keyup', e => {
    const k = K[e.code] || ZOOM[e.code];
    if (k) S.keys[k] = false;
  });
  addEventListener('blur', () => {
    S.keys = {};
    S.hold = false;
    padOff();
  });
  const P = new Map();
  let dn = null,
    pinch = 0;
  const turn = (dx, dy, k) => {
    S.yaw -= dx * k;
    S.pitch = clamp(S.pitch - dy * k, -1.35, 1.35);
  };
  c.addEventListener('pointerdown', e => {
    if (S.mode == 'load' || S.mode == 'dive') return;
    if (!S.ui && TOUCH) {
      clean(false);
      return;
    }
    if (cur) panel(null);
    P.set(e.pointerId, [e.clientX, e.clientY]);
    try {
      c.setPointerCapture(e.pointerId);
    } catch (_) {}
    dn = { x: e.clientX, y: e.clientY, t: performance.now(), m: 0, b: e.button };
    if (S.lock && S.mode == 'walk') {
      const m = pick(0, 0);
      if (m) act(m);
      dn = null;
    }
  });
  c.addEventListener('pointermove', e => {
    if (S.mode == 'ext') {
      X.mx = (e.clientX / innerWidth) * 2 - 1;
      X.my = (e.clientY / innerHeight) * 2 - 1;
      if (X.ph == 'pick' && e.pointerType != 'touch') hover(floorAt(X.mx, -X.my));
      return;
    }
    if (S.lock) {
      if (S.mode == 'walk') turn(clamp(e.movementX, -180, 180), clamp(e.movementY, -180, 180), 0.0021);
      return;
    }
    const q = P.get(e.pointerId);
    if (!q) return;
    const dx = e.clientX - q[0],
      dy = e.clientY - q[1];
    q[0] = e.clientX;
    q[1] = e.clientY;
    if (dn) dn.m += Math.abs(dx) + Math.abs(dy);
    if (S.mode == 'doll') {
      const D = S.doll;
      if (P.size > 1) {
        const a = [...P.values()],
          d = Math.hypot(a[0][0] - a[1][0], a[0][1] - a[1][1]);
        if (pinch) D.r = clamp((D.r * pinch) / d, 18, 150);
        pinch = d;
        pan(dx * 0.5, dy * 0.5);
        return;
      }
      if (e.buttons & 2 || e.shiftKey) pan(dx, dy);
      else {
        D.az -= dx * 0.006;
        D.el = clamp(D.el + dy * 0.005, 0.35, 1.54);
      }
      return;
    }
    if (S.mode == 'tour' && dn && dn.m > 14) return;
    if (S.mode == 'view' && dn && dn.m > 10) {
      leaveView();
      hud();
    }
    if (S.mode == 'walk') turn(dx, dy, TOUCH ? 0.0052 : 0.004);
  });
  const pan = (dx, dy) => {
    const D = S.doll,
      k = D.r * 0.0011,
      s = Math.sin(D.az),
      q = Math.cos(D.az);
    D.x = clamp(D.x + (s * dx - q * dy) * k, -20, 30);
    D.y = clamp(D.y + (-q * dx - s * dy) * k, -25, 65);
  };
  // on a touch screen the room names in the dollhouse let the finger through (CSS), so a drag that starts on one still turns the model;
  // a tap picks the nearest name within 20px, which also helps when a small name is just missed
  const nearTag = (x, y) => {
    let b = null,
      bd = 20;
    for (const t of $('tags').children) {
      if (!t.offsetWidth) continue;
      const q = t.getBoundingClientRect(),
        d = Math.hypot(Math.max(q.left - x, 0, x - q.right), Math.max(q.top - y, 0, y - q.bottom));
      if (d < bd) {
        bd = d;
        b = t;
      }
    }
    return b;
  };
  const up = e => {
    P.delete(e.pointerId);
    if (
      S.mode == 'doll' &&
      dn &&
      e.type == 'pointerup' &&
      e.pointerType != 'mouse' &&
      dn.m < 9 &&
      performance.now() - dn.t < 450 &&
      P.size == 0
    ) {
      const t = nearTag(e.clientX, e.clientY);
      if (t) {
        dn = null;
        t.click();
        return;
      }
    }
    if (S.mode == 'ext') {
      if (X.ph == 'pick' && dn && dn.m < 12 && e.type == 'pointerup') {
        const f = floorAt((e.clientX / innerWidth) * 2 - 1, -((e.clientY / innerHeight) * 2 - 1));
        if (f >= 0) chooseFloor(f);
      }
      dn = null;
      return;
    }
    if (P.size < 2) pinch = 0;
    if (dn && e.type == 'pointerup' && dn.m < 9 && performance.now() - dn.t < 450 && S.mode == 'walk' && !S.lock) {
      const m = pick((e.clientX / innerWidth) * 2 - 1, -((e.clientY / innerHeight) * 2 - 1), TOUCH ? 11 : 9);
      if (m) act(m);
      else if (!TOUCH && c.requestPointerLock) {
        try {
          const p = c.requestPointerLock();
          p && p.catch && p.catch(() => {});
        } catch (_) {}
      }
    }
    dn = null;
  };
  c.addEventListener('pointerup', up);
  c.addEventListener('pointercancel', up);
  c.addEventListener('contextmenu', e => e.preventDefault());
  document.addEventListener('pointerlockchange', () => {
    S.lock = document.pointerLockElement == c;
    document.body.classList.toggle('locked', S.lock);
  });
  c.addEventListener(
    'wheel',
    e => {
      e.preventDefault();
      if (S.mode == 'doll') S.doll.r = clamp(S.doll.r * Math.exp(e.deltaY * 0.0012), 18, 150);
    },
    { passive: false },
  );
  const pd = $('pad'),
    kn = $('knob'),
    dz = v => {
      const a = Math.abs(v);
      return a < 0.2 ? 0 : Math.sign(v) * Math.min(1, (a - 0.2) / 0.72);
    },
    pm = e => {
      const r = pd.getBoundingClientRect(),
        R = r.width / 2,
        L = R - kn.offsetWidth / 2;
      let dx = e.clientX - r.left - R,
        dy = e.clientY - r.top - R;
      const d = Math.hypot(dx, dy);
      if (d > L) {
        dx *= L / d;
        dy *= L / d;
      }
      kn.style.transform = 'translate(' + dx.toFixed(1) + 'px,' + dy.toFixed(1) + 'px)';
      S.pad = { f: dz(-dy / L), t: dz(-dx / L) };
    },
    pe = e => {
      if (e.pointerId !== S.padId) return;
      S.padId = null;
      S.pad = null;
      pd.classList.remove('on');
      kn.style.transform = '';
    };
  pd.addEventListener('pointerdown', e => {
    e.preventDefault();
    if (S.mode != 'walk' || S.padId != null) return;
    S.padId = e.pointerId;
    try {
      pd.setPointerCapture(e.pointerId);
    } catch (_) {}
    pd.classList.add('on');
    pm(e);
  });
  pd.addEventListener('pointermove', e => {
    if (e.pointerId === S.padId) pm(e);
  });
  for (const t of ['pointerup', 'pointercancel', 'lostpointercapture']) pd.addEventListener(t, pe);
  for (const [id, k] of [
    ['sl', 'l'],
    ['sr', 'r'],
  ]) {
    const b = $(id),
      u = e => {
        if (S.tb && S.tb[k] === e.pointerId) {
          delete S.tb[k];
          b.classList.remove('on');
        }
      };
    b.addEventListener('pointerdown', e => {
      e.preventDefault();
      if (S.mode != 'walk') return;
      (S.tb = S.tb || {})[k] = e.pointerId;
      b.classList.add('on');
      try {
        b.setPointerCapture(e.pointerId);
      } catch (_) {}
    });
    for (const t of ['pointerup', 'pointercancel', 'lostpointercapture']) b.addEventListener(t, u);
  }
  $('run').addEventListener('click', () => {
    S.run = !S.run;
    lit($('run'), S.run);
  });
  for (const el of [pd, $('padr')]) el.addEventListener('contextmenu', e => e.preventDefault());
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) padOff();
  });
  addEventListener('resize', () => {
    clearTimeout(bind.h);
    bind.h = setTimeout(() => {
      size();
      miniInit();
      const o = S.dollWH;
      if (
        S.mode == 'doll' &&
        o &&
        (o[0] < o[1] != POR() || Math.abs(innerWidth - o[0]) > 40 || Math.abs(innerHeight - o[1]) > o[1] * 0.2)
      ) {
        S.doll = dollCam(S.floor, S.dollTop);
        S.dollWH = [innerWidth, innerHeight];
      }
    }, 80);
  });
  document.addEventListener('visibilitychange', () => {
    last = performance.now();
    S.keys = {};
    S.hold = false;
  });
  c.addEventListener('webglcontextlost', e => {
    e.preventDefault();
    $('err').hidden = false;
    $('errt').textContent = 'The graphics memory was taken away by the browser. Please reload the page.';
  });
}
function act(m) {
  if (m.kind == 'lift') {
    const w = !m.want;
    liftDoors(w);
    return;
  }
  if (m.label == 'Gate') {
    const o = MV_BY.Gate.filter(q => q.want);
    if (o.length) for (const q of o) toggle(q, 0);
    else toggle(m, 1);
    return;
  }
  if (m.label == 'Washing machine' || m.kind == 'cab' || m.kind == 'door') toggle(m);
}
