// The lift ride.

// lift
const LIFTC = [17.6, 18.9];
function inLift() {
  return S.x > 13.9 && S.x < 20.1 && S.y > 16.1 && S.y < 21.55;
}
function goLift(f) {
  if (S.lift || (f == S.floor && !S.lift)) {
    if (f == S.floor) {
      toast('You are already on the ' + FT(f).toLowerCase());
      liftDoors(true);
    }
    return;
  }
  if (S.mode != 'walk') return;
  if (S.floor == 0) useGrid(0);
  S.lift = { f, t: 0, from: S.floor, inside: inLift() };
}
function liftStep(dt) {
  const L = S.lift;
  L.t += dt;
  if (!L.inside) {
    const d = Math.hypot(S.x - LIFTC[0], S.y - LIFTC[1]);
    if (!L.p) {
      L.p = 1;
    }
    liftDoors(false);
    if (L.t > 1.2) {
      fade(() => {
        lookTo(LIFTC[0], LIFTC[1], LIFTC[0] + 0.2, 30);
        L.inside = true;
        L.t = 0;
      });
      L.inside = 'w';
    }
    return;
  }
  if (L.inside == 'w') return;
  if (L.t < 1.1) {
    liftDoors(false);
    return;
  }
  if (!L.go) {
    L.go = 1;
    L.n = Math.abs(L.f - L.from);
  }
  const T = 1.1 + L.n * 2.2;
  MAPF(
    'Lift ' + (L.f > L.from ? '▲ ' : '▼ ') + ORD[clamp(Math.round(lerp(L.from, L.f, (L.t - 1.1) / (T - 1.1))), 0, 4)],
  );
  S.bob = Math.sin(S.t * 30) * 0.004;
  if (L.t > T) {
    setFloor(L.f);
    MAPF(FT(S.floor));
    liftDoors(true);
    S.lift = null;
  }
}
