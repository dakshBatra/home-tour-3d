// Puts unpacked meshes into their rooms. Doors, drawers, fans and the lift become movers (MOV) that can open or turn.

function addMesh(gr, kind, geo, rm) {
  const m = new THREE.Mesh(geo, rm[kind]);
  m.renderOrder = kind == 'tr' ? 10 : 0;
  gr.add(m);
  if (kind == 'tr') {
    // glass is drawn twice: once to tint what is behind it, once to add its own reflections
    const a = new THREE.Mesh(geo, rm.ta);
    a.renderOrder = 10;
    m.add(a);
  }
  return m;
}
function addPart(id, info, home, mesh) {
  let M = MOV[id];
  if (!M) {
    M = MOV[id] = { id, ...info, g: new THREE.Group(), open: 0, want: 0, ms: [] };
    M.g.matrixAutoUpdate = false;
    home.add(M.g);
  }
  M.ms.push(mesh(M.g));
}
async function placeRooms(D, groups, tell = () => {}) {
  let n = 0;
  for (const G of groups) {
    const [id, kind] = G,
      g = geom(D, G, H),
      r = ROOM[id];
    if (r) {
      const m = addMesh(r.g, kind, g, r);
      if (r.x4) m.userData.f4 = false;
      if (id == 'stairs' || id == 'stairs_cp')
        for (const s of [-1, 1]) {
          const k = addMesh(r.g, kind, g, r);
          k.position.z = s * H.RS;
          k.userData.copy = 1;
        }
      if (id == 'stairs_cp') m.visible = false;
    } else {
      const d = H.mv[id];
      addPart(id, d, d.kind == 'door' || d.kind == 'lift' ? scene : ROOM[d.room].g, to => addMesh(to, kind, g, ROOM[d.room]));
    }
    if (++n % 40 == 0 || G[2] > 40000) {
      tell(n / groups.length);
      await nextFrame();
    }
  }
}
// The 4th floor: the home theatre in place of Bedroom-2, Dressing room 2, the store and the washing area, and the open
// living room, kitchen and lounge. They are shown instead of the usual rooms on that floor only.
async function placeFourth(D, groups) {
  for (const G of groups) {
    const r = ROOM[G[0]];
    if (G[0] == 'theatre') addMesh(r.g, G[1], geom(D, G, H), r);
    else {
      const m = addMesh(r.g, G[1], geom(D, G, H), r.x4);
      m.userData.f4 = true;
      m.visible = false;
    }
    await nextFrame();
  }
}
// the picture on the theatre's 150 inch screen
async function placeScreen() {
  const x = -10.61,
    y0 = 39.85,
    y1 = 50.75,
    z0 = 2.085,
    z1 = 8.215,
    g = new THREE.BufferGeometry();
  g.setIndex([0, 1, 2, 0, 2, 3]);
  g.setAttribute('position', new THREE.Float32BufferAttribute([x, y0, z0, x, y1, z0, x, y1, z1, x, y0, z1], 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute([0, 1, 1, 1, 1, 0, 0, 0], 2));
  ROOM.theatre.g.add(
    new THREE.Mesh(
      g,
      raw(
        QVS,
        QFS,
        { tS: { value: tex2(await bmp('t_scr'), { mip: true, an: 4, srgb: false }) }, uK: { value: 0.92 } },
        { polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -4 },
      ),
    ),
  );
}
// the ground floor, the cars, the front of the building and the street
async function placeSite(D, groups, tell = () => {}) {
  let n = 0;
  U.west ||= [];
  for (const G of groups) {
    const [id, kind] = G,
      d = HS.mv[id],
      u = SITE[d ? d.room : id],
      m = new THREE.Mesh(geom(D, G, HS), u[kind]);
    m.renderOrder = kind == 'tr' ? 10 : 0;
    if (d)
      addPart(id, { ...d, site: 1 }, d.kind == 'cab' || d.kind == 'fan' ? SITE[d.room].g : scene, to => {
        to.add(m);
        return m;
      });
    else {
      u.g.add(m);
      if (G[6]) U.west.push(m);
    }
    if (++n % 6 == 0 || G[2] > 40000) {
      tell(n / groups.length);
      await nextFrame();
    }
  }
}
// small things (furniture, plants, taps) can be left out of far views: vc is 1 for solid ones, 0 for glass
function markSmall() {
  for (const r of UN)
    r.g.traverse(m => {
      if (m.isMesh && m.geometry.attributes.colA) m.userData.vc = m.material.transparent ? 0 : 1;
    });
}
