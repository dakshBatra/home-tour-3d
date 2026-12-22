// Unpacks one packed mesh into a three.js geometry.

// one packed mesh -> browser geometry
function geom(D, [id, kind, nv, ni, off, ps], HH) {
  let o = off;
  const pl = (n, b) => {
      const a = new Uint32Array(n);
      for (let k = 0; k < b; k++) {
        const s = 8 * k;
        for (let i = 0; i < n; i++) a[i] |= D[o + i] << s;
        o += n;
      }
      return a;
    },
    zz = v => (v >>> 1) ^ -(v & 1),
    PS = ps || HH.PS;
  const ix = pl(ni, 3),
    I = nv > 65535 ? new Uint32Array(ni) : new Uint16Array(ni);
  let p = 0;
  for (let i = 0; i < ni; i++) {
    p += zz(ix[i]);
    I[i] = p;
  }
  const P = new Float32Array(nv * 3);
  for (let c = 0; c < 3; c++) {
    const a = pl(nv, 3);
    let q = 0;
    for (let i = 0; i < nv; i++) {
      q += zz(a[i]);
      P[i * 3 + c] = HH.P0[c] + q * PS;
    }
  }
  const N = new Int8Array(nv * 4);
  for (let c = 0; c < 3; c++) {
    for (let i = 0; i < nv; i++) N[i * 4 + c] = D[o + i] - 128;
    o += nv;
  }
  const X = new Uint8Array(nv * 4);
  for (let c = 0; c < 3; c++) {
    for (let i = 0; i < nv; i++) X[i * 4 + c] = D[o + i];
    o += nv;
  }
  const g = new THREE.BufferGeometry();
  g.setIndex(new THREE.BufferAttribute(I, 1));
  g.setAttribute('position', new THREE.BufferAttribute(P, 3));
  g.setAttribute('normal', new THREE.BufferAttribute(N, 4, true));
  g.setAttribute('aux', new THREE.BufferAttribute(X, 4, false));
  if (kind == 'lm') {
    const a = pl(nv * 2, 2),
      u = new Uint16Array(nv * 2);
    for (let i = 0; i < nv; i++) {
      u[i * 2] = a[i];
      u[i * 2 + 1] = a[nv + i];
    }
    g.setAttribute('uv', new THREE.BufferAttribute(u, 2, true));
  } else {
    const A = new Uint8Array(nv * 4),
      B = new Uint8Array(nv * 4);
    if (kind[0] == 'v') {
      for (const T of [A, B])
        for (let c = 0; c < 3; c++) {
          for (let i = 0; i < nv; i++) T[i * 4 + c] = D[o + i];
          o += nv;
        }
    }
    g.setAttribute('colA', new THREE.BufferAttribute(A, 4, true));
    g.setAttribute('colB', new THREE.BufferAttribute(B, 4, true));
  }
  g.computeBoundingSphere();
  g.computeBoundingBox();
  return g;
}
// door openings: direction, from, to, frame depth from, to
const DOORF = [
  ['y', 15.5, 19, -0.38, 0],
  ['y', 22.37, 26.12, 11.38, 12.12],
  ['x', -3.25, 0.25, 35.38, 35.75],
  ['y', 37.75, 41, -3.63, -3.25],
  ['x', 13.5, 16.25, 6.88, 7.25],
  ['x', 13.13, 15.87, 44.88, 45.25],
];
