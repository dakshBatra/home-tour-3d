// The main loop: move, draw, and lower the resolution if the device cannot keep up.

// main loop
let UN = [],
  last = 0,
  showKey = '',
  wbT = [1, 0, 0, 0, 1, 0, 0, 0, 1],
  slow = 0,
  fast = 0;
function frame(now) {
  requestAnimationFrame(frame);
  let dt = Math.min((now - last) / 1000, 0.1);
  last = now;
  if (S.mode == 'load' || (document.hidden && !S.force)) return;
  if (!(dt > 0)) dt = 0.016;
  step(dt);
  draw(dt);
  autoRes(dt);
}
function step(dt) {
  S.t += dt;
  if (S.mode == 'walk' && !S.lift) {
    let f = 0,
      s = 0,
      tn = 0;
    const k = S.keys;
    if (k.w || k.up || S.hold) f += 1;
    if (k.s || k.down) f -= 1;
    if (k.a) s -= 1;
    if (k.d) s += 1;
    if (k.left) tn += 1;
    if (k.right) tn -= 1;
    const P = S.pad,
      B = S.tb;
    if (P) {
      f += P.f;
      tn += P.t * Math.abs(P.t) * 0.8;
    }
    if (B) {
      if ('l' in B) s -= 1;
      if ('r' in B) s += 1;
    }
    S.yaw += tn * dt * 1.9;
    const sp = k.shift || S.run ? 9 : 5.2,
      l = Math.hypot(f, s) || 1,
      n = Math.max(1, l);
    const tx = ((Math.cos(S.yaw) * f + Math.sin(S.yaw) * s) / n) * sp,
      ty = ((Math.sin(S.yaw) * f - Math.cos(S.yaw) * s) / n) * sp,
      e = 1 - Math.exp(-dt * 11);
    S.vx = lerp(S.vx, tx, e);
    S.vy = lerp(S.vy, ty, e);
    const v = Math.hypot(S.vx, S.vy);
    if (v > 0.03) move(S.vx * dt, S.vy * dt);
    else {
      const p = { x: S.x, y: S.y };
      push(p, RAD);
      S.x = p.x;
      S.y = p.y;
    }
    S.bp = (S.bp || 0) + v * dt * 1.15;
    S.bob = lerp(S.bob || 0, Math.sin(S.bp * 2.4) * 0.035 * Math.min(v / 5, 1), 0.2);
  }
  if (S.mode == 'doll') turnModel(dt);
  if (S.lift) liftStep(dt);
  if (S.mode == 'tour') tourStep(dt);
  const ch = animDoors(dt);
  if (ch && S.mode == 'walk') {
    const p = { x: S.x, y: S.y };
    push(p, RAD);
    S.x = p.x;
    S.y = p.y;
  }
  if (S.sweep) {
    const w = S.sweep;
    w.t = Math.min(1, w.t + dt / 1.3);
    setTime(lerp(w.from, w.to, ez(w.t)));
    if (w.t == 1) S.sweep = null;
  }
  if (S.play) {
    S.time += dt * 0.55;
    if (S.time >= 24) S.time -= 24;
    setTime(S.time);
  }
  for (const r of UN) {
    const q = r,
      u = q.u.uLamp;
    if (Math.abs(u.value - q.lampT) > 0.002) {
      u.value = lerp(u.value, q.lampT, 1 - Math.exp(-dt * 5));
      q.dirty = true;
    } else u.value = q.lampT;
  }
}
function draw(dt) {
  if (S.mode == 'ext') return drawExt(dt);
  placeCam(dt);
  const G0 = S.floor == 0 && S.mode != 'view',
    r =
      S.mode == 'view'
        ? roomAt(cam.position.x, cam.position.y)
        : S.mode == 'doll' || S.mode == 'dive'
          ? G0
            ? 'gpark'
            : 'living'
          : roomAt(S.x, S.y);
  if (r != S.room && S.mode != 'doll' && S.mode != 'dive') {
    S.room = r;
    if (S.mode == 'walk') roomLabel();
  }
  const doll = S.mode == 'doll' || S.mode == 'dive';
  if (S.mode == 'walk' || S.mode == 'tour') wetLabel();
  if (U.shadowDirty && (S.t - sunT > 0.07 || S.force)) {
    sunT = S.t;
    renderShadow();
    showKey = '';
  }
  const key = r + doll + S.mode + S.floor + (G0 && S.z > 1);
  if (key != showKey || Object.keys(MOV).some(k => MOV[k].open != MOV[k].want)) {
    showFrom(r, doll);
    showKey = key;
  }
  if (G0) {
    const a = doll
      ? ['gpark', 'gyard', 'gdrg', 'groom', 'gbath', 'gwc', 'grear']
      : GIN.includes(r)
        ? [r, 'grear', 'gpark']
        : r == 'grear'
          ? [r, 'gdrg', 'groom', 'gpark']
          : r != 'stairs' && r != 'lift'
            ? ['gpark', 'gyard']
            : ['stairs', 'lift'].concat(MV_BY['Main door'][0].open > 0.01 ? ['gpark'] : []);
    for (const k of a) {
      const q = RM(k);
      if ((q.dirty || !q.env) && (S.t - (q.et || -9) > 0.4 || S.force)) {
        q.et = S.t;
        q.site ? captureSite(k) : captureEnv(q, w => showFloor(w, false));
        showFrom(r, doll);
        if (!S.force) break;
      }
    }
  } else if (!doll) {
    let n = S.force ? 20 : 1;
    const rs = [r, ...Object.keys(ROOM).filter(k => k != r && ROOM[k].g.visible && k != 'stairs_cp' && k != 'ext')];
    for (const k of rs)
      if (
        n > 0 &&
        (ROOM[k].dirty || !ROOM[k].env) &&
        (k == r ? S.t - (ROOM[k].et || -9) > 0.12 || S.force : S.t - (ROOM[k].et || -9) > 0.5 || S.force)
      ) {
        ROOM[k].et = S.t;
        captureEnv(ROOM[k], q => showFrom(q, false));
        showFrom(r, false);
        n--;
      }
  } else
    for (const k in ROOM)
      if (!ROOM[k].env && k != 'ext' && k != 'stairs_cp') {
        captureEnv(ROOM[k], q => showFrom(q, false));
        showFrom(r, true);
        break;
      }
  fillEnv(r);
  // exposure + white balance follow the room, like a camera would
  const er =
      S.mode == 'view'
        ? S.vr
        : S.mode == 'dive' && V.t > V.T * 0.45
          ? S.floor
            ? V.k == 'dining'
              ? 'living'
              : V.k == 'wet'
                ? 'kitchen'
                : V.k == 'lounge'
                  ? 'bed1'
                  : V.k
            : zoneG(V.p2.x, V.p2.y)
          : r,
    dl = doll && !(S.mode == 'dive' && V.t > V.T * 0.45);
  let ex = S.mode == 'view' ? H.views[S.view][5] : dl ? 0.45 : (EXP[er] ?? 0),
    ad = dl
      ? G0
        ? 0.95
        : clamp(Math.pow(0.42 / (bright('bed1') + 0.12), 0.6), 0.8, 2.6)
      : clamp(
          Math.pow(bright(er, 1) / bright(er), 0.72),
          0.45,
          G0 && er != 'stairs' && er != 'lift' && !GIN.includes(er) ? 2.3 : 7,
        );
  if (S.mode == 'view') ad = 1;
  const tE = Math.pow(2, ex) * ad,
    k = S.exp ? 1 - Math.exp(-dt * 3.2) : 1;
  S.exp = Math.exp(lerp(Math.log(S.exp || tE), Math.log(tE), k));
  const wm = dl ? (G0 ? H.wb.living : H.wb.master) : H.wb[WBK[er]] || H.wb.living,
    nz =
      S.mode == 'view'
        ? 0
        : (q => smooth(0.8, 1, (Ml(RM(q).mean.lamp) * RM(q).u.uLamp.value) / bright(q)))(dl && !G0 ? 'bed1' : er),
    wl = H.wb.living.flat(),
    wf = (G0 && !dl && OUTD.includes(er) ? dayWB(er) : wm.flat()).map((v, i) =>
      lerp(v, wl[i], nz * (G0 && er != 'stairs' && er != 'lift' ? 0.6 : 1)),
    );
  wbT = S.wb ? wbT.map((v, i) => lerp(v, wf[i], k)) : wf;
  S.wb = 1;
  U.uExp.value = S.exp;
  U.uWB.value.set(...wbT);
  for (const k in MOV) {
    const m = MOV[k];
    if (m.blk) m.blk.visible = !doll && m.g.visible && m.open < 0.004;
  }
  R.info.reset();
  U.room = r;
  U.uFog.value = G0 && !doll ? FOG * lerp(1, 0.28, smooth(-5, 14, S.alt ?? 20)) : 0;
  renderMirror(cam, doll);
  R.setRenderTarget(null);
  R.render(scene, cam);
  if (G0 && !doll && r != 'stairs' && r != 'lift') {
    upperFloors();
    showFrom(r, false);
    showKey = key;
  }
  S.calls = R.info.render.calls;
  S.tris = R.info.render.triangles;
  if (S.ui && (S.frame = (S.frame || 0) + 1) % 2 == 0) {
    miniDraw();
    if (S.mode == 'walk' && !TOUCH && S.frame % 6 == 0) {
      hot = pick(0, 0);
      $('hint').textContent = hot ? verb(hot) + '  ·  E or click' : '';
      $('cross').classList.toggle('on', !!hot);
    }
    if (S.mode == 'doll') dollTags();
  }
}
// outdoors a camera takes most of the blue out of open shade
const OUTD = ['gyard', 'street', 'grear'];
function dayWB(r) {
  const m = RM(r).mean,
    k = U.uSkyCol.value.toArray(),
    c = U.uSunCol.value.toArray(),
    E = [0, 1, 2].map(
      i =>
        m.sky[i] * k[i] +
        (m.west[i] * U.uWest.value + m.east[i] * U.uEast.value) * c[i] +
        m.lamp[i] * RM(r).u.uLamp.value * 0.4 +
        1e-4,
    ),
    l = L3(E),
    g = E.map(v => clamp(Math.pow(v / l, -0.62), 0.6, 1.6));
  return [g[0], 0, 0, 0, g[1], 0, 0, 0, g[2]];
}
function fillEnv(r) {
  for (const k in ROOM)
    if (!ROOM[k].u.tEnv.value) {
      const a = ROOM[r]?.env || ROOM.living.env || SITE.gpark.env;
      if (a) ROOM[k].u.tEnv.value = a.texture;
    }
}
function size() {
  const m = LOW ? 1.6 : 2;
  S.pr = Math.min(devicePixelRatio || 1, m) * (S.q || 1);
  R.setPixelRatio(S.pr);
  R.setSize(innerWidth, innerHeight, false);
  if (S.mode != 'load') draw(0.016);
}
function autoRes(dt) {
  if (S.mode == 'load' || Q.has('fixed')) return;
  S.fps = lerp(S.fps, 1 / dt, 0.05);
  if (S.fps < (LOW ? 27 : 38)) {
    if (++slow > 70 && (S.q || 1) > 0.5) {
      S.q = Math.max(0.5, (S.q || 1) * 0.85);
      slow = fast = 0;
      S.fps = 50;
      size();
    }
  } else slow = 0;
  if (S.fps > 57) {
    if (++fast > 900 && (S.q || 1) < 1 && !S.up) {
      S.up = 1;
      S.q = Math.min(1, (S.q || 1) * 1.12);
      fast = 0;
      size();
    }
  } else fast = 0;
}
