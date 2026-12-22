// The graphics programs. On a first visit the browser has to make each one from nothing, and drawing with one that is not
// ready stops the whole page. So all of them are asked for at the start, while the house is still downloading, and the
// browser makes them side by side. A material made later with the same code and defines (in the same order) finds its
// program here. A new kind of material has to be added here too: tests/programs.mjs fails if one is missing.

let PROGRAMS; // settles when they are ready
function askPrograms() {
  SMOOTH = smoothProgram(); // first in the queue: the light maps need it before anything is drawn
  const kinds = [{ LM: 1 }, {}, { TR: 1, MUL: 1 }, { TR: 1 }], // baked light, plain, and the two see-through kinds
    surfaces = [
      ...kinds.map(k => ({ ...QUALITY, ...k })),
      ...[...kinds, { DS: 1 }, { LM: 1, HOLE: 1 }].map(k => ({ ...QUALITY, CAP: 1, ...k })),
    ].flatMap(d => [d, { ...d, CLIP: 1 }]), // CLIP: cut open, for the dollhouse and the flight into a floor
    others = [
      [DVS, DFS], // shadows
      [SVS, SFS], // sky
      [PVS, PFS], // street views from the windows
      [MVS, MFS], // mirrors
      [CVS, CFS], // flat colour
      [QVS, QFS], // the theatre screen
    ],
    stage = new THREE.Scene(),
    dot = new THREE.BufferGeometry().setAttribute('position', new THREE.Float32BufferAttribute(9, 3));
  for (const defines of surfaces) stage.add(new THREE.Mesh(dot, raw(VS, surfaceCode(), {}, { defines })));
  for (const [vs, fs] of others) stage.add(new THREE.Mesh(dot, raw(vs, fs, {})));
  PROGRAMS = Promise.race([
    R.compileAsync(stage, new THREE.PerspectiveCamera()),
    new Promise(done => setTimeout(done, 15000)), // never wait for ever: drawing works without this, only less smoothly
  ]).then(async () => {
    // three.js asks each program for its settings at first use, and that answer waits for all drawing asked for before it.
    // Asking now, before anything is drawn, gets the answers at once
    for (const [i, program] of R.info.programs.entries()) {
      program.getUniforms();
      if (i % 6 == 5) await nextFrame();
    }
  });
}
