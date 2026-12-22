// Small helpers, the address-bar switches (?low, ?fixed ...) and the objects every other file shares.

const $ = id => document.getElementById(id),
  clamp = (v, a, b) => (v < a ? a : v > b ? b : v),
  lerp = (a, b, t) => a + (b - a) * t,
  smooth = (a, b, x) => {
    x = clamp((x - a) / (b - a), 0, 1);
    return x * x * (3 - 2 * x);
  };
const Q = new URLSearchParams(location.search),
  TOUCH = matchMedia('(pointer:coarse)').matches || Q.has('phone'),
  CRASHED = (() => {
    try {
      const s = sessionStorage,
        k = 'hodb-open',
        was = s.getItem(k) == '1';
      s.setItem(k, '1');
      const off = () => s.setItem(k, '0'),
        on = () => s.setItem(k, document.hidden ? '0' : '1');
      addEventListener('pagehide', off);
      document.addEventListener('visibilitychange', on);
      return was && TOUCH && !Q.has('hq');
    } catch (_) {
      return false;
    }
  })(),
  // a lighter version for weak devices: little memory, few cores, small texture limits, or no real graphics card
  WEAK = (() => {
    if (Q.has('hq')) return false;
    if (navigator.deviceMemory <= 2 || navigator.hardwareConcurrency <= 2) return true;
    const g = document.createElement('canvas').getContext('webgl2');
    if (!g) return false;
    const e = g.getExtension('WEBGL_debug_renderer_info'),
      card = g.getParameter(e ? e.UNMASKED_RENDERER_WEBGL : g.RENDERER),
      tight = g.getParameter(g.MAX_TEXTURE_SIZE) < 8192;
    g.getExtension('WEBGL_lose_context')?.loseContext();
    return tight || /swiftshader|llvmpipe|software|basic render/i.test(card);
  })(),
  LOW = Q.has('low') || CRASHED || WEAK;
if (TOUCH) document.body.classList.add('touch');
const HALF = THREE.HalfFloatType;
let H,
  HS,
  HT,
  R,
  scene,
  ROOM = {},
  MOV = {},
  U = {};
const nextFrame = () =>
  new Promise(r => {
    let d = 0;
    const f = () => {
      if (!d) {
        d = 1;
        r();
      }
    };
    requestAnimationFrame(f);
    setTimeout(f, 60);
  });
