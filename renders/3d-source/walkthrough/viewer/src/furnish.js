// Online only, once the house is on screen: brings in the rooms you cannot see from the street, then swaps the small
// light maps and textures for the sharp ones. The offline page has everything from the start.

const LATER = { state: WEB ? 'coming' : 'here', floor: -1 };

// can a floor open yet? If not, it is remembered and opens by itself when the rooms have arrived
function roomsHere(f) {
  if (LATER.state == 'here') return true;
  LATER.floor = f;
  toast('Bringing the furniture in…', 60000);
  if (LATER.state == 'failed') furnish();
  return false;
}
async function furnish() {
  LATER.state = 'coming';
  try {
    // fetch everything first, so that a broken connection leaves nothing half placed and it can simply be tried again
    const [rooms, fourth, ground] = await Promise.all(
      ['geo_later', 't_geo_later', 's_geo_later'].map(async id => inflate(await bytes(id))),
    );
    await placeRooms(rooms, H.later);
    await placeFourth(fourth, HT.later);
    await placeSite(ground, HS.later);
    await placeScreen();
    await setPano(1);
  } catch (e) {
    console.warn('The rooms did not arrive:', e);
    LATER.state = 'failed';
    if (LATER.floor >= 0) toast('Part of the house did not arrive. Check your internet, then choose the floor again.', 9000);
    LATER.floor = -1;
    return;
  }
  LATER.state = 'here';
  redoLight();
  if (LATER.floor >= 0) {
    $('toast').classList.remove('show');
    chooseFloor(LATER.floor);
  }
  sharpen().catch(e => console.warn('Staying with the small pictures:', e));
}
// shadows and reflections were made without the new parts
function redoLight() {
  markSmall();
  U.shadowDirty = true;
  showKey = '';
  for (const r of UN) r.dirty = true;
}
// waits for a moment when a short pause goes unnoticed: standing still or looking at the building, but not in a flight
const calm = () =>
  new Promise(done => {
    const t0 = performance.now(),
      look = () => {
        const still =
          (S.mode == 'ext' && X.ph == 'pick') ||
          S.mode == 'doll' ||
          S.mode == 'view' ||
          (S.mode == 'walk' && !S.lift && Math.hypot(S.vx, S.vy) < 0.05);
        still || Q.has('hold') || performance.now() - t0 > 12000 ? done() : setTimeout(look, 150);
      };
    look();
  });
async function sharpen() {
  if (!LOW && !navigator.connection?.saveData) {
    for (const id in LIGHT) await loadLight(id, true);
    await loadTextures(true);
    redoLight();
  }
  window.FULL = true;
}
